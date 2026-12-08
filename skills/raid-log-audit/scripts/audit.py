"""Print a Markdown audit of a RAID register at its stated review date."""

import argparse
from collections import Counter

from raid_model import CATEGORIES, load_register, markdown


def render(register):
    counts = Counter(item.category for item in register.items if item.status == "open")
    flagged = sum(bool(item.flags(register.as_of)) for item in register.items)
    lines = [
        f"# RAID log audit — {markdown(register.project)}",
        "",
        f"Review date: {register.as_of}",
        f"Records: {len(register.items)} total, {sum(counts.values())} open, {flagged} flagged.",
        "",
        "## Open records by category",
        "",
        ", ".join(f"{key.title()}: {counts[key]}" for key in CATEGORIES) + ".",
        "",
        "## Register audit",
        "",
        "| ID | Category | Record | Status | Owner | Review date | Source | Flags |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for item in register.items:
        cells = (
            markdown(item.id), item.category.title(), markdown(item.title), item.status,
            markdown(item.owner), str(item.review_on) if item.review_on else "—",
            markdown(item.source), ", ".join(item.flags(register.as_of)) or "—",
        )
        lines.append("| " + " | ".join(cells) + " |")
    lines += [
        "",
        "Only open records receive flags. An open record due on the review date is not overdue.",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("register", help="Path to the supplied RAID register JSON")
    args = parser.parse_args()
    try:
        report = render(load_register(args.register))
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")
    print(report)


if __name__ == "__main__":
    main()
