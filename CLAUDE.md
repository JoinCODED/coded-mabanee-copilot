# coded-mabanee-copilot · Microsoft Copilot for Beginners (CODED × Mabanee)

Workshop site built with the `coded-workshop-builder` plugin (engine 0.4.0). Two days, Wed 2 and Thu 3 December 2026, 9:00 to 15:00,
Hilton Garden Inn, The Avenues. Trainer: Ali Taqi. Portal cohort: MABCP-Dec/Dec-26. Repo: JoinCODED/coded-mabanee-copilot (public).

## How to change anything
Edit only the kit in `_source/kit/` (content.py, content_demos.py, data.py, build_deck.py, deck_day1.py, deck_day2.py, gen_files.py).
Never edit `_source/build/` (the engine) or `public/` (generated). Rebuild with `bash _source/build/build.sh` until it prints `PROBLEMS: 0`.
Python: `~/.venvs/coded/bin/python` (put it first on PATH). Node QA: `NODE_PATH=$(npm root -g) node qa.cjs ...`.

## Rules
- Fictional company only: Qurtuba Gate Properties (mall, hotel, leasing). Never Mabanee, The Avenues or a real tenant on sample data.
- Plain English for Gulf ESL readers, American spelling, no em dashes. Website and decks in English only; the portal surveys are bilingual.
- Participant pages give hints, never answers. Answers live under `/staff`, in `_source/` and in the portal descriptions.

## Decisions
- Approved 1 Dec 2026 by Ali Taqi after a block-by-block briefing (see `_source/HANDOFF.md` section 10). Shipping: build, then show the built site once before publishing the surveys and deploying.
- Prompting is Microsoft's four elements (Goal, Context, Source, Expectations) with Microsoft's diagram, credited; replaces the outline's CTFT (named once). No heads-up to BD needed.
- Reuse is Copilot skills (tested in Copilot on 1 Dec 2026, flow in `_source/KIT-SPEC.md`), Agent Builder as the fallback; replaces "reusable prompts".
- Data rules: red = payment card numbers and passwords; amber = civil IDs and personal details, only when needed and policy allows; green = business numbers.
- Brand mix: Mabanee copper `#A24A26` (logo copper darkened until white text and the hero lede pass 4.5:1) and rose `#A8455F` from the attached logo. White-text logo made from the attached logo (gray letters turned white); a high-resolution logo from Mabanee would be sharper.
- Survey QR codes: slides and trainer pages (`SURVEY_PLACES = ["slides", "staff"]`). Slack: text to paste, no post.
- Repo public (user decision, as earlier CODED workshop repos).
- Portal folder: "Microsoft Copilot for Beginners · Mabanee (Dec 26)" (5a8bdac9-9744-4656-9fc6-2941fc2e91ab). The approval covers creating and updating the three drafts.
- Portal surveys are the source of truth for the final survey ids (q_4, q_5, q_ai, q_safe) and the PRE/POST intro sentence; `_source/surveys/*.json` from surveys.py lacks them (engine issue, PLUGIN-FEEDBACK.md). Never re-push the payloads over the portal drafts.
- QA: round 1 8.6 (fail), round 2 9.6 (fail on Tasks 8.0), fixes applied; round 3 focused re-audit of levels 5-6.
