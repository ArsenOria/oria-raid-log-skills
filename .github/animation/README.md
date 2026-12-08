# Workflow preview

Install Pillow and run these commands from the repository root.

```sh
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --out assets/features
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --social assets/social-preview.png
```

The left panel shows the [actual register audit](../../examples/depot-audit.md). The right panel illustrates one decision slide using the dependency record and supplied decision notes in the [brief](../../examples/depot-brief.md). The README builder records hashes for the scene, renderer, GIF, and social preview in `preview-receipt.json`.

See the [asset notes](../../assets/README.md) for image provenance.
