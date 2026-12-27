from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from types import MappingProxyType
from typing import Any

from ufoLib2.objects import Font
from ufoLib2.objects.info import GaspBehavior, GaspRangeRecord


def test_gasp_range_records_setter_accepts_mappings(tmp_path: Path) -> None:
    font = Font()
    record_dict = {"rangeMaxPPEM": 16, "rangeGaspBehavior": [1, 3]}
    mapping: Mapping[str, Any] = MappingProxyType(record_dict)
    record = GaspRangeRecord(rangeMaxPPEM=32, rangeGaspBehavior=[GaspBehavior.GRIDFIT])
    expected = GaspRangeRecord(
        rangeMaxPPEM=16,
        rangeGaspBehavior=[GaspBehavior.DOGRAY, GaspBehavior.SYMMETRIC_SMOOTHING],
    )

    font.info.openTypeGaspRangeRecords = [record_dict]
    assert font.info.openTypeGaspRangeRecords == [expected]
    font.info.openTypeGaspRangeRecords = [mapping]
    assert font.info.openTypeGaspRangeRecords == [expected]
    font.info.openTypeGaspRangeRecords = (mapping, record)
    records: list[GaspRangeRecord] | None = font.info.openTypeGaspRangeRecords
    assert records == [expected, record]

    path = tmp_path / "GaspRecords.ufo"
    font.save(path, validate=True)
    assert Font.open(path, validate=True).info.openTypeGaspRangeRecords == [
        expected,
        record,
    ]
    font.info.openTypeGaspRangeRecords = [record]
    assert font.info.openTypeGaspRangeRecords == [record]
    font.info.openTypeGaspRangeRecords = None
    assert font.info.openTypeGaspRangeRecords is None
