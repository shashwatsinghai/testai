# BachelorPulse Data & Web App

BachelorPulse is a free NCERT practice platform for Classes 6–10. This repository contains the main website, question database, independent learning projects, and standalone chapter quizzes.

## Repository layout

```text
.
├── index.html                 # Main BachelorPulse app
├── 404.html                   # Friendly error page + legacy redirects
├── assets/
│   ├── css/                   # Shared styles
│   ├── images/                # Brand and site images
│   └── js/                    # Main app and supporting scripts
├── database/
│   ├── class-6/
│   ├── class-7/               # Each class contains subject folders
│   ├── class-8/
│   ├── class-9/
│   └── class-10/
├── pages/                     # About, contact, privacy, and legal pages
├── projects/                  # Todo, PerfectNote AI, and Vedic Maths
└── quizzes/                   # Standalone class/subject/chapter pages
```

## Question database

Questions follow this path and filename convention:

```text
database/class-{class}/{subject}/{class}_{subject-code}_ch{chapter}_mcq.json
```

Examples:

```text
database/class-6/science/6_sci_ch1_mcq.json
database/class-7/mathematics/7_math_ch4_mcq.json
database/class-10/social-science/10_sst_ch1_mcq.json
```

Every MCQ entry supports:

```json
{
  "question": "Question text",
  "options": ["Option A", "Option B", "Option C", "Option D"],
  "correct": 0,
  "sol": "Optional explanation"
}
```

`correct` is zero-based: `0` means option A and `3` means option D.

## Development

Run the repository through a local web server, then open `index.html`. Opening it directly as a file may block browser fetch requests for the JSON database.

The problem-report button submits the complete active question, question number, options, source database file, page URL, and timestamp to Web3Forms.

Older extracted CSS/JavaScript modules that are not loaded by the current app are kept under `assets/*/legacy/` so the production entry files stay obvious.

## Live site

[bachelorpulse.in](https://bachelorpulse.in/)
