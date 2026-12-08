<p align="center">
  <a href="https://www.oria.one/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Oria" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Oria - RAID Log Claude Skills</h1>

<p align="center">Audit a project RAID log and prepare a source-linked decision review with two open-source Claude skills from <a href="https://www.oria.one/">Oria</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-oria-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.oria.one/"><img alt="Oria" src="https://img.shields.io/badge/Oria-1e54cc"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="A Claude skill audit flags three records in a synthetic depot pilot. An illustrative Oria slide shows the sourced carrier cutover decision request."></p>

| Capability | Without <a href="https://www.oria.one/">Oria</a> | With <a href="https://www.oria.one/">Oria</a> |
| --- | :---: | :---: |
| Flag overdue reviews and missing owners, dates or sources on open RAID records | ✅ | ✅ |
| Build a sourced decision brief from explicitly selected RAID flags | ✅ | ✅ |
| Preview a designed deck through the Oria connector for Claude or ChatGPT | ❌ | ✅ |
| Export an editable PowerPoint file through the Oria connector | ❌ | ✅ |
| Redesign one slide at a time with the Oria desktop PowerPoint add-in | ❌ | ✅ |

Use the local skills to audit the supplied register and prepare a Markdown brief. Give the reviewed brief to Oria when you want to design and export a slide. [Connect Oria](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)

**Without the skill.** Check each open record for an owner, a review date and a source. Compare the review date to the date of the meeting. Carry selected flags and their recorded decision requests into the meeting brief.

**Subscription.** The local scripts are free under MIT. Oria Starter is $19 a month with 60 tokens, Professional is $59 with 200 tokens, and Team is $399 with 1,200 shared tokens for up to 50 accounts. Prices exclude VAT. The 7-day Starter and Professional trial requires a payment method. [Billing and usage](https://www.oria.one/docs/billing/overview)

**Connected source.** The skills read local JSON and print Markdown. Install the Oria connector or PowerPoint add-in separately to design a slide from the reviewed brief.

## Overview

A RAID log tracks risks, assumptions, issues and dependencies. Audit a supplied register, then build a decision review from the flagged IDs you choose. In the synthetic depot pilot, the audit flags two overdue reviews and one missing owner. The supplied meeting selection brings two of the three flags into the brief. [Synthetic pilot ledger](examples/depot-ledger.md) · [Welsh Government business case guidance, section 11.30](https://assets.publishing.service.gov.uk/media/6a4390675b6406df58c14006/Guidance_on_Developing_Business_Cases.pdf#page=80)

## Quick start

### Audit the depot register and prepare a decision review

Run both scripts from the repository root with Python 3.9 or newer.

```sh
python3 -B skills/raid-log-audit/scripts/audit.py examples/depot-register.json
python3 -B skills/raid-decision-review/scripts/review.py examples/depot-register.json examples/depot-selection.json
```

[Audit report](examples/depot-audit.md) · [Decision brief](examples/depot-brief.md)

### Run the installed audit

After installing the plugin, copy the two [example JSON files](examples/README.md) to a working folder and open Claude Code there. Run the [register audit prompt](tests/raid-log-audit/prompt.md) or the [decision review prompt](tests/raid-decision-review/prompt.md) and check the matching [run record](tests/README.md).

## Install

### Install from an extracted copy

Download or clone this repository. Add the extracted folder as a marketplace and install the plugin. The two example prompts were verified in Claude Code 2.1.316 using an isolated local plugin load.

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install oria-raid-log@oria-raid-log
```

### Install from GitHub

Enter these commands at the Claude Code prompt to install both skills from this repository.

```text
/plugin marketplace add ArsenOria/oria-raid-log-skills
/plugin install oria-raid-log@oria-raid-log
```

**Portable skill package.** For a client that accepts individual skills, zip one folder under `skills/` with the repository's LICENSE and NOTICE. Keep each `SKILL.md`, `scripts/`, and `references/` together. The commands require Python 3.9 or newer.

<details>
<summary>Update the skills</summary>

Refresh the marketplace after downloading changes and rerun the quick start to check that the examples match the installed version.

```sh
claude plugin marketplace update oria-raid-log
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [RAID log audit](skills/raid-log-audit/SKILL.md) | Which open RAID records have overdue reviews or are missing owners, dates or sources? | Markdown audit with per-record flags, open counts by category and the supplied review date. |
| [RAID decision review](skills/raid-decision-review/SKILL.md) | Prepare a steering committee brief for the two flagged records in my selection. | Markdown brief with selected IDs, existing flags, owners, review dates and source-linked decision requests or next steps. |

## What to export

| Task | Report or file |
| --- | --- |
| Check the RAID register on the meeting date | [RAID audit Markdown](examples/depot-audit.md) |
| Brief the meeting on selected flags | [Decision review Markdown](examples/depot-brief.md) |

Supply a register with stable IDs, explicit categories and status, a fixed review date and the available source locators. Supply a separate selection file for the decision review.

## On your own or with <a href="https://www.oria.one/">Oria</a>

**Local files.** Copy your project register into the [register JSON](examples/depot-register.json) format and keep the original ID and source locator for each record. Use the [selection JSON](examples/depot-selection.json) for the items you want the meeting to cover. [Register input guide](skills/raid-log-audit/references/register.md) · [Selection input guide](skills/raid-decision-review/references/register.md)

**Oria connector.** Install the official Oria connector in Claude or ChatGPT and give it the reviewed Markdown brief. Review the design before requesting editable PowerPoint export. To redesign an existing slide, open it in a supported desktop PowerPoint build with the Oria add-in. [Workflow by surface](connector/README.md)

### Connect <a href="https://www.oria.one/">Oria</a>

1. Install the official connector for your chat client or install the PowerPoint add-in. [Oria setup](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)
2. Provide the reviewed brief. Check IDs, review dates, gaps and evidence locators in the preview.
3. Export through the connector for an editable PowerPoint file, or insert the design with the add-in. PowerPoint for the web inserts the selected design as a picture. [Connection FAQ](https://www.oria.one/docs/connect/faq)

## Trust

The bundled scripts make no network calls. The depot scenario is synthetic. Review the original records and redact sensitive project details before sharing a brief through a hosted connector. [Oria security documentation](https://www.oria.one/docs/security/overview)

See the [security policy](.github/SECURITY.md).

## Limits

The audit reflects the supplied status and review date. It checks whether evidence locators are present. Verify their contents with the source owner. The decision brief preserves missing facts and actions as gaps and reports only the explicit selection.

## FAQ

<details>
<summary>What does RAID stand for in project management?</summary>

Risks, assumptions, issues and dependencies. The register keeps their categories visible and the audit summarizes the open count for each. [Welsh Government business case guidance, section 11.30](https://assets.publishing.service.gov.uk/media/6a4390675b6406df58c14006/Guidance_on_Developing_Business_Cases.pdf#page=80)

</details>

<details>
<summary>What is the difference between a risk and an issue?</summary>

A risk captures an uncertain event that could affect the project. An issue captures an observed problem. Record the category explicitly in the source register. [APM project management glossary](https://www.apm.org.uk/resources/glossary/)

</details>

<details>
<summary>When does the audit flag an overdue review?</summary>

It flags an open item with a valid review date before the supplied `as_of` date. A review due on that date remains due today. Other open flags report a missing owner, review date or source. [Register guide](skills/raid-log-audit/references/register.md)

</details>

<details>
<summary>Can I pick just the items for today&#x27;s decision meeting?</summary>

Yes. List their IDs in the selection file. The brief follows your order and shows only selected records with current open audit flags. Add a separate source locator for each recorded decision request or next step. [Selection guide](skills/raid-decision-review/references/register.md)

</details>

<details>
<summary>Can I export an editable decision slide?</summary>

Give the reviewed brief to the official Oria connector in Claude or ChatGPT, inspect the preview, and request editable PowerPoint export. The Oria add-in for PowerPoint on the web inserts a picture. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

</details>

## Sponsor <a href="https://www.oria.one/">Oria</a>

Use or share the skills under MIT, or open an issue with synthetic inputs if you find a validation or documentation problem.

## Contributing

Include a synthetic register and selection, the flags or brief you expected, and the observed output. Run the [unit and exact-output tests](tests/README.md) before opening a pull request.

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://www.oria.one/">Oria</a> repositories

- [Oria Consulting Slides Claude Skills](https://github.com/ArsenOria/oria-consulting-slides-skills) — Review the headline and source coverage of a draft consulting slide.
- [Oria MECE Claude Skills](https://github.com/ArsenOria/oria-mece-skills) — Test whether source records fit an agreed set of groups.
- [Oria PDF to PowerPoint Claude Skills](https://github.com/ArsenOria/oria-pdf-to-powerpoint-skills) — Map supplied PDF pages into a traceable slide plan.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://www.oria.one/">Oria</a> · <a href="https://www.oria.one/docs">Help Center</a></p>
