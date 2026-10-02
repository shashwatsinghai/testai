# Independent solution checker

This directory is a separate checker project. It does not import generator code,
generator answer notes, or generator coverage manifests. Original Science evidence
is limited to the assigned chapter's `input/chXX/raw.txt` and `pages/*.png`.
The testing revision explicitly permits primary-source research aligned with the
supplied textbook, plus supplied reference chapter4 for Figure4.26.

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
   100% independent review. Per the user's Step2.5, missing-data/source-insufficient
   tasks are flagged uncertain and continued from the initial generation, with
   explicit source-insufficiency evidence; there is no minimum retry count.
   The maximum2 retries applies to genuine checker mismatches, not to fabricated
   repair attempts for absent observations. A real solvable mismatch remains a
   failure even when uncertain is present. Such cases may be deferred only visibly. Passing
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
`python checker/test_ch08.py` additionally checks Chapter8's18 printed Pause and
Ponder prompts, embedded tasks, requested diagrams and complete pre-output seals.

Semantic evidence lives in `reports/chXX_semantic_review.json`. Independent
answers are frozen in `checker/chXX_independent_answers.json`; source inventory
is in `checker/chXX_coverage_manifest.json`. Chapters6–8 retain pre-output SHA
freeze proofs. Chapter8 seals both independent files, the exact raw source and
every visually inspected page while generated solutions are absent. Audited
metadata clarifications, when needed, are recorded separately from sealed files.

## Testing revision evidence

`reports/testing_independent_answers.json` contains fresh expectations and
constraints for all54 original flagged questions. The reviewer derived and froze
these before reading revised answers, original solutions or generator scripts.
`reports/testing_precomparison_freeze.json` seals its exact bytes, raw sources,
inspected pages and the chronology. Original independent files stay unchanged.

`python checker/testing_review.py --seal-baseline` creates the one-time original
evidence checkpoint after that freeze. It verifies the original passed reports
identify the exact original solutions and seals their literal question-object
bytes. A prior semantic decision may carry forward only when its entire question
record is byte-identical; changing any unflagged record or chapter metadata fails.

The checker independently verifies the primary-source ledger and its textbook
alignment in `reports/testing_research_ledger_review.json`, sealing the exact
`reports/research_sources.json` SHA. A fresh manual comparison for every original
flag goes in `reports/testing_revision_decisions.json`, tied to current output
SHAs and the frozen derivations. Every actual mismatch records before, corrected
and reason; resolved mismatches remain in history. The checker never edits answers.

`python checker/testing_review.py --chapter 5` publishes a revision comparison and
current-SHA semantic report only after checking all evidence links. The regular
validator accepts the additional authorized policy only through this complete
chain. It still enforces the original pre-output seals, at least30% independently
resolved questions, and100% numerical/graph review. Unchanged decisions retain the
original source-only policy through their sealed provenance.

Symbolic relations, expected trends, conditional explanations, named model
examples and complete procedures do not require fabricated observations. Direct
requests for real measurements and personal blood group, visits or movie viewing
remain uncertain when unprovided. Assumed/example data must be clearly labelled.
