"""Testes do validador do subconjunto do JSON Schema (ADR-0024)."""

import unittest

from hibex_sivn.schema import SUPPORTED_KEYWORDS, Validator, unsupported_keywords


def errors(schema: dict, value: object) -> list[tuple[str, str]]:
    return [(e.path, e.message) for e in Validator(schema).validate(value)]


class TypeTest(unittest.TestCase):
    def test_each_type(self) -> None:
        cases = {
            "object": ({}, []),
            "array": ([], {}),
            "string": ("a", 1),
            "integer": (1, 1.5),
            "number": (1.5, "1"),
            "boolean": (True, 1),
        }
        for name, (good, bad) in cases.items():
            with self.subTest(type=name):
                self.assertEqual(errors({"type": name}, good), [])
                self.assertEqual(len(errors({"type": name}, bad)), 1)

    def test_bool_is_not_integer(self) -> None:
        self.assertEqual(len(errors({"type": "integer"}, True)), 1)

    def test_type_error_message(self) -> None:
        self.assertEqual(
            errors({"type": "integer"}, "5432"), [("(raiz)", "o valor deve ser um número inteiro")]
        )


class KeywordTest(unittest.TestCase):
    def test_enum(self) -> None:
        schema = {"enum": ["web", "db"]}
        self.assertEqual(errors(schema, "db"), [])
        self.assertEqual(
            errors(schema, "cache"), [("(raiz)", 'valor "cache" não aceito; aceitos: "web", "db"')]
        )

    def test_pattern_uses_description(self) -> None:
        schema = {"type": "string", "pattern": "^[a-z]+$", "description": "só minúsculas"}
        self.assertEqual(errors(schema, "abc"), [])
        [(_, message)] = errors(schema, "ABC")
        self.assertIn("só minúsculas", message)

    def test_string_length(self) -> None:
        schema = {"type": "string", "minLength": 2, "maxLength": 3}
        self.assertEqual(errors(schema, "ab"), [])
        self.assertEqual(len(errors(schema, "a")), 1)
        [(_, message)] = errors(schema, "abcd")
        self.assertEqual(message, "o texto tem 4 caracteres; o máximo é 3")

    def test_minimum_maximum(self) -> None:
        schema = {"type": "integer", "minimum": 1, "maximum": 65535}
        self.assertEqual(errors(schema, 1), [])
        self.assertEqual(len(errors(schema, 0)), 1)
        self.assertEqual(len(errors(schema, 65536)), 1)

    def test_array_keywords(self) -> None:
        schema = {"type": "array", "items": {"type": "string"}, "minItems": 1, "uniqueItems": True}
        self.assertEqual(errors(schema, ["a", "b"]), [])
        self.assertEqual(len(errors(schema, [])), 1)
        self.assertEqual(errors(schema, ["a", 1]), [("[1]", "o valor deve ser um texto")])
        self.assertEqual(len(errors(schema, ["a", "a"])), 1)

    def test_object_required_and_additional(self) -> None:
        schema = {
            "type": "object",
            "required": ["vpn_ip"],
            "properties": {"vpn_ip": {"type": "string"}},
            "additionalProperties": False,
        }
        self.assertEqual(errors(schema, {"vpn_ip": "x"}), [])
        self.assertEqual(errors(schema, {}), [("vpn_ip", "campo obrigatório ausente")])
        self.assertEqual(
            errors(schema, {"vpn_ip": "x", "alow_roles": []}),
            [("alow_roles", "campo não previsto")],
        )

    def test_pattern_properties_and_additional_schema(self) -> None:
        schema = {
            "type": "object",
            "patternProperties": {"^x-": {"type": "integer"}},
            "additionalProperties": {"type": "string"},
        }
        self.assertEqual(errors(schema, {"x-a": 1, "b": "s"}), [])
        self.assertEqual(len(errors(schema, {"x-a": "s"})), 1)
        self.assertEqual(len(errors(schema, {"b": 1})), 1)

    def test_property_names(self) -> None:
        schema = {
            "type": "object",
            "propertyNames": {"pattern": "^[a-z]+$", "maxLength": 3},
            "additionalProperties": {"type": "integer"},
        }
        self.assertEqual(errors(schema, {"abc": 1}), [])
        [(path, message)] = errors(schema, {"ABC": 1})
        self.assertEqual(path, "ABC")
        self.assertTrue(message.startswith("nome inválido"))

    def test_nested_paths(self) -> None:
        schema = {
            "type": "object",
            "additionalProperties": {
                "type": "object",
                "properties": {
                    "services": {
                        "type": "array",
                        "items": {"type": "object", "properties": {"port": {"type": "integer"}}},
                    }
                },
            },
        }
        value = {"db-01": {"services": [{"port": "5432"}]}}
        self.assertEqual(
            errors(schema, value),
            [("db-01.services[0].port", "o valor deve ser um número inteiro")],
        )

    def test_ref_and_defs(self) -> None:
        schema = {
            "$defs": {"port": {"type": "integer", "minimum": 1}},
            "type": "object",
            "properties": {"wg_port": {"$ref": "#/$defs/port"}},
        }
        self.assertEqual(errors(schema, {"wg_port": 51820}), [])
        self.assertEqual(len(errors(schema, {"wg_port": 0})), 1)

    def test_ref_keeps_sibling_default(self) -> None:
        schema = {
            "$defs": {"port": {"type": "integer"}},
            "type": "object",
            "properties": {"wg_port": {"$ref": "#/$defs/port", "default": 51820}},
        }
        self.assertEqual(Validator(schema).apply_defaults({}), {"wg_port": 51820})


class DefaultsTest(unittest.TestCase):
    def test_fills_nested_defaults_without_changing_input(self) -> None:
        schema = {
            "type": "object",
            "properties": {
                "wg_port": {"type": "integer", "default": 51820},
                "backup": {
                    "type": "object",
                    "default": {},
                    "properties": {"daily": {"type": "integer", "default": 7}},
                },
                "nodes": {
                    "type": "object",
                    "additionalProperties": {
                        "type": "object",
                        "properties": {"protocol": {"type": "string", "default": "tcp"}},
                    },
                },
            },
        }
        original = {"nodes": {"db-01": {}}}
        filled = Validator(schema).apply_defaults(original)
        self.assertEqual(filled["wg_port"], 51820)
        self.assertEqual(filled["backup"], {"daily": 7})
        self.assertEqual(filled["nodes"]["db-01"]["protocol"], "tcp")
        self.assertEqual(original, {"nodes": {"db-01": {}}})


class UnsupportedKeywordsTest(unittest.TestCase):
    def test_detects_unknown_keyword_anywhere(self) -> None:
        schema = {"properties": {"a": {"items": {"oneOf": []}}}}
        self.assertEqual(unsupported_keywords(schema), ["#/properties/a/items/oneOf"])

    def test_supported_keywords_pass(self) -> None:
        schema = {key: None for key in SUPPORTED_KEYWORDS if key not in ("properties", "$defs")}
        self.assertEqual(unsupported_keywords(schema), [])


if __name__ == "__main__":
    unittest.main()
