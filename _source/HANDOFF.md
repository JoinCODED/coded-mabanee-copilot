# Handoff · CODED × Mabanee · Microsoft Copilot for Beginners

## 1 · Summary

| | |
|---|---|
| Program | Microsoft Copilot for Beginners (CODED × Mabanee) |
| Client | Mabanee (client workshop, CODED and Mabanee color mix) |
| Audience | 20 Mabanee employees, cross-functional (leasing, mall operations, hotel and guest services, marketing, facilities, finance, HR). Beginners. |
| Days and dates | 2 days · Wednesday 2 and Thursday 3 December 2026 |
| Daily time | 9:00 AM to 3:00 PM (6 scheduled hours a day, including breaks) |
| Venue | Hilton Garden Inn, The Avenues, Kuwait |
| Tools | Microsoft 365 Copilot in Word, Outlook, Excel and PowerPoint, plus Copilot Chat (Teams named only in the app tour) |
| Trainer | Ali Taqi |
| Portal cohort | MABCP-Dec/Dec-26 |
| Fictional company | **Qurtuba Gate Properties** (fictional): Qurtuba Gate Mall (180 stores in three zones) and Qurtuba Gate Hotel (210 rooms), Kuwait |
| The habit | **Copilot drafts. You check. You decide.** |
| Code and URL | `mabanee-copilot` · https://coded-mabanee-copilot.vercel.app |
| Repo | https://github.com/JoinCODED/coded-mabanee-copilot (public, by your decision) |
| Reused from | **Burgan · Microsoft Copilot for Beginners** (burgancopilot.coded.kw): the "how AI works" and "Copilot boundary" teaching, Word draft and rewrite, Outlook triage (promised vs outstanding), report summary with verification, Excel with checked working, report to deck, a lab per day, the cheat-sheet cards. Re-skinned from banking to malls, hotels and leasing. The engine and theme follow **Gulf Bank AI Data Stewards** (client mix). |
| Slides | Day 1: 64 · Day 2: 50 (114 in total) |

## 2 · Outcomes (I can ...)

1. I can write and refine a prompt with a goal, context, source and expectations for everyday work.
2. I can summarize a document or an email thread with Copilot and check it against the source.
3. I can produce a useful draft in Word and a reply in Outlook in the right tone.
4. I can analyze a small operational table in Excel with Copilot and state one checked observation.
5. I can create and improve a short presentation from reviewed information.
6. I can turn a routine into a Copilot skill and move checked output across Microsoft 365 apps.
7. I can apply data-handling and human-review checks before anything leaves my hands.

## 3 · Day by day

### Day 1 · Wednesday 2 December · Clearer communication and everyday analysis
**Claim:** A clear prompt and a one-minute check turn Copilot into a reliable colleague.
**Integration moment:** one Qurtuba Gate morning: a parking notice (Word), a tenant reply (Outlook), a lease brief and a checked footfall chart (Excel), all checked against their source.

| Time | Min | Block |
|---|---|---|
| 09:00-09:10 | 10 | Welcome and laptop check (sign in to Microsoft 365, open Copilot Chat) |
| 09:10-09:20 | 10 | Pre-MAP test (QR on the slide, doubles as the pre-flight check) |
| 09:20-09:30 | 10 | Opener: the weak vs strong prompt (same request, two results) |
| 09:30-10:15 | 45 | Block 1 · How Copilot works and what it can see |
| 10:15-10:25 | 10 | Coffee break |
| 10:25-11:15 | 50 | Block 2 · The four elements of a prompt, and the data-handling rules |
| 11:15-11:45 | 30 | Block 3 · Word: draft, rewrite, summarize |
| 11:45-12:30 | 45 | Lunch and Dhuhr prayer |
| 12:30-13:15 | 45 | Block 4 · Outlook: summarize the thread, draft the reply |
| 13:15-13:45 | 30 | Block 5 · From a long document to a checked brief |
| 13:45-13:55 | 10 | Break |
| 13:55-14:45 | 50 | Block 6 · Excel: ask, calculate, chart, verify |
| 14:45-15:00 | 15 | Wrap: what you built, one habit, the hook for Day 2 |

**Block 1 · How Copilot works and what it can see (45)**: story 5 · concepts 20 · Demo 1.1 5 · check 3 · Task 1.1 10 · debrief 2
- Story: 08:40 at Qurtuba Gate. Fahad (mall operations) asks a public chatbot for the mall's Ramadan opening hours. It answers in one second, politely and wrongly.
- Concepts: prediction (analogy: the phone keyboard that guesses your next word → term: a large language model predicts likely text); fluent is not correct (analogy: a confident new hire → term: hallucination); Copilot vs a public chatbot (analogy: an intern with a badge who opens only the rooms you can open → terms: grounding in your work content through Microsoft Graph, your existing permissions, Enterprise Data Protection: prompts and data stay in the organization's tenant and do not train the model); the app tour (Word drafts, Outlook triages, Excel answers, PowerPoint presents, Teams recaps).
- Demo 1.1: the next-word widget ("The tenant in unit B-114 reported ...").
- Quick checks: "Why did the chatbot get the hours wrong?"; "What can Copilot open for you?"
- **Task 1.1 · Ask, then catch it (10 min, solo, no file):** sign in, open Copilot Chat, ask two general questions and one it cannot know (Qurtuba Gate's parking fee). Deliverable: one answer and the reason you can or cannot trust it. Finished early: ask Copilot to explain how it got the answer, and judge the explanation.

**Block 2 · The four elements of a prompt, and the data-handling rules (50)**: story 4 · four elements 10 · Demo 1.2 6 · check 2 · Task 1.2 12 · rules 6 · Demo 1.3 sort 4 · Task 1.3 6
- Story: 10:30. Yousef (marketing) types "write a notice about the parking works". Copilot returns a generic notice with the wrong mall, no dates and a cheerful tone.
- Concepts: Microsoft's four elements of a good prompt, shown with **Microsoft's own diagram** (credited and linked to support.microsoft.com, "Write a great prompt"): **Goal** (what response you want), **Context** (why you need it and who is involved), **Source** (which files, emails or samples Copilot should use), **Expectations** (how Copilot should respond). Analogy: briefing a new colleague. Then the same four colors on a Qurtuba Gate prompt. Copilot often gets tone and format right from the context alone, so Expectations is added when the first answer misses; put the source last (Microsoft: later parts get more weight); iterate (analogy: a tailor's first fitting → follow-up prompts). The outline's name for this, "Context, Task, Format and Tone", is named once so it matches what Mabanee read.
- Demo 1.2: prompt player building the parking-notice prompt element by element (Goal → Context → Source → Expectations → Send → Result → Decision).
- **Task 1.2 · Fix three weak prompts (12 min, pairs, no file):** rewrite three weak Qurtuba Gate prompts (a guest letter, a tenant reminder, a social post for the Winter Kids Festival) with a goal, context, source and expectations; run one and compare. Deliverable: three improved prompts, each element marked, and one before/after result. Finished early: run the best prompt without its Expectations and see whether Copilot still gets the tone right.
- Rules (data handling, before any file). The enterprise account keeps data inside Mabanee's tenant and out of model training, so the rule is not "Copilot leaks": it is "data stays in the system it belongs to, and Copilot gets only what the task needs". Green: business data for the task (sales, footfall, occupancy, rents, internal reports) in the approved Copilot with your work account, fictional sample files, public facts. Amber: civil IDs and other personal details of tenants, guests or staff: only when the task truly needs them and Mabanee's policy allows. Red: payment card numbers (payment-security rules keep them in their own system) and passwords. Slide line: "Business numbers: yes. Personal details: only what the task needs." Trainer notes answer the two expected push-backs: "Why not civil IDs if we have enterprise?" (chats are saved and drafts get forwarded, so the ID ends up in new places) and "Then how do I crunch numbers?" (business numbers are green). In training, only the fictional sample files.
- Demo 1.3: card sort, eight Qurtuba Gate items into green, amber, red.
- **Task 1.3 · One prompt from your own job (6 min, solo, your own work):** write one four-element prompt for a real task in your department with no personal or confidential data in it. Deliverable: the prompt. Example for anyone without one: "a weekly lost-and-found summary for the mall concierge". Finished early: swap with a neighbor and find the missing element.

**Block 3 · Word: draft, rewrite, summarize (30)**: story 3 · concepts 6 · Demo 1.4 4 · check 2 · Task 1.4 13 · debrief 2
- Story: 11:15. Facilities closes level B2 of the car park for three nights. The tenant notice must go out by noon.
- Concepts: draft from bullets (analogy: a sous-chef does the chopping, you plate it); rewrite for a new reader (tone, length); refer to a file so the draft uses real content.
- Demo 1.4: Draft with Copilot in Word from the facilities notes, then "Rewrite it as a short letter for hotel guests."
- **Task 1.4 · The parking notice (13 min, solo, `qurtuba-parking-works-notes.docx`):** draft the tenant notice from the notes, then rewrite it as a hotel guest letter under 120 words; check the dates, levels and the free shuttle detail. Deliverable: a notice and a guest letter that match the notes. Finished early: ask Copilot for a two-line SMS version and check that it keeps the dates.

**Block 4 · Outlook: summarize the thread, draft the reply (45)**: story 4 · concepts 10 · Demo 1.5 6 · check 3 · Task 1.5 18 · debrief 4
- Story: 12:30. Maryam returns from leave to 11 emails with the tenant Sanabel Kids Wear (fictional) about a broken air conditioner in unit B-114.
- Concepts: summarize a thread (analogy: the colleague who takes perfect minutes) and separate what was promised from what is still open; draft a reply in your tone; check every date and promise before you send.
- Demo 1.5: Summarize in Outlook, then Draft with Copilot ("warm, professional, under 150 words, no compensation promised").
- **Task 1.5 · The tenant reply (18 min, solo, `qurtuba-tenant-ac-thread.eml`, Copilot Chat fallback `qurtuba-tenant-ac-thread.docx`):** summarize the thread as promised vs outstanding, then draft the reply. Planted: the technician visit moved from Thursday to Saturday in a later email; the reply must give Saturday 5 December. Deliverable: a three-line summary and a checked reply. Finished early: reply to the hotel booking inquiry in `qurtuba-hotel-booking-inquiry.eml`.

**Block 5 · From a long document to a checked brief (30)**: story 3 · concepts 6 · Demo 1.6 4 · check 2 · Task 1.6 13 · debrief 2
- Story: 13:15. Noura (leasing) has ten minutes to brief the leasing committee on a lease renewal.
- Concepts: summarize to a brief; verify (analogy: maker-checker, nothing ships unchecked); ask "show me the exact clause" and read it yourself.
- Demo 1.6: summary of the lease excerpt, then "Quote the clause for the renewal rent."
- **Task 1.6 · The lease brief (13 min, pairs, `qurtuba-lease-renewal-excerpt.docx`):** five-bullet brief for the committee; check four figures against the source (renewal rent KWD 4,620 a month, 5% increase every 3 years, service charge KWD 18 per square meter a year, 60-day fit-out period). Planted: the current rent (KWD 4,200) sits next to the renewal rent. Deliverable: a brief with four checked figures. Finished early: ask Copilot to list three questions the committee may ask.

**Block 6 · Excel: ask, calculate, chart, verify (50)**: story 4 · concepts 10 · Demo 1.7 8 · check 3 · Task 1.7 20 · debrief 5
- Story: 13:55. The general manager asks Fahad: "Which zone grew most in November, and are visitors spending more?"
- Concepts: format the data as a table and save it in OneDrive (analogy: labeled shelves in a store room); ask a question; generate a formula column; create a chart; verify one observation by checking two cells yourself.
- Demo 1.7: Copilot in Excel on the footfall table: "Which zone grew most from October to November?", then a formula column "Sales per visitor".
- **Task 1.7 · The November footfall check (20 min, solo, `qurtuba-mall-footfall-sales-2026.xlsx`):** format as a table, ask two questions, add the "Sales per visitor" column, make a chart of monthly footfall by zone, and write one observation you verified. Deliverable: the column, the chart and one checked sentence. Finished early: ask for a PivotTable of tenant sales by category.

**Wrap (15):** what you built (a prompt, a notice, a reply, a brief, a chart), the count, the habit, and the hook: "Tomorrow, one number in this chart will not add up."

### Day 2 · Thursday 3 December · From information to a practical work solution
**Claim:** Checked outputs move between apps, and a Copilot skill turns them into a routine.
**Integration moment:** the Mini Project: one Qurtuba Gate task taken from source pack to a checked output, its supporting communication and a Copilot skill that repeats it.

| Time | Min | Block |
|---|---|---|
| 09:00-09:10 | 10 | Callback: yesterday's chart |
| 09:10-09:50 | 40 | Block 1 · Excel: compare, find the unusual, separate fact from assumption |
| 09:50-10:30 | 40 | Block 2 · PowerPoint: from a reviewed document to a first-draft deck |
| 10:30-10:40 | 10 | Coffee break |
| 10:40-11:20 | 40 | Block 3 · Turn a routine into a Copilot skill, and the quality checklist |
| 11:20-11:35 | 15 | Mini Project kickoff: choose a scenario and plan |
| 11:35-12:15 | 40 | Lunch and Dhuhr prayer |
| 12:15-13:30 | 75 | Mini Project: build |
| 13:30-13:40 | 10 | Break |
| 13:40-14:20 | 40 | Mini Project: refine, peer check, demonstrations and feedback |
| 14:20-14:35 | 15 | Your next step, and the wrap |
| 14:35-14:45 | 10 | Post-MAP test |
| 14:45-15:00 | 15 | Final satisfaction survey and close |

**Block 1 · Excel: compare, find the unusual, separate fact from assumption (40)**: story 3 · concepts 8 · Demo 2.1 6 · check 3 · Task 2.1 16 · debrief 4
- Story: 09:10. Zone C footfall jumped 38% in November. Copilot says "the new café drove the increase". The GM wants it in the board pack.
- Concepts: compare periods; an unusual result is a question, not an answer; a supported observation vs an assumption (analogy: a receipt vs a rumor); ask Copilot to explain its formula.
- Demo 2.1: "Explain this formula step by step", then "What else happened in Zone C in November?" against the Events sheet.
- **Task 2.1 · Fact or assumption (16 min, pairs, `qurtuba-mall-footfall-sales-2026.xlsx`, catch-up `qurtuba-footfall-day1-catchup.xlsx`):** find the unusual result, label two observations as supported or assumption, and find the planted data error. Planted: the Events sheet shows the Winter Kids Festival in Zone C in November; Saffron & Sage October sales typed as KWD 412,000 instead of 41,200. Deliverable: two labeled observations and one flagged error. Finished early: ask Copilot for a chart that shows the festival weeks.

**Block 2 · PowerPoint: from a reviewed document to a first-draft deck (40)**: story 3 · concepts 8 · Demo 2.2 6 · check 3 · Task 2.2 17 · debrief 3
- Story: 09:50. Noura must present the Q3 leasing update at 12:00, with six slides.
- Concepts: a deck from a file inside the company template, the way Mabanee teams work (analogy: a designer on call who works from your notes and your brand book); refine the story (one message per slide); check every number on every slide.
- Demo 2.2: Copilot in PowerPoint, "Create a presentation from" the Q3 update file, then "Add a slide that compares occupancy by zone" and a speaker-note rewrite.
- **Task 2.2 · The leasing update deck (17 min, solo, `qurtuba-q3-leasing-update.docx` and the company template `qurtuba-company-template.pptx`):** open the Qurtuba Gate template, ask Copilot to create a six-slide deck from the document in the template's layouts, fix the structure, and check every figure on the slides against the document. Deliverable: a six-slide deck with one message per slide and checked numbers. Finished early: restructure the messy deck `qurtuba-messy-leasing-deck.pptx`.

**Block 3 · Turn a routine into a Copilot skill, and the quality checklist (40)**: story 3 · concepts 8 · Demo 2.3 6 · check 3 · Task 2.3 16 · debrief 4
- Story: 10:40. Every Sunday, Maryam writes the same hotel occupancy update by hand: table, summary, email.
- Concepts: a **Copilot skill** (analogy: the written routine you hand a new colleague, with the template attached): reusable instructions, with optional files, that Copilot follows each time. You create it in Copilot Chat by describing the workflow: the outcome, the steps, the rules, the output format and the source files. You run it from Agents and Skills, or let Copilot use it automatically. Move reviewed output between apps (Excel → Word → PowerPoint → Outlook, analogy: a relay race where each runner checks the baton). The quality checklist (facts, numbers, tone, data handling, a person accountable). Fallback when Skills are off in the tenant: the same instructions as an agent in Agent Builder.
- Demo 2.3: create a "weekly hotel occupancy update" skill in Copilot Chat by describing the routine. **Tested in Copilot on 1 Dec 2026** (screenshots in `_source/research/copilot-skills/`): you type "Create a skill called ..." and describe the routine; Copilot first asks questions back (column names, percentage or count, how to average); it then writes the skill and shows a card with **Save skill**; once saved, the card shows **Edit** and **Try skill**, and the skill appears under **Plugins → Added**, where a switch sets "Let Copilot use this automatically". To run it in a new chat: **+ → More → Chat with agents and skills**. Skills worked on an M365 Copilot (Basic) account. Run it on the November file, then fix one instruction after checking the result.
- **Task 2.3 · The weekly occupancy skill (16 min, pairs, `qurtuba-hotel-occupancy-nov-2026.xlsx`):** create a skill that turns the occupancy file into a checked summary and a short email to the hotel manager; run it; check the output with the checklist; improve one instruction. Deliverable: the skill and one checked email. If Skills are off: build the same routine as an Agent Builder agent. Finished early: add a step to the skill that makes a one-slide summary.

**Mini Project (kickoff 15 · build 75 · refine and demos 40)**
- **Task 2.4 · Mini Project (130 min across the blocks, solo or pairs, `qurtuba-mini-project-pack.docx` plus the files of the chosen scenario):** choose one scenario: (A) leasing meeting pack; (B) mall or hotel performance update; (C) tenant or guest communication workflow; (D) marketing initiative (National Day campaign). Use two or three apps. Deliverable: one short business output with its supporting communication, a Copilot skill (or Agent Builder agent) that repeats the task, and the checks applied (facts, calculations, tone, information handling). Finished early: run the skill a second time on a different month or tenant and compare.
- Demonstrations (40 min): volunteers first, then the trainer picks people so all four scenarios are shown; about five demos of five minutes, each followed by feedback.
- Feedback rubric (not graded): relevance to the work task, prompt clarity, factual and numerical accuracy, quality of the output, responsible information handling (1 to 4 each, out of 20). Used for feedback in the demonstrations only.

**Next step and wrap (15):** each participant names one routine they will turn into a skill next week, with its goal, its source and its check.

## 4 · Sample files (all fictional, all "Qurtuba Gate Properties")

| File | What is in it | Used by | Planted |
|---|---|---|---|
| `qurtuba-parking-works-notes.docx` | Facilities notes: B2 car park closed 8 to 10 December, 23:00 to 06:00, free valet at Gate 3, shuttle from B3 | Task 1.4 | none (the check is that dates and levels survive the rewrite) |
| `qurtuba-tenant-ac-thread.eml` | 11-email thread with Sanabel Kids Wear, unit B-114, broken air conditioner | Task 1.5 | the technician visit moved from Thursday 3 to Saturday 5 December |
| `qurtuba-tenant-ac-thread.docx` | the same thread as a document, for Copilot Chat | Task 1.5 fallback | as above |
| `qurtuba-hotel-booking-inquiry.eml` | a corporate group booking inquiry for 18 rooms at Qurtuba Gate Hotel | Task 1.5 extra | none |
| `qurtuba-lease-renewal-excerpt.docx` | four-page excerpt of a lease renewal for Saffron & Sage café, unit C-021 | Task 1.6 | current rent KWD 4,200 next to the renewal rent KWD 4,620 |
| `qurtuba-mall-footfall-sales-2026.xlsx` | monthly footfall by zone (Jan to Nov 2026), tenant sales by category, an Events sheet | Tasks 1.7, 2.1 | Saffron & Sage October sales typed as 412,000 (should be 41,200); the Zone C rise matches the Winter Kids Festival |
| `qurtuba-footfall-day1-catchup.xlsx` | the same workbook with the table, the "Sales per visitor" column and the chart done | Task 2.1 catch-up | as above |
| `qurtuba-q3-leasing-update.docx` | Q3 leasing update: occupancy by zone, renewals, new tenants, pipeline | Task 2.2, scenario A | none |
| `qurtuba-company-template.pptx` | the fictional Qurtuba Gate company template: title, section, content, chart and closing layouts in the company colors | Task 2.2, Mini Project | none |
| `qurtuba-messy-leasing-deck.pptx` | an eight-slide deck with no story, mixed fonts and a repeated slide | Task 2.2 extra | a repeated slide and a figure that does not match the document |
| `qurtuba-hotel-occupancy-nov-2026.xlsx` | daily hotel occupancy, ADR and revenue for November 2026 | Task 2.3, scenario B | none |
| `qurtuba-mini-project-pack.docx` | the four scenario briefs, the National Day campaign brief, the rubric | Task 2.4 | none |

## 5 · Take-aways
- **Cheat sheet:** the four elements (Goal, Context, Source, Expectations) with Microsoft's diagram; iterate; one signature move per app (Word drafts, Outlook triages, Excel answers, PowerPoint presents); the verify habit; skills (create, run, improve) and the Agent Builder fallback; the quality checklist.
- **Safe-use card:** green (business data for the task in the approved Copilot with your work account; fictional sample files; public facts) · amber (civil IDs and personal details of tenants, guests or staff: only when the task needs them and Mabanee's policy allows) · red (payment card numbers, passwords). Line: "Business numbers: yes. Personal details: only what the task needs." Plus the five-point quality checklist.
- **Take-home guide:** week 1 to 4 plan: one four-element prompt a day, one checked analysis, one skill for a weekly routine, one skill shared with your team.

## 6 · Assessment

**Final survey form:** full form (section 9 of the survey standard), client version, 6-point scale.
**Part 1 · Confidence (7 items, never scored):** the seven outcomes in section 2.
**Part 2 · Knowledge (13 questions, Day 1: 8, Day 2: 5).** Answer letters are shown in **bold**.

Day 1
1. When Copilot answers you, what is it doing? a) Looking the answer up in a checked database of facts · **b) Predicting likely text from patterns and the content it can open** · c) Searching only the public internet · d) Copying an answer a Microsoft employee wrote
2. Fahad asks a public chatbot for Qurtuba Gate's parking fee and gets a confident, wrong answer. What is this called? a) A sync error · b) A permission problem · **c) A hallucination** · d) A slow response
3. When Copilot uses work content, which files can it draw on? a) Any file at Qurtuba Gate, whoever owns it · b) Every email in your department · **c) Only content you already have permission to open** · d) Only the public web
4. Under Enterprise Data Protection, what happens to your prompts and company data? **a) They stay in your organization's tenant and do not train the model** · b) They help train Microsoft's public models · c) Other Microsoft customers can see them · d) They are saved only on your laptop
5. You ask Copilot to "summarize the parking update", and it summarizes the wrong document. Which element of the prompt was missing? a) Goal · b) Context · c) Expectations · **d) Source**
6. Copilot's draft of the parking notice is close, but too long and too formal. What is the best next step? a) Start a new prompt from the beginning · **b) Ask it to make the draft shorter and warmer** · c) Send it as it is · d) Rewrite the whole notice by hand
7. A tenant complains about a broken air conditioner, and you want Copilot's help with the reply. What should you put in the prompt? a) The tenant's civil ID and contract number, for accuracy · b) The full tenant file, so Copilot has everything · **c) The situation and the facts the reply needs, without personal details** · d) Nothing: Copilot should not help with tenants
8. Copilot's brief of a lease gives the renewal rent. Before it goes to the leasing committee, you ... a) Trust it, because Copilot read the whole lease · b) Round it to the nearest hundred · **c) Check it against the rent clause in the lease** · d) Ask Copilot whether it is sure

Day 2
9. Before you ask Copilot questions about footfall data in Excel, what matters most? **a) The data is formatted as a table in a file saved in OneDrive or SharePoint** · b) The file has more than 10,000 rows · c) The workbook is shared with the whole team · d) The sheet already has charts
10. Zone C footfall rose 38% in November, and Copilot says "the new café caused it". What is this? a) A checked fact, because Copilot calculated it · **b) An assumption to check, for example against the events calendar** · c) A formula error · d) Proof that the café should get a discount
11. Copilot's Excel formula gives a total you did not expect. What do you do? a) Use it, because Copilot formulas are reliable · **b) Ask Copilot to explain the formula, then check it against the data** · c) Delete the column and move on · d) Decide that the data must be wrong
12. You send the same hotel occupancy update every Sunday. What is the best Copilot habit? a) Type the request again from memory each week · **b) Turn the routine into a Copilot skill and run it each week** · c) Ask a colleague to do it instead · d) Avoid Copilot for recurring work
13. Copilot drafted a letter to a tenant. Who is accountable for what is sent? a) Microsoft · b) Copilot · c) The IT department · **d) You, the person who reviews and sends it**

**Answer key:** 1 b · 2 c · 3 c · 4 a · 5 d · 6 b · 7 c · 8 c · 9 a · 10 b · 11 b · 12 b · 13 d
(Options will be balanced in length in the kit so the right answer is the longest in no more than a quarter of the questions.)

**Graded work:** none. The Mini Project rubric (section 3) is for feedback only.

## 7 · Trainer material (`/staff`, behind a password)
Lesson plan with minutes · both decks with speaker notes · facilitator kit (room setup, pre-flight checklist for Mabanee IT: Copilot in each app, OneDrive saving, file download allowed, Outlook can open `.eml` files, **Skills visible in Copilot Chat (Agents and Skills), Agent Builder available as the fallback**; MAP links and key; rubric) · answer key per day (tasks, quick checks, MAP key on Day 2) · lab key per day · demo runbook per day · a backup result for every live Copilot step (screenshots-in-words of the expected output), used when Copilot is slow or not licensed.

## 8 · Coverage

| Outline topic or outcome | Day · Block · Task |
|---|---|
| How Copilot works, what it can see, human verification | D1 · B1 · Task 1.1 |
| Uses in Word, Excel, PowerPoint, Outlook and Teams (brief) | D1 · B1 (app tour) |
| Context, Task, Format and Tone (taught as Microsoft's Goal, Context, Source, Expectations); improve a prompt by checking the result | D1 · B2 · Tasks 1.2, 1.3 |
| Data-handling rules before files (tenant, guest, customer data; approved samples) | D1 · B2 (rules, card sort) |
| Draft, rewrite, summarize in Word (tenant notice, guest letter, marketing copy) | D1 · B3 · Task 1.4; D1 · B2 Task 1.2 (social post) |
| Summarize an Outlook thread; reply to a tenant complaint or booking inquiry | D1 · B4 · Task 1.5 (+ extra) |
| Long report or lease excerpt to a concise brief, check figures and terms | D1 · B5 · Task 1.6 |
| Guided Excel: ask, formula, chart, verify an observation | D1 · B6 · Task 1.7 |
| Revisit Excel: compare, unusual result, observation vs assumption | D2 · B1 · Task 2.1 |
| First-draft PowerPoint from a prompt or document; refine structure and facts | D2 · B2 · Task 2.2 |
| Reusable multi-step prompts (taught as Copilot skills, Agent Builder fallback); move outputs between apps | D2 · B3 · Task 2.3 |
| Mini Project: one low-risk task, 2 to 3 apps, facilitator feedback | D2 · Mini Project · Task 2.4 |
| Quality checklist, demonstrations, practical next step | D2 · B3, Mini Project refine and demos, next step |
| About half of Day 2 for the Mini Project | 130 of the 260 teaching minutes on Day 2 |
| Every outcome (section 2) | taught as above; outcomes 1 to 7 map to Tasks 1.2, 1.5/1.6, 1.4/1.5, 1.7/2.1, 2.2, 2.3, 2.4 |

## 9 · Decisions
- **Prompting framework (your decision, 1 Dec):** Microsoft's current official method, Goal, Context, Source, Expectations, replaces CTFT, with Microsoft's diagram on the slide, the day page and the cheat sheet, credited to support.microsoft.com ("Write a great prompt in Microsoft 365 Copilot", "Get better Copilot responses with great prompting"). This differs from the outline Mabanee received ("Context, Task, Format and Tone"); the slide names the outline's term once so the two connect.
- **Reusable routines (your decision, 1 Dec):** Copilot skills replace "reusable multi-step prompts" (Day 2 Block 3, Task 2.3, the Mini Project, MAP Q12). Facts from support.microsoft.com ("Create and edit skills with Copilot"): skills in Copilot Chat are reusable instructions with optional files; you create one by describing the workflow (outcome, steps, rules, output format, source files); you run it from Agents and Skills or let Copilot use it automatically; admins can manage skill availability. Fallback in the room: an Agent Builder agent with the same instructions. No Copilot Studio, as the outline asks.
- **Heads-up to BD or Education:** not needed (your decision); recorded here only.
- **Content base:** the Burgan Copilot for Beginners workshop, as the library says ("reuse it for Mabanee"). Its teaching (the boundary, the verify habit, promised vs outstanding, a lab per day, the cheat-sheet cards) is kept and re-skinned. **The Mabanee outline is the scope**, so its order wins where the two differ: Excel moves into Day 1 and returns on Day 2; PowerPoint is on Day 2; half of Day 2 is the Mini Project; no Teams meeting-summary exercise (removed by Education on 26 Oct).
- **Fictional company:** Qurtuba Gate Properties (mall, hotel, leasing). Mabanee's real name, The Avenues and its tenants never appear on sample data.
- **Brand mix:** client colors from the logo: primary copper `#B4532A` (the logo's copper darkened so white text reaches 4.5:1), secondary rose `#A8455F`. The logo has gray text on a transparent ground, which disappears on the CODED navy, so the build uses a copy with the gray letters turned white (colored mark unchanged). The color logo stays for light backgrounds.
- **Licence assumption:** full Microsoft 365 Copilot in Word, Outlook, Excel and PowerPoint (the outline asks for in-app exercises). Every task also has a Copilot Chat path (upload the file) and a backup result, in case an app is not licensed in the room.
- **Product facts checked 1 Dec 2026** on Microsoft's own pages: Copilot in Excel works on files in OneDrive or SharePoint, on data formatted as a table, and can generate formula columns, charts and PivotTables (support.microsoft.com, "Get started with Copilot in Excel", "Generate formula columns and rows with Copilot in Excel", "Frequently asked questions about Copilot in Excel"); Copilot can draft, rewrite and summarize in Word, summarize threads and draft replies in Outlook, and create a presentation from a prompt or a file in PowerPoint (support.microsoft.com, "What you can do with Microsoft Copilot"); grounding, permissions and Enterprise Data Protection (learn.microsoft.com, "What is Microsoft 365 Copilot?"). Each feature is re-checked against these pages while the kit is written.
- **Schedule:** 9:00 to 15:00 both days; Dhuhr is about 11:30 in Kuwait on these dates, so lunch and Dhuhr is 11:45-12:30 on Day 1 and 11:35-12:15 on Day 2; a short break about every hour; no break slides (the ☕ button).
- **MAP:** 13 questions (Day 1: 8, Day 2: 5), re-skinned from the Burgan Copilot skills map so results compare; 10 minutes; PRE at 09:10 on Day 1, POST at 14:35 on Day 2; then the final survey.
- **Labs:** one browser lab per day, as Burgan had.
- **Practice questions:** none (Burgan had none).
- **No PDFs, no videos.**
- **Repo:** public in JoinCODED, by your decision (the skill's default is private). Answers stay under `/staff` on the site and in `_source/`.
- **Survey drafts:** the approval is the confirmation for creating and updating the three drafts in a new folder "Microsoft Copilot for Beginners · Mabanee (Dec 26)", linked to cohort MABCP-Dec/Dec-26.

## 10 · Approval
Approved by Ali Taqi (instructor) on 1 Dec 2026 after a block-by-block briefing. Changes from that briefing are in this file: Microsoft's four prompt elements with Microsoft's diagram; Copilot skills with Agent Builder fallback; card numbers and passwords red, civil IDs amber, business numbers green; the company template file; the Word copy of the email thread; demos by volunteers then picks. Shipping: build, then stop once to show the built site before publishing the surveys and deploying.

## 11 · Missing facts (answered)
- Where the survey QR codes go.
- Which Copilot the participants have in the room (the default above).
- The Slack channel for the team message.
