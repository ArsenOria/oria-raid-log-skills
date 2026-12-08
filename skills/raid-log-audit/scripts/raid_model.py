"""Read and validate the schema shared by both portable RAID skills."""

import json
import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Optional, Tuple


CATEGORIES = ("risk", "assumption", "issue", "dependency")
ITEM_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,39}")
ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
MARKDOWN_PUNCTUATION = re.compile(r"([\\`*_{}\[\]<>|~&#])")


@dataclass(frozen=True)
class Item:
    id: str
    category: str
    title: str
    status: str
    owner: Optional[str]
    review_on: Optional[date]
    source: Optional[str]

    def flags(self, as_of):
        if self.status == "closed":
            return ()
        flags = []
        if not self.owner:
            flags.append("missing owner")
        if not self.source:
            flags.append("missing source")
        if self.review_on is None:
            flags.append("missing review date")
        elif self.review_on < as_of:
            flags.append("overdue review")
        return tuple(flags)


@dataclass(frozen=True)
class Register:
    project: str
    as_of: date
    items: Tuple[Item, ...]


def markdown(value):
    """Keep supplied display text literal in headings, lists and tables."""
    return MARKDOWN_PUNCTUATION.sub(r"\\\1", value) if value is not None else "—"


def clean_text(value, label, *, required=True):
    if value is None and not required:
        return None
    if not isinstance(value, str) or not value.isprintable():
        raise ValueError(f"{label} must be a non-empty single line of text")
    value = value.strip()
    if not value:
        raise ValueError(f"{label} must be a non-empty single line of text")
    return value


def iso_date(value, label, *, required=True):
    if value is None and not required:
        return None
    if isinstance(value, str) and ISO_DATE.fullmatch(value):
        try:
            return date.fromisoformat(value)
        except ValueError:
            pass
    raise ValueError(f"{label} must be a valid YYYY-MM-DD date")


def schema_object(value, label, *, required, optional=()):
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    missing = sorted(set(required) - value.keys())
    if missing:
        raise ValueError(f"{label} is missing: {', '.join(missing)}")
    unknown = sorted(value.keys() - set(required) - set(optional))
    if unknown:
        raise ValueError(f"{label} has unknown fields: {', '.join(unknown)}")
    return value


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def load_register(path):
    data = schema_object(read_json(path), "register", required=("project", "as_of", "items"))
    as_of = iso_date(data["as_of"], "as_of")
    project = clean_text(data["project"], "project")
    if not isinstance(data["items"], list):
        raise ValueError("items must be an array")
    items = []
    seen = set()
    for index, value in enumerate(data["items"], start=1):
        label = f"item {index}"
        row = schema_object(
            value,
            label,
            required=("id", "category", "status", "title"),
            optional=("owner", "review_on", "source"),
        )
        item_id = row["id"]
        if not isinstance(item_id, str) or not ITEM_ID.fullmatch(item_id):
            raise ValueError(f"{label} id must use 1–40 letters, digits, hyphens or underscores")
        if item_id in seen:
            raise ValueError(f"duplicate item id {item_id}")
        seen.add(item_id)
        category = row["category"]
        if category not in CATEGORIES:
            raise ValueError(f"{item_id}: category must be risk, assumption, issue or dependency")
        status = row["status"]
        if status not in ("open", "closed"):
            raise ValueError(f"{item_id}: status must be open or closed")
        items.append(Item(
            id=item_id,
            category=category,
            title=clean_text(row["title"], f"{item_id} title"),
            status=status,
            owner=clean_text(row.get("owner"), f"{item_id} owner", required=False),
            review_on=iso_date(row.get("review_on"), f"{item_id} review_on", required=False),
            source=clean_text(row.get("source"), f"{item_id} source", required=False),
        ))
    return Register(project, as_of, tuple(items))
