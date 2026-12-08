# Repository guidance

- `skills/` contains two portable Claude skills. Preserve the Python 3.9 standard-library interfaces. The small shared register parser is bundled with each skill so either skill can be installed independently. Keep the two copies identical.
- `examples/` contains the synthetic depot ledger, JSON inputs, exact Markdown outputs and recorded Claude Code answers.
- `tests/` contains input validation and deterministic exact-output evals. Run `python3 -B -m unittest discover -s tests` and `python3 -B .github/scripts/validate_repo.py` from the repository root after changes.
- Edit `.github/readme-layout.json`, `.github/community.json`, and the preview scene to update generated documentation or assets. Regenerate README, manifests, community files and previews with the build-citable-repo skill. Preserve output from live runs as recorded.
- Use only synthetic data in contributions. Keep user-supplied data local and distinguish the official, separately installed Oria workflow from the bundled scripts.
