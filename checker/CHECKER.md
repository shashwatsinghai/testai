# Independent solution checker

This directory is a separate checker project. It does not import generator code,
generator answer notes, or generator coverage manifests. Science evidence is
limited to the assigned chapter's `input/chXX/raw.txt` and `pages/*.png`.

## Rules

1. Chapter assignment is explicit. The initial assignment is Chapter 5. Do not
   advance to 6, 7 or 8 without a new assignment.
2. Derive a source inventory and independent answers before opening generated
   solutions. Each prompt has its original number (or an em dash for genuinely
   unnumbered prompts), raw line/character provenance, source page and references.
   Include introductory and embedded questions, Think It Over, Pause and Ponder,
   all numbered activity procedures and follow-up tasks, worked examples,
   Revise/Reflect/Refine exercises, scientist tasks, Journey Beyond and Quest.
3. Validate exact keys and types. Do not accept extra schema keys, invented book
   numbering, missing prompts/options/subparts, or absent solutions unless the
   explicit `uncertain` or `image_required` flag applies.
4. Figures/tables required by a source prompt must be attached as question images
   with registry links, or the question must explicitly carry `image_required`.
   Requested answer diagrams similarly require a solution image or that flag.
5. Snapshot SQLite through a read-only connection. Check registered files,
   SHA-256, independently recomputed perceptual hashes, duplicate SHA/spec hashes
   and perceptual distance <=4, orphan rows/files, invalid links and every
   extracted crop occurrence's original page/bounding box. Never mutate registry.
6. Re-solve at least30% of output questions and100% of numerical/graph prompts.
   Include figure/table labels. A human-readable independent semantic comparison
   tied to the exact solutions SHA is required; deterministic checks alone never
   confer `passed`. Every mismatch lists qid, before, corrected and reason.
7. `human_review` is a separate explicit report list; entries must have qid and
   reason, and match `uncertain`/`image_required` flags. Numerical/graph tasks need
  100% independent review; insufficient-source tasks may be visibly deferred
   after the maximum2 generator retries, with explicit source-insufficiency evidence.
   Such cases may be deferred only visibly. Passing
   writes `passed` with `has_deferred_human_review: true` and the explicit list.
8. Chapter reports and status updates are atomic. Unstable or incomplete files
   are retried; they are not mistaken for stable errors. No more than two
   generator retries. The checker reports the limit and never edits answers.

## Run

`python checker/validate.py --chapter 5` writes `reports/ch05_report.json`.
Add `--write-status` to atomically publish the result to status.json.
`python checker/watch.py --chapter 5` watches only the explicitly assigned chapter.
`python checker/test_checker.py` runs meaningful malformed-schema and omitted
source-procedure negative checks without changing generator files.

Semantic evidence lives in `reports/ch05_semantic_review.json`. Independent
answers are frozen in `checker/ch05_independent_answers.json`; source inventory
is in `checker/ch05_coverage_manifest.json`.
