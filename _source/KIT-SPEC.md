# Kit spec · the contract between the kit files (coded-mabanee-copilot)

Source of truth for scope: `_source/HANDOFF.md` (approved). Numbers: `_source/kit/data.py` (written, do not change values; you may ADD constants at the end of data.py only if you own gen_files.py).
Engine reference: `_source/build/SCHEMA.md`, `_source/build/README.md`, and the example kit in `_source/example-kit/` (copy its shape and idiom exactly).
Python: `~/.venvs/coded/bin/python`. Never edit `_source/build/`.

## Global
- CODE = "mabanee-copilot" · TITLE = "Microsoft Copilot for Beginners" · BRAND = "CODED × Mabanee" · TOOL_MODE = "ai"
- CLIENT = {"name": "Mabanee", "short": "Mabanee", "primary": "#B4532A", "secondary": "#A8455F", "logo": "mabanee-logo-white.png", "logo_scale": 1.0, "url": "https://www.mabanee.com"}
- DATES = "Wed 2 and Thu 3 December 2026" · DAYDATE = {1: "Wednesday 2 Dec", 2: "Thursday 3 Dec"} · HOURS = "09:00-15:00" · VENUE = "Hilton Garden Inn, The Avenues"
- TOOL = "Copilot" · TOOLS = "Microsoft 365 Copilot in Word, Outlook, Excel and PowerPoint, and Copilot Chat"
- The habit (THRU): "Copilot drafts. You check. You decide."
- Fictional company: Qurtuba Gate Properties (data.py). Never "Mabanee", "The Avenues" or a real tenant on any sample data. Mabanee appears only as the client (brand, cover, surveys).
- Text rules: esl-language (CEFR B2, short sentences, active voice), American spelling, NO em dashes (—) anywhere, no "simply/just/easily/obviously", no "So,"/"Now," openers. Headings are claims. Corporate register, no emoji in text. Money in KWD.
- Prompting is Microsoft's four elements: **Goal, Context, Source, Expectations** (support.microsoft.com "Write a great prompt in Microsoft 365 Copilot"). Name the outline's "Context, Task, Format and Tone" ONCE only (Day 1 Block 2 note or slide). No CTFT anywhere else.
- Reuse is **Copilot skills** (support.microsoft.com "Create and edit skills with Copilot"), fallback **Agent Builder**. The tested flow (1 Dec 2026, screenshots in `_source/research/copilot-skills/`): type "Create a skill called ..." and describe the routine → Copilot asks questions back → it writes the skill and shows a card with **Save skill** → saved card shows **Edit** and **Try skill** → the skill is under **Plugins → Added** with a switch "Let Copilot use ... automatically" → to run it in a new chat: **+ → More → Chat with agents and skills**.
- Data rules: green = business data for the task (sales, footfall, occupancy, rents, internal reports) in the approved Copilot with your work account, fictional samples, public facts · amber = civil IDs and personal details of tenants, guests or staff, only when the task needs them and Mabanee's policy allows · red = payment card numbers, passwords. Line: "Business numbers: yes. Personal details: only what the task needs."
- Every Copilot step has a Copilot Chat fallback (upload the file) and a backup result.
- Product facts allowed: Copilot in Excel needs the file in OneDrive or SharePoint and data formatted as a table; it can generate formula columns, charts and PivotTables; Copilot drafts/rewrites/summarizes in Word; summarizes threads and drafts replies in Outlook (Summarize button at the top of a thread; Draft with Copilot); PowerPoint creates a presentation from a prompt or from a file (Word document); grounding in work content via Microsoft Graph within your existing permissions; Enterprise Data Protection: prompts and data stay in the organization's tenant and do not train the model. Microsoft prompting tip: put the source last.

## Files (content_demos.py constants; gen_files.py writes exactly these names)
```
FILE_PARK    = "qurtuba-parking-works-notes.docx"        # Task 1.4
FILE_ACEML   = "qurtuba-tenant-ac-thread.eml"            # Task 1.5 (opens in Outlook)
FILE_ACDOC   = "qurtuba-tenant-ac-thread.docx"           # Task 1.5 fallback, the same 11 emails
FILE_BOOK    = "qurtuba-hotel-booking-inquiry.eml"       # Task 1.5 extra
FILE_LEASE   = "qurtuba-lease-renewal-excerpt.docx"      # Task 1.6 (4 pages, clauses 4.1 4.3 5.1 6.2 on pages 2-3)
FILE_FOOT    = "qurtuba-mall-footfall-sales-2026.xlsx"   # Tasks 1.7, 2.1 (sheets: Footfall, Zone sales, Tenant sales, Events)
FILE_CATCH   = "qurtuba-footfall-day1-catchup.xlsx"      # Task 2.1 catch-up (Footfall as a table + Sales per visitor column + chart)
FILE_Q3      = "qurtuba-q3-leasing-update.docx"          # Task 2.2, scenario A
FILE_TPL     = "qurtuba-company-template.pptx"           # Task 2.2, Mini Project (title, section, content, chart, closing slides in Qurtuba colors)
FILE_MESSY   = "qurtuba-messy-leasing-deck.pptx"         # Task 2.2 extra (8 slides, a repeated slide, "Occupancy 94%")
FILE_HOTEL   = "qurtuba-hotel-occupancy-nov-2026.xlsx"   # Task 2.3, scenario B (columns: Date, Occupancy %, ADR (KWD), Room Revenue (KWD))
FILE_PACK    = "qurtuba-mini-project-pack.docx"          # Task 2.4 (4 scenario briefs, the National Day campaign brief, the rubric)
ALL_FILES = [FILE_PARK, FILE_ACEML, FILE_ACDOC, FILE_BOOK, FILE_LEASE, FILE_FOOT, FILE_CATCH, FILE_Q3, FILE_TPL, FILE_MESSY, FILE_HOTEL, FILE_PACK]
```

## Demos and tasks (content_demos.py ids; build_deck.py uses these ids)
| id | card | kind | BLOCK sec | what |
|---|---|---|---|---|
| d10 | Demo 1.0 | showcase | 1 | the opener: weak "Write a notice about the parking works." vs a four-element prompt (SHOWCASE uses the PARK_GCSE parts) |
| t11 | Task 1.1 | task | 2 | Ask, then catch it: 2 general questions + Qurtuba Gate's parking fee (it cannot know). 10 min, solo, no file |
| d12 | Demo 1.2 | player | 3 | the four elements on the parking notice (Goal, Context, Source, Expectations) |
| t12 | Task 1.2 | task | 3 | Fix three weak prompts (guest letter, tenant reminder, Winter Kids Festival social post). 12 min, pairs, examples |
| d13 | Demo 1.3 | sort | 3 | the green/amber/red card sort (8 Qurtuba items, content.SORT) |
| t13 | Task 1.3 | task | 3 | One four-element prompt from your own job. 6 min, solo, your own work |
| d14 | Demo 1.4 | player | 4 | Word: Draft with Copilot from FILE_PARK, then rewrite as a hotel guest letter |
| t14 | Task 1.4 | task | 4 | The parking notice. 13 min, solo, FILE_PARK |
| d15 | Demo 1.5 | player | 5 | Outlook: Summarize the thread (promised vs outstanding), then Draft with Copilot |
| t15 | Task 1.5 | task | 5 | The tenant reply. 18 min, solo, FILE_ACEML + FILE_ACDOC; extra FILE_BOOK |
| d16 | Demo 1.6 | player | 6 | lease brief + "Quote the clause for the renewal rent" |
| t16 | Task 1.6 | task | 6 | The lease brief, 4 checked figures. 13 min, pairs, FILE_LEASE |
| d17 | Demo 1.7 | player | 7 | Excel: which zone grew most Oct→Nov; formula column Sales per visitor |
| t17 | Task 1.7 | task | 7 | The November footfall check. 20 min, solo, FILE_FOOT |
| d21 | Demo 2.1 | player | 8 | Excel: explain the formula; what else happened in Zone C (Events sheet) |
| t21 | Task 2.1 | task | 8 | Fact or assumption + the planted typo. 16 min, pairs, FILE_FOOT (+ FILE_CATCH) |
| d22 | Demo 2.2 | player | 9 | PowerPoint: open FILE_TPL, create a presentation from FILE_Q3, add a comparison slide |
| t22 | Task 2.2 | task | 9 | The leasing update deck, 6 slides, checked numbers. 17 min, solo, FILE_Q3 + FILE_TPL; extra FILE_MESSY |
| d23 | Demo 2.3 | player | 10 | Create the "Weekly hotel occupancy update" skill (the tested flow), run it on the week 22-28 Nov |
| t23 | Task 2.3 | task | 10 | The weekly occupancy skill. 16 min, pairs, FILE_HOTEL. Fallback Agent Builder |
| t24 | Task 2.4 | task | 11 | Mini Project. minutes=130 (kickoff 15 + build 75 + refine and demos 40), solo or pairs, FILE_PACK + scenario files |

BLOCK = {1: (1, "Opener"), 2: (1, "Block 1 · How Copilot works"), 3: (1, "Block 2 · The four elements and the data rules"), 4: (1, "Block 3 · Word"), 5: (1, "Block 4 · Outlook"), 6: (1, "Block 5 · Long documents"), 7: (1, "Block 6 · Excel"), 8: (2, "Block 1 · Fact or assumption"), 9: (2, "Block 2 · PowerPoint"), 10: (2, "Block 3 · Skills and the checklist"), 11: (2, "Mini Project")}

Prompt part lists in content_demos.py (each `[["Goal", ...], ["Context", ...], ["Source", ...], ["Expectations", ...]]`, source last in the joined prompt order Goal, Context, Expectations, Source is NOT required: keep the order Goal, Context, Source, Expectations as in Microsoft's diagram): PARK_GCSE (notice), WORD_GUEST (rewrite for hotel guests), AC_REPLY (Outlook), LEASE_BRIEF, FOOT_Q (Excel), PPT_DECK, SKILL_DESC (the skill description). `joined(parts)` as in the example.

## Deck topics (build_deck.py)
Day 1 TOPICS: open "Opening" · b1 "Block 1 · How Copilot works" · b2 "Block 2 · The four elements and the data rules" · b3 "Block 3 · Word" · b4 "Block 4 · Outlook" · b5 "Block 5 · Long documents" · b6 "Block 6 · Excel" · close "Close"
Day 2 TOPICS: open "Opening" · c0 "Callback" · c1 "Block 1 · Fact or assumption" · c2 "Block 2 · PowerPoint" · c3 "Block 3 · Skills and the checklist" · c4 "Mini Project" · c5 "Demonstrations" · c6 "Next step, post-MAP and survey" · close "Close"
Slide plan (content.SLIDES, total per deck incl. the engine's cover, pre-MAP on Day 1, outcomes, today's map and close): **{1: 64, 2: 50}**. Deck writers: hit these totals; report the exact count.
build_deck.py is split: `build_deck.py` (shared: SECTIONS, FLOW, COVER_NOTES, OUTCOMES_NOTES, ROAD, CLOSE, TOPICS, DAYFN, EXTRA_CSS) imports `deck_day1.day1` and `deck_day2.day2` from `deck_day1.py` and `deck_day2.py`.
Microsoft's diagram: `_source/kit/ms-prompt-elements.png` (520x322). Show it on Day 1 Block 2 with `widget(sid, "b2", "d12", tag, title, html, take)` where html is `<figure class="mb-ms"><img src="data:image/png;base64,...">` + `<figcaption>Source: Microsoft Support, “Write a great prompt in Microsoft 365 Copilot”</figcaption></figure>` (read and base64 the file at build time in deck_day1.py). Give `.mb-ms img{max-height:430px;border-radius:14px;background:#fff}` in EXTRA_CSS. Follow it with a Qurtuba version of the same four colors (a tslide or a widget with four colored spans: Goal #2F74D6-ish blue, Context teal #2BB3A3, Source magenta #C23FB5, Expectations orange #F08A5D, as in Microsoft's picture).

## Run of show (content.DAYS blocks, from the handoff)
Day 1: 09:00-09:10 Welcome and laptop check · 09:10-09:20 Pre-MAP test · 09:20-09:30 Opener · 09:30-10:15 Block 1 · 10:15-10:25 Break · 10:25-11:15 Block 2 · 11:15-11:45 Block 3 · 11:45-12:30 Lunch and Dhuhr prayer · 12:30-13:15 Block 4 · 13:15-13:45 Block 5 · 13:45-13:55 Break · 13:55-14:45 Block 6 · 14:45-15:00 Wrap
Day 2: 09:00-09:10 Callback · 09:10-09:50 Block 1 · 09:50-10:30 Block 2 · 10:30-10:40 Break · 10:40-11:20 Block 3 · 11:20-11:35 Mini Project kickoff · 11:35-12:15 Lunch and Dhuhr prayer · 12:15-13:30 Mini Project build · 13:30-13:40 Break · 13:40-14:20 Refine, demonstrations and feedback · 14:20-14:35 Next step and wrap · 14:35-14:45 Post-MAP test · 14:45-15:00 Final survey and close

## Forms (content.FORMS; ids filled after the portal drafts exist)
pre: name "Pre-MAP test", when "Day 1 · Wed 2 Dec · 09:10", slug "coded-mabanee-microsoft-copilot-for-beginners-map-test-pre-day-1"
post: name "Post-MAP test", when "Day 2 · Thu 3 Dec · 14:35", slug "coded-mabanee-microsoft-copilot-for-beginners-map-test-post-day-2"
survey: name "Final satisfaction survey", when "Day 2 · Thu 3 Dec · 14:45", slug "coded-mabanee-microsoft-copilot-for-beginners-final-satisfaction-survey"
url = "https://platform.joincoded.com/sv/" + slug · SURVEY_PLACES = ["slides", "staff"]
