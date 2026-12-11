from __future__ import annotations

import json
from typing import Any, BinaryIO, Type

from ufoLib2.converters import structure, unstructure
from ufoLib2.serde.util import read_bytes, write_bytes
from ufoLib2.typing import PathLike, T


def dumps(
    obj: Any,
    indent: int | None = None,
    sort_keys: bool = False,
    **kwargs: Any,
) -> bytes:
    data = unstructure(obj)

    # built-in json.dumps returns a string, not bytes, hence the encoding
    s = json.dumps(data, indent=indent, sort_keys=sort_keys, **kwargs)
    result = s.encode("utf-8")
    return result


def loads(s: str | bytes, object_class: Type[T], **kwargs: Any) -> T:
    data = json.loads(s, **kwargs)
    return structure(data, object_class)


def dump(
    obj: Any,
    fp: PathLike | BinaryIO,
    indent: int | None = None,
    sort_keys: bool = False,
    **kwargs: Any,
) -> None:
    write_bytes(fp, dumps(obj, indent=indent, sort_keys=sort_keys, **kwargs))


def load(fp: PathLike | BinaryIO, object_class: type[T], **kwargs: Any) -> T:
    return loads(read_bytes(fp), object_class, **kwargs)
