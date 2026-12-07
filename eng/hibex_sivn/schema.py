"""Validador de um subconjunto do JSON Schema (draft 2020-12), só com a biblioteca padrão.

O esquema do arquivo de definição é a fonte da estrutura (ADR-0024). Este módulo implementa
apenas as palavras-chave que o esquema usa; `unsupported_keywords` aponta qualquer outra, e um
teste garante que o esquema não usa nada que não esteja implementado aqui.
"""

from __future__ import annotations

import copy
import re
from dataclasses import dataclass
from typing import Any

# Palavras-chave que alteram a validação.
VALIDATION_KEYWORDS = frozenset(
    {
        "type",
        "properties",
        "required",
        "additionalProperties",
        "patternProperties",
        "propertyNames",
        "enum",
        "pattern",
        "minimum",
        "maximum",
        "minLength",
        "maxLength",
        "items",
        "minItems",
        "uniqueItems",
        "$ref",
    }
)
# Palavras-chave só informativas ou estruturais, aceitas sem efeito na validação.
ANNOTATION_KEYWORDS = frozenset(
    {"$schema", "$id", "$defs", "$comment", "title", "description", "default", "examples"}
)
SUPPORTED_KEYWORDS = VALIDATION_KEYWORDS | ANNOTATION_KEYWORDS

TYPE_NAMES = {
    "object": "uma tabela",
    "array": "uma lista",
    "string": "um texto",
    "integer": "um número inteiro",
    "number": "um número",
    "boolean": "true ou false",
}


@dataclass(frozen=True)
class SchemaError:
    """Um erro de estrutura: o caminho do campo e o motivo, em pt-BR."""

    path: str
    message: str


def _is_type(value: Any, type_name: str) -> bool:
    if type_name == "object":
        return isinstance(value, dict)
    if type_name == "array":
        return isinstance(value, list)
    if type_name == "string":
        return isinstance(value, str)
    if type_name == "boolean":
        return isinstance(value, bool)
    if type_name == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if type_name == "number":
        return isinstance(value, int | float) and not isinstance(value, bool)
    raise ValueError(f"tipo de JSON Schema não suportado: {type_name}")


def _join(path: str, key: str) -> str:
    return f"{path}.{key}" if path else key


def _show(value: Any) -> str:
    if isinstance(value, str):
        return f'"{value}"'
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _resolve(ref: str, root: dict[str, Any]) -> dict[str, Any]:
    if not ref.startswith("#/"):
        raise ValueError(f"só referências locais são suportadas: {ref}")
    node: Any = root
    for part in ref[2:].split("/"):
        node = node[part]
    return node


class Validator:
    """Valida instâncias contra um esquema e aplica os valores padrão declarados nele."""

    def __init__(self, schema: dict[str, Any]) -> None:
        self.schema = schema

    def validate(self, instance: Any) -> list[SchemaError]:
        errors: list[SchemaError] = []
        self._validate(instance, self.schema, "", errors)
        return errors

    def apply_defaults(self, instance: Any) -> Any:
        """Devolve uma cópia da instância com os valores `default` ausentes preenchidos."""
        result = copy.deepcopy(instance)
        self._fill(result, self.schema)
        return result

    # --- validação -----------------------------------------------------------------------

    def _deref(self, schema: dict[str, Any]) -> dict[str, Any]:
        """Resolve `$ref`, mantendo as palavras-chave vizinhas (como `default`).

        No draft 2020-12, as vizinhas de `$ref` valem junto com o alvo. Em caso de conflito, vale
        o alvo: assim a `description` que explica o formato não é trocada pela do campo.
        """
        while "$ref" in schema:
            siblings = {key: value for key, value in schema.items() if key != "$ref"}
            schema = {**siblings, **_resolve(schema["$ref"], self.schema)}
        return schema

    def _validate(
        self, value: Any, schema: dict[str, Any], path: str, errors: list[SchemaError]
    ) -> None:
        schema = self._deref(schema)
        where = path or "(raiz)"

        expected = schema.get("type")
        if expected is not None:
            names = expected if isinstance(expected, list) else [expected]
            if not any(_is_type(value, name) for name in names):
                wanted = " ou ".join(TYPE_NAMES[name] for name in names)
                errors.append(SchemaError(where, f"o valor deve ser {wanted}"))
                return

        if "enum" in schema and value not in schema["enum"]:
            accepted = ", ".join(_show(option) for option in schema["enum"])
            errors.append(
                SchemaError(where, f"valor {_show(value)} não aceito; aceitos: {accepted}")
            )

        if isinstance(value, str):
            self._validate_string(value, schema, where, errors)
        if isinstance(value, int | float) and not isinstance(value, bool):
            self._validate_number(value, schema, where, errors)
        if isinstance(value, list):
            self._validate_array(value, schema, path, errors)
        if isinstance(value, dict):
            self._validate_object(value, schema, path, errors)

    def _validate_string(
        self, value: str, schema: dict[str, Any], where: str, errors: list[SchemaError]
    ) -> None:
        if "minLength" in schema and len(value) < schema["minLength"]:
            errors.append(
                SchemaError(where, f"o texto deve ter pelo menos {schema['minLength']} caracteres")
            )
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            errors.append(
                SchemaError(
                    where,
                    f"o texto tem {len(value)} caracteres; o máximo é {schema['maxLength']}",
                )
            )
        if "pattern" in schema and re.search(schema["pattern"], value) is None:
            hint = schema.get("description")
            detail = f": {hint}" if hint else ""
            errors.append(
                SchemaError(where, f"o valor {_show(value)} não segue o formato esperado{detail}")
            )

    def _validate_number(
        self, value: float, schema: dict[str, Any], where: str, errors: list[SchemaError]
    ) -> None:
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(SchemaError(where, f"o valor deve ser no mínimo {schema['minimum']}"))
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(SchemaError(where, f"o valor deve ser no máximo {schema['maximum']}"))

    def _validate_array(
        self, value: list[Any], schema: dict[str, Any], path: str, errors: list[SchemaError]
    ) -> None:
        where = path or "(raiz)"
        if "minItems" in schema and len(value) < schema["minItems"]:
            errors.append(
                SchemaError(where, f"a lista deve ter pelo menos {schema['minItems']} item(ns)")
            )
        if schema.get("uniqueItems"):
            seen: list[Any] = []
            for item in value:
                if item in seen:
                    errors.append(SchemaError(where, f"o item {_show(item)} aparece repetido"))
                else:
                    seen.append(item)
        if isinstance(schema.get("items"), dict):
            for index, item in enumerate(value):
                self._validate(item, schema["items"], f"{path}[{index}]", errors)

    def _validate_object(
        self, value: dict[str, Any], schema: dict[str, Any], path: str, errors: list[SchemaError]
    ) -> None:
        properties: dict[str, Any] = schema.get("properties", {})
        patterns: dict[str, Any] = schema.get("patternProperties", {})

        for name in schema.get("required", []):
            if name not in value:
                errors.append(SchemaError(_join(path, name), "campo obrigatório ausente"))

        names_schema = schema.get("propertyNames")
        for key, item in value.items():
            child = _join(path, key)
            if names_schema is not None:
                name_errors: list[SchemaError] = []
                self._validate(key, names_schema, child, name_errors)
                for error in name_errors:
                    errors.append(SchemaError(child, f"nome inválido: {error.message}"))
                if name_errors:
                    continue

            matched = False
            if key in properties:
                matched = True
                self._validate(item, properties[key], child, errors)
            for pattern, sub in patterns.items():
                if re.search(pattern, key):
                    matched = True
                    self._validate(item, sub, child, errors)
            if matched:
                continue

            extra = schema.get("additionalProperties", True)
            if extra is False:
                errors.append(SchemaError(child, "campo não previsto"))
            elif isinstance(extra, dict):
                self._validate(item, extra, child, errors)

    # --- valores padrão ------------------------------------------------------------------

    def _fill(self, value: Any, schema: dict[str, Any]) -> None:
        schema = self._deref(schema)
        if isinstance(value, dict):
            for name, sub in schema.get("properties", {}).items():
                sub_resolved = self._deref(sub)
                if name not in value and "default" in sub_resolved:
                    value[name] = copy.deepcopy(sub_resolved["default"])
                if name in value:
                    self._fill(value[name], sub_resolved)
            extra = schema.get("additionalProperties")
            if isinstance(extra, dict):
                for key, item in value.items():
                    if key not in schema.get("properties", {}):
                        self._fill(item, extra)
        elif isinstance(value, list) and isinstance(schema.get("items"), dict):
            for item in value:
                self._fill(item, schema["items"])


def unsupported_keywords(schema: dict[str, Any], path: str = "#") -> list[str]:
    """Lista as palavras-chave do esquema que este validador não implementa."""
    found = [f"{path}/{key}" for key in schema if key not in SUPPORTED_KEYWORDS]
    for key in ("properties", "patternProperties", "$defs"):
        for name, sub in (schema.get(key) or {}).items():
            if isinstance(sub, dict):
                found += unsupported_keywords(sub, f"{path}/{key}/{name}")
    for key in ("additionalProperties", "items", "propertyNames"):
        if isinstance(schema.get(key), dict):
            found += unsupported_keywords(schema[key], f"{path}/{key}")
    return found
