# Class 9 Science — testing

Open **START_HERE.html** to read all four chapters, view their figures, search topics, and find questions requiring your own readings or personal response. It works when opened directly from this folder. The atomic-model animation is in **activities/atomic-models.html**.

This is the user-authorized revision of the completed Science pack. Research is allowed for this version, while the supplied textbook controls the question wording, numbering, concepts and level. Primary-source references are recorded in reports/research_sources.json. Examples, expected trends and theoretical results are labelled; no personal facts or physical measurements are invented.

| Folder | Contents |
| --- | --- |
| output/ch05 through output/ch08 | Solutions, status, remaining human-review items and pending-image lists |
| images/extracted and images/generated | Original textbook crops and deterministic scientific SVGs |
| images/index.json | Image IDs mapped to portable relative paths |
| db/image_registry.db | Append/update image registry, deduplication and link history |
| input | Supplied textbook text and original page images; Chapter 4 only supports the named Figure 4.26 reference |
| reports | Current validation, independent review, research sources and revision history |
| reports/baseline | Preserved results from the previously passed version |
| generator and checker | Separate generation and independent checking projects |

All future work for this version is saved in this testing folder. The original completed repository is preserved. The original retry history remains recorded separately from retries for this revision.

The checking report must match the exact solutions file before a chapter can be marked passed. A passed chapter can still have explicitly listed personal/experimental input or unresolved source wording. These are not hidden checker failures.
