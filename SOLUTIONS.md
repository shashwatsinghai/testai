# Class 9 Science solutions

This separate, source-grounded project uses only the supplied Exploration Science chapter text and page images. The existing website remains available alongside it.

`config.json` selects Science chapters5–8, plain Unicode mathematics, five-question checkpoints and at most two correction retries. Input source files live in `input/chXX`; output JSON in `output/chXX`; scientific figures in `images/extracted`; deterministic SVG answer graphs in `images/generated`; the append/update SQLite registry in `db/image_registry.db`.

Each question preserves book numbering. Genuinely unnumbered prompts have `number: "—"`. Question and answer image arrays contain stable **image IDs**; look them up in `images/index.json` or SQLite to get a repository-relative path. A future CDN/R2 base URL can be prepended without editing question content. Multiple questions can reuse one image via `image_links`.

Run `python -m pip install -r requirements-solutions.txt` once. Run `python generator/run.py` to resume at the first unfinished chapter. Start `python checker/watch.py --chapter 5` in a separate process for the current assigned chapter. The independent checker requires its own source inventory and recorded semantic re-solving; deterministic validation alone cannot produce a pass. `python checker/validate.py --chapter 5` writes the current report. Finished chapters are protected.

Reports contain source coverage, semantic comparisons, correction before/after records, crop provenance and the timestamped run log. Explicit `uncertain` and `image_required` entries live in `human_review.json` and `pending_images.json`; they are not fabricated answers. A passed chapter may explicitly retain only these deferred items.

The supplied Science batch contains 398 question records, including in-text prompts, activities, worked examples and extension tasks. The source chapters are Exploring Mixtures and their Separation (5), How Forces Affect Motion (6), Work, Energy, and Simple Machines (7), and Journey Inside the Atom (8).

| Chapter | Question records | Flagged | Pending images | Correction retries |
| --- | ---: | ---: | ---: | ---: |
| 5 | 117 | 13 | 0 | 1 |
| 6 | 109 | 19 | 0 | 1 |
| 7 | 91 | 17 | 1 | 1 |
| 8 | 81 | 5 | 0 | 1 |

The 54 flagged records require missing source data, student measurements, personal observations or additional material. Chapter 7's missing image is the referenced Figure 4.26, whose page was not supplied. Each deferred reason is recorded explicitly. The final report is `reports/final_summary.json`; exact chapter evidence is in `reports/chXX_report.json` and `reports/chXX_semantic_review.json`.

There are 149 registered assets: 145 extracted source crops and four deterministic answer SVGs. The register retains 19 corrected accidental associations in `retired_image_links`; those records remain audit history and are excluded from active image references. SVG repairs preserve image IDs and log old/new specifications. The independent checker verifies that active references, hashes, perceptual deduplication and original-page crop provenance agree.
