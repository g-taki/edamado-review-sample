# About this repository

This repository is a **sample for App Store review** of the iOS app
*Edamado for Git*. Everything in it was made up for that purpose.

It is meant to exercise the screens of the app:

| App screen | Where to look here |
|---|---|
| Commit graph (branches, merges) | `main`, `feature/*`, `fix/*`, `docs/*` branches with merge commits |
| Tags | `v0.1.0`, `v0.2.0` (annotated), `v0.2.1` (lightweight) |
| Commit details and diffs | the refactor commit (a rename plus edits), `feature/priority` |
| Pull requests | open: #6 and #7 / merged: #3, #4, #5 / closed without merging: #8 |
| Issues | open and closed issues with comments and labels |
| CI | GitHub Actions: `main` and `feature/priority` pass, `feature/export-csv` fails |

The CI workflow is small, runs only on push or by hand, and does not use any secret.
The licence is MIT (see LICENSE).
