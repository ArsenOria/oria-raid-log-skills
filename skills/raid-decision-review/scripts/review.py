"""Print a slide-ready decision brief for explicitly selected RAID flags."""

import argparse

from raid_model import clean_text, load_register, markdown, read_json, schema_object


def read_selection(path, register):
    data = schema_object(read_json(path), "selection", required=("selected",))
    if not isinstance(data["selected"], list) or not data["selected"]:
        raise ValueError("selected must be a non-empty array")
    items = {item.id: item for item in register.items}
    selected = {}
    for index, value in enumerate(data["selected"], start=1):
        label = f"selection {index}"
        row = schema_object(value, label, required=("id",), optional=("decision", "next_step"))
        item_id = clean_text(row["id"], f"{label} id")
        if item_id not in items:
            raise ValueError(f"unknown selected item {item_id}")
        if item_id in selected:
            raise ValueError(f"duplicate selected item {item_id}")
        item = items[item_id]
        if not item.flags(register.as_of):
            raise ValueError(f"selected item {item_id} has no open audit flags")
        selected[item_id] = (
            item, check_statement(row.get("decision"), f"{item_id} decision"),
            check_statement(row.get("next_step"), f"{item_id} next_step"),
        )
    return list(selected.values())


def check_statement(value, label):
    if value is None:
        return None
    row = schema_object(value, label, required=("text", "source"))
    return clean_text(row["text"], f"{label} text"), clean_text(row["source"], f"{label} source")


def format_statement(label, statement):
    if statement is None:
        return f"- {label}: Not supplied."
    text, source = statement
    return f"- {label}: {markdown(text)} (source: {markdown(source)})"


def render(register, selected):
    lines = [
        f"# RAID decision review — {markdown(register.project)}",
        "",
        f"Review date: {register.as_of}",
        f"Headline: {len(selected)} flagged RAID {'record' if len(selected) == 1 else 'records'} for review",
        "",
    ]
    for item, decision, next_step in selected:
        flags = ", ".join(item.flags(register.as_of))
        lines += [
            f"## {markdown(item.id)} · {markdown(item.title)}",
            "",
            f"- Category: {item.category.title()}",
            f"- Audit flags: {flags}",
            f"- Owner: {markdown(item.owner)}",
            f"- Review due: {item.review_on or '—'}",
            f"- Register source: {markdown(item.source)}",
            format_statement("Decision requested", decision),
            format_statement("Next step recorded", next_step),
            "",
        ]
    lines += [
        "Scope: Only the explicitly selected flagged records are shown. Confirm missing details with the source owner.",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("register", help="Path to the supplied RAID register JSON")
    parser.add_argument("selection", help="Path to the user-provided decision selection JSON")
    args = parser.parse_args()
    try:
        register = load_register(args.register)
        selected = read_selection(args.selection, register)
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")
    print(render(register, selected))


if __name__ == "__main__":
    main()
