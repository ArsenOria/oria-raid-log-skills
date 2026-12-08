# Input and review rules

## Register

Supply UTF-8 JSON with a `project` label, an `as_of` date in `YYYY-MM-DD` format, and an `items` array. Use the date of the intended review. An empty array records a snapshot with zero entries.

| Field per item | Required | Meaning |
| --- | --- | --- |
| `id` | Yes | Exact unique ID, 1–40 ASCII letters, digits, hyphens or underscores, beginning with a letter or digit. |
| `category` | Yes | One of `risk`, `assumption`, `issue`, `dependency`. |
| `title` | Yes | Source-derived description of the record. |
| `status` | Yes | `open` or `closed` as observed in the supplied snapshot. |
| `owner` | No | Named team, role or person recorded as accountable. |
| `review_on` | No | Valid calendar date in `YYYY-MM-DD` format. |
| `source` | No | Single-line record locator, such as a document name and row ID. |

Text values must be nonempty, use printable single-line text, and can contain Unicode. For any missing optional value, omit the key or use JSON `null`. Dates apply to this snapshot. Only an open record with a review date strictly before `as_of` is overdue. Open records with absent owners, sources, or review dates receive explicit flags. Closed rows stay visible as context and do not receive flags. The parser rejects unsupported enum values, invalid dates, unknown fields, duplicates, malformed JSON, and invalid UTF-8. Review the original sources before relying on the output.

## Category guidance

A **risk** is an uncertain event affecting the project. An **assumption** is a working premise to validate. An **issue** is an observed problem. A **dependency** captures a relationship such as an activity that requires a preceding task. Record the category explicitly. The script does not infer a category or verify source contents. [Welsh Government business case guidance, section 11.30](https://assets.publishing.service.gov.uk/media/6a4390675b6406df58c14006/Guidance_on_Developing_Business_Cases.pdf#page=80) · [APM project management glossary](https://www.apm.org.uk/resources/glossary/)

## Selection

The separate UTF-8 JSON object has one key, `selected`, with a nonempty array. Each entry supplies an exact `id` of an open record with one or more audit flags on the supplied review date. Selection order appears in the brief. Repeated, unknown or unflagged IDs return an error.

```json
{
  "selected": [
    {
      "id": "D-04",
      "decision": {"text": "Confirm the carrier cutover date", "source": "Decision notes D1"},
      "next_step": {"text": "Request written carrier acceptance", "source": "Decision notes D2"}
    }
  ]
}
```

Omit either statement or supply `null` when the source has none. When a statement is present, its own `text` and `source` are required. The decision request is a prompt for the meeting. The next step is a recorded action. The script does not recommend an outcome, complete missing facts or verify source contents.
