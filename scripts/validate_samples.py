#!/usr/bin/env python3
"""Validate the two public CitiLink-News sample JSONL files (stdlib only)."""

import json
from pathlib import Path
from math import isclose

ROOT = Path(__file__).resolve().parents[1]
KEYS = ("relevancia", "proximidade", "novidade", "atualidade", "continuidade", "notoriedade", "negatividade")
WEIGHTS = (0.30, 0.20, 0.15, 0.10, 0.10, 0.10, 0.05)
NEWS_FIELDS = ("antetitulo", "titulo", "superlead", "lead", "corpo")


def load(path):
    with path.open(encoding="utf-8") as handle:
        data = [json.loads(line) for line in handle if line.strip()]
    if not data:
        raise ValueError(f"Empty JSONL file: {path}")
    ids = [row["segment_id"] for row in data]
    if len(ids) != len(set(ids)):
        raise ValueError(f"Duplicate segment_id in {path}")
    return data


def validate_common(row):
    for key in ("segment_id", "minute_id", "municipality", "text", "theme"):
        if not isinstance(row.get(key), str) or not row[key].strip():
            raise ValueError(f"Invalid {key} in {row.get('segment_id')}")
    if not isinstance(row.get("begin"), int) or not isinstance(row.get("end"), int):
        raise ValueError(f"Invalid source offsets in {row['segment_id']}")
    if row["begin"] < 0 or row["end"] < row["begin"]:
        raise ValueError(f"Invalid source span in {row['segment_id']}")


def validate_newsworthiness(rows):
    for row in rows:
        validate_common(row)
        if type(row.get("binary_label")) is not int or row["binary_label"] not in (0, 1):
            raise ValueError(f"Invalid binary label in {row['segment_id']}")
        scores = row.get("news_values", {})
        if set(scores) != set(KEYS):
            raise ValueError(f"Incomplete public sample news values in {row['segment_id']}")
        if any(type(scores[k]) is not int or not 1 <= scores[k] <= 5 for k in KEYS):
            raise ValueError(f"Invalid ordinal score in {row['segment_id']}")
        iip = sum(((scores[k] - 1) / 4) * weight for k, weight in zip(KEYS, WEIGHTS))
        if not isinstance(row.get("iip"), (int, float)) or not isclose(float(row["iip"]), iip, abs_tol=1e-8):
            raise ValueError(f"IIP mismatch in {row['segment_id']}: expected {iip}")


def validate_generation(rows):
    for row in rows:
        validate_common(row)
        if not isinstance(row.get("date"), str) or len(row["date"]) != 10:
            raise ValueError(f"Invalid ISO date in {row['segment_id']}")
        news = row.get("reference_news")
        if not isinstance(news, dict) or set(news) != set(NEWS_FIELDS):
            raise ValueError(f"Invalid reference_news schema in {row['segment_id']}")
        for field in NEWS_FIELDS:
            if not isinstance(news[field], str) or (field in ("titulo", "lead", "corpo") and not news[field].strip()):
                raise ValueError(f"Invalid news field {field} in {row['segment_id']}")


def main():
    nw = load(ROOT / "sample_data" / "newsworthiness_sample.jsonl")
    gen = load(ROOT / "sample_data" / "generation_sample.jsonl")
    validate_newsworthiness(nw)
    validate_generation(gen)
    by_id = {row["segment_id"]: row for row in nw}
    aligned = 0
    for row in gen:
        other = by_id.get(row["segment_id"])
        if other is None:
            continue
        for key in ("minute_id", "municipality", "begin", "end", "text", "theme"):
            if other[key] != row[key]:
                raise ValueError(f"Cross-component mismatch in {key}: {row['segment_id']}")
        aligned += 1
    print(f"Validation passed: {len(nw)} newsworthiness and {len(gen)} generation samples; {aligned} aligned IDs.")


if __name__ == "__main__":
    main()
