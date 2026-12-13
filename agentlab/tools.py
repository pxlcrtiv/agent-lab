"""Tool registry: declare tools, expose OpenAI-style JSON schemas, call safely.

A tool is a plain function with type-annotated parameters and a docstring
that documents them::

    @tool
    def send(title: str, urgent: bool = False) -> str:
        \"\"\"Send a notification.

        Args:
            title: Message title.
            urgent: Whether to mark it high priority.
        \"\"\"
        ...

The JSON schema for the LLM is derived from the signature and docstring, so
tool definitions never drift from their implementation. ``ToolRegistry.call``
coerces arguments to the declared types and always returns a dict, never
raises -- the agent feeds that dict straight back to the model.

Annotations are resolved through ``inspect.get_annotations(..., eval_str=True)``
so ``from __future__ import annotations`` (PEP 563) does not break schema
derivation. The signature is parsed once, when the tool is built: the parsed
parameter specs own both the JSON schema and per-call argument coercion, so
the two can never drift apart and calls never re-read the function.
"""

from __future__ import annotations

import inspect
import json
import re
from dataclasses import dataclass, field
from types import UnionType
from typing import Any, Callable, Dict, List, Optional, Tuple, Union, get_args, get_origin

__all__ = ["Tool", "ToolRegistry", "tool", "ToolError"]

_TYPE_KINDS = {str: "string", int: "integer", float: "number", bool: "boolean"}

_UNION_NULL = type(None)
_UNION_ORIGINS = (Union, UnionType)


def _classify(annotation: Any) -> Tuple[str, Any, Tuple[Any, ...], bool]:
    """Classify one annotation: (kind, item_annotation, union_members, nullable).

    The single annotation walk in this module. Schema derivation and argument
    coercion both consume this classification (via the parameter specs parsed
    at tool construction), instead of each re-walking the annotation with
    divergent semantics.
    """
    if annotation is None:  # unannotated parameter: permissive pass-through
        return ("any", None, (), False)
    origin = get_origin(annotation)
    args = get_args(annotation)

    if origin in _UNION_ORIGINS:
        non_none = tuple(a for a in args if a is not _UNION_NULL)
        nullable = len(non_none) != len(args)
        if len(non_none) == 1:
            kind, item, _, _ = _classify(non_none[0])
            return (kind, item, non_none, nullable)
        return ("union", None, non_none or (str,), nullable)

    if origin is list or annotation is list:
        item = args[0] if args and args[0] is not _UNION_NULL else str
        return ("array", item, (), False)

    if annotation is dict or origin is dict:
        return ("object", None, (), False)

    kind = _TYPE_KINDS.get(annotation if origin is None else origin)
    if kind is None:
        return ("unknown", None, (), False)  # exotic hint: stay permissive
    return (kind, None, (), False)


def _json_schema(annotation: Any) -> Dict[str, Any]:
    """JSON schema fragment for one annotation, from its classification."""
    kind, item, members, nullable = _classify(annotation)
    if kind == "union":
        # The schema subset has no union type; advertise the first member.
        # Coercion still tries every member (see _coerce_value).
        return _json_schema(members[0])
    if kind == "array":
        schema: Dict[str, Any] = {"type": "array", "items": _json_schema(item)}
    elif kind == "object":
        schema = {"type": "object"}
    elif kind in ("string", "integer", "number", "boolean"):
        schema = {"type": kind}
    else:  # "any" / "unknown"
        schema = {"type": "string"}
    if nullable:
        schema["nullable"] = True
    return schema


def _coerce_value(annotation: Any, raw: Any, name: str) -> Any:
    """Coerce one model-supplied value to its annotated parameter type."""
    kind, item, members, nullable = _classify(annotation)

    if kind == "any":
        return raw

    if kind == "union":
        if raw is None and nullable:
            return None
        errors = []
        for member in members:
            try:
                return _coerce_value(member, raw, name)
            except TypeError as exc:
                errors.append(str(exc))
        raise TypeError(errors[0] if errors else "%s: unsupported value %r" % (name, raw))

    if nullable and raw is None:
        return None

    if kind == "array":
        if not isinstance(raw, list):
            raise TypeError("%s: expected a list, got %r" % (name, raw))
        return [_coerce_value(item, item_raw, "%s[]" % name) for item_raw in raw]

    if kind == "object":
        # Dicts pass through as dicts (JSON-dumping them broke tools like
        # calculator(variables={...})). A JSON string encoding an object is
        # accepted too, since models sometimes send arguments that way.
        if isinstance(raw, dict):
            return raw
        if isinstance(raw, str):
            try:
                parsed = json.loads(raw)
            except ValueError:
                parsed = None
            if isinstance(parsed, dict):
                return parsed
        raise TypeError("%s: expected an object, got %r" % (name, raw))

    if kind == "boolean":
        if isinstance(raw, bool):
            return raw
        if raw in ("true", "True", "1"):
            return True
        if raw in ("false", "False", "0"):
            return False
        raise TypeError("%s: expected a boolean, got %r" % (name, raw))

    if kind == "string":
        if isinstance(raw, str):
            return raw
        raise TypeError("%s: expected a string, got %r" % (name, raw))

    if kind == "integer":
        if isinstance(raw, bool) or not isinstance(raw, (int, float, str)):
            raise TypeError("%s: expected an integer, got %r" % (name, raw))
        try:
            return int(raw)
        except ValueError:
            raise TypeError("%s: expected an integer, got %r" % (name, raw)) from None

    if kind == "number":
        try:
            return float(raw)
        except (TypeError, ValueError):
            raise TypeError("%s: expected a number, got %r" % (name, raw)) from None

    # "unknown" annotation: permissive pass-through, structured values as JSON.
    if isinstance(raw, (dict, list)):
        return json.dumps(raw)
    return raw


def _docstring_args(doc: str) -> Dict[str, str]:
    """Parse the ``Args:`` section of a docstring -> {name: description}."""
    out: Dict[str, str] = {}
    if not doc:
        return out
    in_args = False
    for raw in doc.splitlines():
        line = raw.strip()
        if line.lower().startswith(("args:", "arguments:")):
            in_args = True
            continue
        if in_args:
            m = re.match(r"^([\w]+)\s*[:(]\s*(.*)$", line)
            if m and line and not line.startswith(("Returns", "Raises", "Example")):
                out[m.group(1)] = m.group(2).strip()
            elif line == "":
                continue
            elif not m:
                in_args = False
    return out


@dataclass(frozen=True)
class _ParamSpec:
    """One parsed tool parameter: name, annotation, and default, resolved once."""

    name: str
    annotation: Any  # None when the parameter is unannotated
    has_default: bool
    default: Any = None


def _parse_params(fn: Callable) -> Tuple[_ParamSpec, ...]:
    """Parse a tool function's signature into parameter specs (once, at build)."""
    sig = inspect.signature(fn)
    try:
        annotations = _resolved_annotations(fn)
    except Exception:
        annotations = {}  # unresolvable hints: fall back to permissive specs
    specs = []
    for pname, param in sig.parameters.items():
        has_default = param.default is not inspect.Parameter.empty
        specs.append(
            _ParamSpec(
                name=pname,
                annotation=annotations.get(pname),
                has_default=has_default,
                default=param.default if has_default else None,
            )
        )
    return tuple(specs)


def _derive_parameters(specs: Tuple[_ParamSpec, ...], fn: Callable) -> Dict[str, Any]:
    """Build the JSON-schema parameters dict from parsed specs + docstring Args."""
    arg_docs = _docstring_args(inspect.getdoc(fn) or "")
    properties: Dict[str, Any] = {}
    required: List[str] = []
    for spec in specs:
        schema = _json_schema(spec.annotation if spec.annotation is not None else str)
        if spec.has_default and spec.default is not None:
            schema["default"] = spec.default
        if spec.name in arg_docs:
            schema["description"] = arg_docs[spec.name]
        properties[spec.name] = schema
        if not spec.has_default:
            required.append(spec.name)
    return {"properties": properties, "required": required}


@dataclass
class Tool:
    name: str
    description: str
    fn: Callable
    parameters: Dict[str, Any] = field(default_factory=dict)
    _specs: Tuple[_ParamSpec, ...] = field(default=(), repr=False, compare=False)

    def __post_init__(self) -> None:
        # The tool owns its parsed interface: specs are built once here and
        # reused for schema derivation and every call's coercion.
        if not self._specs:
            self._specs = _parse_params(self.fn)
        if not self.parameters:
            self.parameters = _derive_parameters(self._specs, self.fn)

    def _coerce_arguments(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        coerced: Dict[str, Any] = {}
        for spec in self._specs:
            if spec.name not in arguments:
                if spec.has_default:
                    coerced[spec.name] = spec.default
                continue
            coerced[spec.name] = _coerce_value(spec.annotation, arguments[spec.name], spec.name)
        return coerced

    def schema(self) -> Dict[str, Any]:
        """OpenAI function schema for this tool."""
        return {
            "name": self.name,
            "description": self.description,
            "parameters": {
                "type": "object",
                "properties": self.parameters.get("properties", {}),
                "required": self.parameters.get("required", []),
            },
        }

    def __call__(self, **kwargs: Any) -> Any:
        return self.fn(**kwargs)


class ToolError(Exception):
    pass


def _resolved_annotations(fn: Callable) -> Dict[str, Any]:
    """Type hints with PEP 563 string annotations evaluated."""
    return inspect.get_annotations(fn, eval_str=True)


def tool(fn: Callable) -> Tool:
    """Decorator: turn a typed function into a Tool with an auto-derived schema.

    The Tool parses the signature once (in ``__post_init__``); this decorator
    only derives the human-readable description from the docstring.
    """
    doc = inspect.getdoc(fn) or fn.__name__
    desc_lines = [ln for ln in doc.splitlines() if not ln.strip().lower().startswith(("args:", "arguments:"))]
    description = " ".join(ln.strip() for ln in desc_lines if ln.strip()).strip() or fn.__name__
    return Tool(name=fn.__name__, description=description, fn=fn)


class ToolRegistry:
    """Holds tools, exposes their schemas, and executes calls safely."""

    def __init__(self, *tools: Tool):
        self._tools: Dict[str, Tool] = {}
        for t in tools:
            self.add(t)

    def add(self, t: Tool) -> None:
        if t.name in self._tools:
            raise ToolError("duplicate tool name: %s" % t.name)
        self._tools[t.name] = t

    def get(self, name: str) -> Tool:
        try:
            return self._tools[name]
        except KeyError:
            raise ToolError("unknown tool: %s (have: %s)" % (name, ", ".join(sorted(self._tools)))) from None

    def names(self) -> List[str]:
        return sorted(self._tools)

    def schemas(self) -> List[Dict[str, Any]]:
        return [t.schema() for t in self._tools.values()]

    def call(self, name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a tool call. Never raises: returns {"ok": bool, ...}."""
        try:
            t = self.get(name)
            coerced = t._coerce_arguments(arguments)
            result = t(**coerced)
            return {"ok": True, "tool": name, "result": result}
        except ToolError as exc:  # unknown tool / bad args
            return {"ok": False, "tool": name, "error": str(exc)}
        except (TypeError, ValueError) as exc:
            return {"ok": False, "tool": name, "error": "invalid arguments: %s" % exc}
        except Exception as exc:  # tool implementation failure
            return {"ok": False, "tool": name, "error": "%s: %s" % (type(exc).__name__, exc)}
