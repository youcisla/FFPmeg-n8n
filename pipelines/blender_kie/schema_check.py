"""Minimal JSON-Schema subset used only to test schema/validator parity offline.

Supports: $ref (#/definitions), type, required, properties, additionalProperties, items,
enum, const, minItems, maxItems, minimum, maximum, minLength, pattern, anyOf, allOf, if/then.
It is intentionally small; unsupported keywords are ignored.
"""

import json
import math
import re


def _type_ok(value, expected):
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "null":
        return value is None
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "integer":
        return (isinstance(value, int) and not isinstance(value, bool)) or (
            isinstance(value, float) and value.is_integer())
    return True


class SchemaError(ValueError):
    pass


def _resolve(root, ref):
    if not ref.startswith("#/"):
        raise SchemaError("unsupported $ref: " + ref)
    node = root
    for part in ref[2:].split("/"):
        node = node[part]
    return node


def check(value, schema, root=None, where="root"):
    root = root or schema
    if "$ref" in schema:
        return check(value, _resolve(root, schema["$ref"]), root, where)
    if "type" in schema and not _type_ok(value, schema["type"]):
        raise SchemaError(f"{where}: expected {schema['type']}")
    if "const" in schema and value != schema["const"]:
        raise SchemaError(f"{where}: expected const {schema['const']!r}")
    if "enum" in schema and value not in schema["enum"]:
        raise SchemaError(f"{where}: not in enum")
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                raise SchemaError(f"{where}: missing {key}")
        properties = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            extra = set(value) - set(properties)
            if extra:
                raise SchemaError(f"{where}: unknown fields {sorted(map(str, extra))}")
        for key, child in properties.items():
            if key in value:
                check(value[key], child, root, f"{where}.{key}")
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            raise SchemaError(f"{where}: too few items")
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            raise SchemaError(f"{where}: too many items")
        if schema.get("uniqueItems"):
            seen = [json.dumps(item, sort_keys=True) for item in value]
            if len(seen) != len(set(seen)):
                raise SchemaError(f"{where}: duplicate items")
        for item in value:
            check(item, schema.get("items", {}), root, where + "[]")
    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            raise SchemaError(f"{where}: too short")
        if "pattern" in schema and not re.fullmatch(schema["pattern"], value):
            raise SchemaError(f"{where}: pattern mismatch")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        try:
            finite = math.isfinite(float(value))
        except OverflowError:
            raise SchemaError(f"{where}: out of range") from None
        if not finite:
            raise SchemaError(f"{where}: non-finite")
        if "minimum" in schema and value < schema["minimum"]:
            raise SchemaError(f"{where}: below minimum")
        if "maximum" in schema and value > schema["maximum"]:
            raise SchemaError(f"{where}: above maximum")
    for child in schema.get("allOf", []):
        check(value, child, root, where)
    if "anyOf" in schema and not any(_passes(value, child, root, where)
                                     for child in schema["anyOf"]):
        raise SchemaError(f"{where}: no anyOf branch matched")
    if "if" in schema and _passes(value, schema["if"], root, where):
        check(value, schema.get("then", {}), root, where)


def _passes(value, schema, root, where):
    try:
        check(value, schema, root, where)
        return True
    except SchemaError:
        return False
