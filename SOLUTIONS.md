# Class 9 Science solutions

This separate, source-grounded project uses only the supplied Exploration Science chapter text and page images. The existing website remains available alongside it.

`config.json` selects Science chapters5–8, plain Unicode mathematics, five-question checkpoints and at most two correction retries. Input source files live in `input/chXX`; output JSON in `output/chXX`; scientific figures in `images/extracted`; deterministic SVG answer graphs in `images/generated`; the append/update SQLite registry in `db/image_registry.db`.

Each question preserves book numbering. Genuinely unnumbered prompts have `number: "—"`. Question and answer image arrays contain stable **image IDs**; look them up in `images/index.json` or SQLite to get a repository-relative path. A future CDN/R2 base URL can be prepended without editing question content. Multiple questions can reuse one image via `image_links`.

Run `python -m pip install -r requirements-solutions.txt` once. Run `python generator/run.py` to resume at the first unfinished chapter. Start `python checker/watch.py --chapter 5` in a separate process for the current assigned chapter. The independent checker requires its own source inventory and recorded semantic re-solving; deterministic validation alone cannot produce a pass. `python checker/validate.py --chapter 5` writes the current report. Finished chapters are protected.

Reports contain source coverage, semantic comparisons, correction before/after records, crop provenance and the timestamped run log. Explicit `uncertain` and `image_required` entries live in `human_review.json` and `pending_images.json`; they are not fabricated answers. A passed chapter may explicitly retain only these deferred items.
