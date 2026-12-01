# -*- coding: utf-8 -*-
"""Single source of truth for the program shape: days, blocks, outcomes, widget sentence, cards, MAP test.
Microsoft Copilot for Beginners · CODED × Mabanee · client workshop (approved handoff, 1 Dec 2026).
The fictional company is Qurtuba Gate Properties (data.py). Mabanee appears only as the client."""
import data as D

TITLE = "Microsoft Copilot for Beginners"
SUBTITLE = "Ask Copilot well, check what it gives you, and turn a weekly routine into a skill"
CODE = "mabanee-copilot"
BRAND = "CODED × Mabanee"
TOOL_MODE = "ai"                       # prompt players, opener, next-word widget, prompt sheets, safe-use card
CLIENT = {"name": "Mabanee", "short": "Mabanee", "primary": "#A24A26", "secondary": "#A8455F", "logo": "mabanee-logo-white.png",
          "logo_scale": 1.0, "url": "https://www.mabanee.com"}   # colors from the Mabanee logo (copper darkened for 4.5:1, rose)
DATES = "Wed 2 and Thu 3 December 2026"
DAYDATE = {1: "Wednesday 2 Dec", 2: "Thursday 3 Dec"}
HOURS = "09:00-15:00"
VENUE = "Hilton Garden Inn, The Avenues"
TOOL = "Copilot"
TOOLS = "Microsoft 365 Copilot in Word, Outlook, Excel and PowerPoint, and Copilot Chat"
NDAYS = 2
YEAR = 2026
SAMPLE_NOTE = "All sample files are fictional, made for training. Qurtuba Gate Properties is not a real company."
THRU = "Copilot drafts. You check. You decide."
STORY = ("Both days use Qurtuba Gate Properties, a fictional Kuwaiti company with a mall, a hotel and a leasing team. "
         "Every file is made up, so you can practice safely. Short breaks about every hour, and lunch with Dhuhr prayer each day.")
AUDIENCE = "20 Mabanee employees from leasing, mall operations, hotel and guest services, marketing, facilities, finance and HR"

FILE_PARK = "qurtuba-parking-works-notes.docx"
FILE_ACEML = "qurtuba-tenant-ac-thread.eml"
FILE_ACDOC = "qurtuba-tenant-ac-thread.docx"
FILE_BOOK = "qurtuba-hotel-booking-inquiry.eml"
FILE_LEASE = "qurtuba-lease-renewal-excerpt.docx"
FILE_FOOT = "qurtuba-mall-footfall-sales-2026.xlsx"
FILE_CATCH = "qurtuba-footfall-day1-catchup.xlsx"
FILE_Q3 = "qurtuba-q3-leasing-update.docx"
FILE_TPL = "qurtuba-company-template.pptx"
FILE_MESSY = "qurtuba-messy-leasing-deck.pptx"
FILE_HOTEL = "qurtuba-hotel-occupancy-nov-2026.xlsx"
FILE_PACK = "qurtuba-mini-project-pack.docx"

SOURCES = {
 "prompt": ("Write a great prompt in Microsoft 365 Copilot (Microsoft Support)", "https://support.microsoft.com/en-us/microsoft-365-copilot/write-a-great-prompt-in-microsoft-365-copilot"),
 "better": ("Get better Copilot responses with great prompting (Microsoft Support)", "https://support.microsoft.com/en-us/microsoft-365-copilot/get-better-copilot-responses-with-great-prompting"),
 "skills": ("Create and edit skills with Copilot (Microsoft Support)", "https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot"),
 "excel": ("Get started with Copilot in Excel (Microsoft Support)", "https://support.microsoft.com/en-us/office/get-started-with-copilot-in-excel-d7110502-0334-4b4f-a175-a73abdfc118a"),
 "m365": ("What is Microsoft 365 Copilot? (Microsoft Learn)", "https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-overview"),
}

# the seven outcomes of the workshop (handoff section 2): the MAP confidence items and the final survey "I can" items
OUTCOMES = ["I can write and refine a prompt with a goal, context, source and expectations.",
            "I can summarize a document or an email thread with Copilot and check it against the source.",
            "I can produce a useful draft in Word and a reply in Outlook in the right tone.",
            "I can analyze a small operational table in Excel with Copilot and state one checked observation.",
            "I can create and improve a short presentation from reviewed information.",
            "I can turn a routine into a Copilot skill and move checked output across Microsoft 365 apps.",
            "I can apply data-handling and human-review checks before anything leaves my hands."]

DAYS = {
1: {"title": "Clearer communication and everyday analysis", "claim": "A clear prompt and a one-minute check turn Copilot into a reliable colleague.",
    "sub": "Learn how Copilot works, ask with a goal, context, source and expectations, then draft, reply, brief and analyze, checking every result against its source.",
    "brief": ("Day 1 follows one Qurtuba Gate morning. A parking notice in Word, a reply to an unhappy tenant in Outlook, a lease brief for the leasing committee, "
              "and a footfall chart in Excel. Each result is checked against its source before it goes anywhere."),
    "artifact": "A parking notice, a tenant reply, a lease brief and a checked footfall chart",
    "blocks": [("09:00-09:10", "Welcome and laptop check", "Sign in to Microsoft 365 and open Copilot Chat"),
               ("09:10-09:20", "Pre-MAP test", "10 minutes. Scan the QR code. It also checks your laptop"),
               ("09:20-09:30", "Opener: a weak prompt and a strong prompt", "The same request, two results"),
               ("09:30-10:15", "Block 1 · How Copilot works", "What it predicts, what it can see, where it is wrong · Task 1.1"),
               ("10:15-10:25", "Break", ""),
               ("10:25-11:15", "Block 2 · The four elements and the data rules", "Goal, Context, Source, Expectations · green, amber, red · Tasks 1.2 and 1.3"),
               ("11:15-11:45", "Block 3 · Word", "Draft, rewrite and summarize · Task 1.4"),
               ("11:45-12:30", "Lunch and Dhuhr prayer", ""),
               ("12:30-13:15", "Block 4 · Outlook", "Summarize the thread, draft the reply · Task 1.5"),
               ("13:15-13:45", "Block 5 · Long documents", "From a lease to a checked brief · Task 1.6"),
               ("13:45-13:55", "Break", ""),
               ("13:55-14:45", "Block 6 · Excel", "Ask, calculate, chart, verify · Task 1.7"),
               ("14:45-15:00", "Wrap", "What you built, one habit, and the hook for Day 2")],
    "outcomes": ["Explain why Copilot can be <b>fluent and wrong</b>.",
                 "Prompt with <b>goal, context, source, expectations</b>.",
                 "Sort data: <b>green, amber, red</b>.",
                 "Draft in <b>Word</b>, reply in <b>Outlook</b>, brief a <b>lease</b>.",
                 "Get an <b>Excel</b> formula and chart, then verify."]},
2: {"title": "From information to a practical work solution", "claim": "Checked outputs move between apps, and a Copilot skill turns them into a routine.",
    "sub": "Separate facts from assumptions in Excel, build a deck in the company template, turn a weekly task into a Copilot skill, then build your own Mini Project.",
    "brief": ("Day 2 starts with one number that does not add up. You test a claim against the data, turn a leasing report into a deck in the company template, "
              "and teach Copilot a weekly routine as a skill. About half the day is your Mini Project: one Qurtuba Gate task from source to checked output."),
    "artifact": "A six-slide deck, a Copilot skill and one completed Mini Project",
    "blocks": [("09:00-09:10", "Callback", "Yesterday's chart and three quick questions"),
               ("09:10-09:50", "Block 1 · Fact or assumption", "Compare, find the unusual result, test the claim · Task 2.1"),
               ("09:50-10:30", "Block 2 · PowerPoint", "A deck from a reviewed document, in the company template · Task 2.2"),
               ("10:30-10:40", "Break", ""),
               ("10:40-11:20", "Block 3 · Skills and the checklist", "Turn a routine into a Copilot skill · Task 2.3"),
               ("11:20-11:35", "Mini Project kickoff", "Choose a scenario and plan · Task 2.4"),
               ("11:35-12:15", "Lunch and Dhuhr prayer", ""),
               ("12:15-13:30", "Mini Project: build", "Two or three apps, one checked output"),
               ("13:30-13:40", "Break", ""),
               ("13:40-14:20", "Mini Project: refine, demonstrations and feedback", "Peer check, then about five demos"),
               ("14:20-14:35", "Next step and wrap", "One routine you will turn into a skill next week"),
               ("14:35-14:45", "Post-MAP test", "The same test as Day 1"),
               ("14:45-15:00", "Final survey and close", "About 5 minutes")],
    "outcomes": ["Tell a <b>supported observation</b> from an <b>assumption</b> in Excel.",
                 "Create a <b>six-slide deck</b> from a reviewed document in the <b>company template</b>.",
                 "Turn a weekly routine into a <b>Copilot skill</b>.",
                 "Run the <b>quality checklist</b> before anything goes out.",
                 "Complete one <b>Mini Project</b> with checked business outputs."]},
}

# minutes inside each teaching session (lesson plan; the validator checks that they follow each other and fill the session)
SEGMENTS = {
 1: [("09:30-10:15", "Block 1 · How Copilot works", [("09:30", 5, "Story: the confident, wrong answer"), ("09:35", 20, "Concepts: prediction, fluent and wrong, what Copilot can see, the app tour"),
        ("09:55", 5, "Demo 1.1: the next-word widget"), ("10:00", 3, "Quick check"), ("10:03", 10, "Task 1.1: ask, then catch it"), ("10:13", 2, "Debrief")]),
     ("10:25-11:15", "Block 2 · The four elements and the data rules", [("10:25", 4, "Story: the generic parking notice"), ("10:29", 10, "Concepts: Goal, Context, Source, Expectations (Microsoft's diagram)"),
        ("10:39", 6, "Demo 1.2: the four elements, one at a time"), ("10:45", 2, "Quick check"), ("10:47", 12, "Task 1.2: fix three weak prompts"),
        ("10:59", 6, "The data rules: green, amber, red"), ("11:05", 4, "Demo 1.3: the card sort"), ("11:09", 6, "Task 1.3: one prompt from your own job")]),
     ("11:15-11:45", "Block 3 · Word", [("11:15", 3, "Story: the notice due by noon"), ("11:18", 6, "Concepts: draft, rewrite, refer to a file"),
        ("11:24", 4, "Demo 1.4: Draft with Copilot, then a guest letter"), ("11:28", 2, "Quick check"), ("11:30", 13, "Task 1.4: the parking notice"), ("11:43", 2, "Debrief")]),
     ("12:30-13:15", "Block 4 · Outlook", [("12:30", 4, "Story: eleven emails after two days away"), ("12:34", 10, "Concepts: promised vs outstanding, tone, check before send"),
        ("12:44", 6, "Demo 1.5: Summarize, then Draft with Copilot"), ("12:50", 3, "Quick check"), ("12:53", 18, "Task 1.5: the tenant reply"), ("13:11", 4, "Debrief")]),
     ("13:15-13:45", "Block 5 · Long documents", [("13:15", 3, "Story: ten minutes before the committee"), ("13:18", 6, "Concepts: brief, maker-checker, quote the clause"),
        ("13:24", 4, "Demo 1.6: the lease brief"), ("13:28", 2, "Quick check"), ("13:30", 13, "Task 1.6: the lease brief"), ("13:43", 2, "Debrief")]),
     ("13:55-14:45", "Block 6 · Excel", [("13:55", 4, "Story: the general manager's question"), ("13:59", 10, "Concepts: table and OneDrive, ask, formula column, chart, verify"),
        ("14:09", 8, "Demo 1.7: Copilot in Excel"), ("14:17", 3, "Quick check"), ("14:20", 20, "Task 1.7: the November footfall check"), ("14:40", 5, "Debrief")])],
 2: [("09:10-09:50", "Block 1 · Fact or assumption", [("09:10", 3, "Story: the café claim"), ("09:13", 8, "Concepts: compare, unusual result, fact or assumption"),
        ("09:21", 6, "Demo 2.1: explain the formula, check the Events sheet"), ("09:27", 3, "Quick check"), ("09:30", 16, "Task 2.1: fact or assumption"), ("09:46", 4, "Debrief")]),
     ("09:50-10:30", "Block 2 · PowerPoint", [("09:50", 3, "Story: six slides by noon"), ("09:53", 8, "Concepts: a deck from a file in the template, one message per slide"),
        ("10:01", 6, "Demo 2.2: Copilot in PowerPoint"), ("10:07", 3, "Quick check"), ("10:10", 17, "Task 2.2: the leasing update deck"), ("10:27", 3, "Debrief")]),
     ("10:40-11:20", "Block 3 · Skills and the checklist", [("10:40", 3, "Story: the same update every Sunday"), ("10:43", 8, "Concepts: a skill, the relay between apps, the checklist"),
        ("10:51", 6, "Demo 2.3: create and run a skill"), ("10:57", 3, "Quick check"), ("11:00", 16, "Task 2.3: the weekly occupancy skill"), ("11:16", 4, "Debrief")]),
     ("13:40-14:20", "Mini Project: refine, demonstrations and feedback", [("13:40", 15, "Refine and peer check with the checklist"), ("13:55", 25, "About five demonstrations with feedback")])],
}

# ------------------------------------------------------------------ next-word widget: a Qurtuba Gate sentence about a tenant problem
LLM_TREE = {
 "start": {"prompt": f"The tenant in unit {D.TENANT_UNIT} reported a broken", "opts": [["air", 38], ["door", 22], ["light", 17], ["window", 12], ["sign", 7], ["promise", 3], ["camel", 1]]},
 "air": [["conditioner", 72], ["vent", 16], ["duct", 10], ["guitar", 1]],
 "door": [["handle", 44], ["lock", 32], ["sensor", 22], ["dream", 1]],
 "light": [["fitting", 42], ["switch", 32], ["panel", 24], ["melody", 1]],
 "_2": [["panel", 40], ["frame", 30], ["fixture", 26], ["melody", 1]],
 "conditioner": [["on Tuesday.", 46], ["last night.", 30], ["in the stockroom.", 22], ["on the moon.", 1]],
 "vent": [["near the till.", 44], ["on Tuesday.", 30], ["above the door.", 24], ["on the moon.", 1]],
 "handle": [["on Tuesday.", 44], ["at the back.", 30], ["near the till.", 24], ["on the moon.", 1]],
 "lock": [["on the stockroom.", 44], ["last night.", 30], ["on Tuesday.", 24], ["on the moon.", 1]],
 "_3": [["on Tuesday.", 44], ["last night.", 30], ["near the till.", 24], ["on the moon.", 1]],
}

# ------------------------------------------------------------------ Task 1.2: three weak Qurtuba Gate prompts and a four-element rewrite of each
REWRITE = [("Write a guest letter.",
            f"Goal: write a short letter to guests at {D.HOTEL}. Context: level {D.PARK_LEVEL} of the car park closes at night from {D.PARK_DATES} for {D.PARK_REASON}; guests use {D.PARK_VALET}. "
            f"Source: use only the attached file {FILE_PARK}. Expectations: under 120 words, warm and clear, with the dates and the valet detail."),
           ("Remind the tenants.",
            f"Goal: write a reminder email to all tenants in {D.MALL}. Context: the National Day decoration plan is due from each store; the mall team needs it to book the installers. "
            f"Source: use the dates in the attached campaign brief. Expectations: polite, under 100 words, one clear deadline and one contact."),
           ("Post about the festival.",
            f"Goal: write a social media post for the {D.FESTIVAL[0]} in {D.FESTIVAL[1]}. Context: families with young children in Kuwait; the festival runs {D.FESTIVAL[2]}. "
            f"Source: use the dates on the Events sheet of {FILE_FOOT}. Expectations: friendly, under 50 words, with one clear call to visit.")]

# ------------------------------------------------------------------ the quality checklist (Day 2 Block 3, cheat sheet, Mini Project)
CHECKS = list(D.CHECKLIST)

# ------------------------------------------------------------------ the safe-use card and the card sort (Day 1, Block 2)
SAFE = [("green", "Green: go ahead", "Business data the task needs, in the approved Copilot, signed in with your work account. Fictional samples. Public facts.",
         ["Monthly footfall and sales by zone", "Hotel occupancy and room revenue", "Rents in a lease you work on", "The Qurtuba Gate sample files"]),
        ("amber", "Amber: only when the task needs it", "Civil IDs and other personal details of tenants, guests or staff. Use them only when the task truly needs them and Mabanee's policy allows it.",
         ["A guest's name and room number for a reply", "A tenant contact's phone number", "A staff member's civil ID for an HR form"]),
        ("red", "Red: never in a prompt", "Payment card numbers and passwords. They stay in the systems built to protect them.",
         ["A guest's payment card number", "Your Microsoft 365 password", "A system login shared by a colleague"])]
SORT = [("Ask Copilot to compare footfall by zone for November", "green"), ("Paste a guest's payment card number to check a booking", "red"),
        ("Summarize the Q3 leasing update for the committee", "green"), ("Add a tenant contact's phone number to a reply that needs it", "amber"),
        ("Share your password so Copilot can open a system", "red"), ("Draft a reply that names the guest and the room number", "amber"),
        ("Rewrite your own notice to tenants", "green"), ("Add one staff member's civil ID to the HR form that needs it", "amber")]
SAFE_SKILL = "1.3"
RISKS = [("Wrong facts", "Copilot predicts words. It can be fluent and wrong.", "Check every name, date, number and promise against the source."),
         ("More data than the task needs", "A whole file or a civil ID pasted when one line would do.", "Business numbers: yes. Personal details: only what the task needs."),
         ("Over-trust", "A neat table or a confident sentence looks like checked work.", "Check two or three numbers yourself. A person decides before it goes out.")]

# ------------------------------------------------------------------ cheat sheet and take-home guide (handoff section 5)
CHEAT = [("Part 1 · Ask well", "The four elements of a good prompt", "Microsoft's own method. Expectations only when the first answer misses.",
          [("Goal", "What response you want", "Draft a notice to all tenants about the car park works.", "Start with the action."),
           ("Context", "Why you need it and who is involved", f"Level {D.PARK_LEVEL} closes at night from {D.PARK_DATES}. Tenants open early.", "The reason and the reader."),
           ("Source", "Which file, email or sample to use", f"Use only the attached file {FILE_PARK}.", "Put the source last: Copilot gives it more weight."),
           ("Expectations", "How Copilot should respond", "Under 120 words, calm, with the dates and one contact.", "Often Copilot gets tone and format right. Add this when it does not.")],
          "Goal · Context · Source · Expectations. Then steer with one follow-up."),
         ("Part 2 · One move per app", "Copilot across Microsoft 365", "The same four elements, pointed at a different app.",
          [("Word", "Draft, rewrite, summarize", "Draft with Copilot from your notes, then: rewrite it as a short letter for hotel guests.", "Check every date and level after a rewrite."),
           ("Outlook", "Summarize the thread, draft the reply", "Summarize: what was promised, what is still open. Then Draft with Copilot.", "Use the latest date in the thread, not the first one."),
           ("Excel", "Ask, calculate, chart", "Which zone grew most from October to November? Add a Sales per visitor column.", "A table works best. Save the file in OneDrive."),
           ("PowerPoint", "A deck from a file", f"Open the company template. Create a presentation from {FILE_Q3}.", "One message per slide. Check every number.")],
          "Word drafts. Outlook triages. Excel answers. PowerPoint presents."),
         ("Part 3 · Check before it goes out", "The quality checklist", "Five checks, every time.",
          [(a, b, "", "") for a, b in CHECKS],
          "Fluent is not the same as correct."),
         ("Part 4 · Make it a routine", "Copilot skills", "Teach Copilot a weekly task once. Run it every week.",
          [("Create", "Describe the routine", "Create a skill called Weekly hotel occupancy update. Every Sunday I upload the occupancy file...", "Copilot asks questions back. Answer them."),
           ("Save", "Save skill", "Click Save skill on the card. The skill appears under Plugins, then Added.", "A switch lets Copilot use it automatically."),
           ("Run", "Try skill, or + then More", "In a new chat: + → More → Chat with agents and skills. Pick the skill, attach the new file.", "Check the result with the checklist."),
           ("Fallback", "Agent Builder", "If Skills are off, build the same instructions as an agent in Agent Builder.", "Same routine, same checks.")],
          "Describe it once. Check it every time.")]
CHEAT_LEDE = "Microsoft's four elements of a good prompt, one move per app, the quality checklist and Copilot skills. On one page."
GUIDE_INTRO = "Repeat what you built, on your own work, safely. Start with business data the task needs. Follow Mabanee's data policy first."
GUIDE = [("Week 1", ["Write one four-element prompt every day: goal, context, source, expectations.", "Run the quality checklist on everything Copilot drafts for you."]),
         ("Week 2", ["Ask Copilot in Excel one question about a real table. Check two numbers yourself.", "Write down one observation and say whether it is supported or an assumption."]),
         ("Week 3", ["Pick one task you do every week.", "Turn it into a Copilot skill. If Skills are off, use Agent Builder."]),
         ("Week 4", ["Run the skill on the new week's file. Improve one instruction.", "Share the skill, or its instructions, with one colleague on your team."])]
GUIDE_HABIT = "Copilot drafts. You check. You decide. Mabanee's data policy comes first."
GUIDE_META = [("home", "Your own work, safely"), ("list", "A four-week plan"), ("shield", "Policy first")]

# ------------------------------------------------------------------ MAP test: the same 13 questions before and after (approved handoff, section 6)
CONFIDENCE = OUTCOMES
MAP = [
 # Day 1 (8)
 {"q": "When Copilot answers you, what is it doing?",
  "o": ["Looking up the answer in a checked list of facts", "Predicting likely words from patterns and your content", "Searching only the public internet for each answer", "Copying an answer that a Microsoft employee wrote down earlier"],
  "a": 1, "day": 1, "topic": "How Copilot works", "where": "Day 1 · Block 1 · prediction and the next-word widget"},
 {"q": f"Fahad asks a public chatbot for {D.SHORT}'s parking fee. It gives a confident, wrong answer. What is this called?",
  "o": ["A sync error between two apps on his laptop", "A problem with his account permissions", "A hallucination: a fluent but false answer", "A slow or delayed response from the server"],
  "a": 2, "day": 1, "topic": "Fluent and wrong", "where": "Day 1 · Block 1 · hallucination"},
 {"q": "When Copilot uses your work content, which files can it draw on?",
  "o": ["Any file in the company, whoever owns or saved it", "Every email sent inside your department", "Only content you already have permission to open", "Only the pages it finds on the public web"],
  "a": 2, "day": 1, "topic": "What Copilot can see", "where": "Day 1 · Block 1 · grounding and permissions"},
 {"q": "Under Enterprise Data Protection, what happens to your prompts and company data?",
  "o": ["They stay in your organization's tenant and do not train the model", "They are shared to help train Microsoft's public AI models", "Other Microsoft customers can search for them and read them", "They are saved only on your laptop and never in the cloud"],
  "a": 0, "day": 1, "topic": "Enterprise Data Protection", "where": "Day 1 · Block 1 · Copilot vs a public chatbot"},
 {"q": "You ask Copilot to “summarize the parking update”, and it summarizes the wrong document. Which element of the prompt was missing?",
  "o": ["Goal", "Context", "Expectations", "Source"],
  "a": 3, "day": 1, "topic": "The four elements", "where": "Day 1 · Block 2 · Goal, Context, Source, Expectations"},
 {"q": "Copilot's draft of the parking notice is close, but too long and too formal. What is the best next step?",
  "o": ["Start again with a completely new prompt", "Ask it to make the draft shorter and warmer", "Send it as it is, because Copilot wrote it", "Delete it and rewrite the whole notice by hand"],
  "a": 1, "day": 1, "topic": "Iterate", "where": "Day 1 · Blocks 2 and 3 · steer with a follow-up"},
 {"q": "A tenant complains about a broken air conditioner, and you want Copilot's help with the reply. What should you put in the prompt?",
  "o": ["The tenant's civil ID and contract number, for accuracy", "The full tenant file, so Copilot has every detail", "The situation and the facts the reply needs", "Nothing: Copilot should never help with tenants"],
  "a": 2, "day": 1, "topic": "Data handling", "where": "Day 1 · Block 2 · green, amber, red; Block 4 · the tenant reply"},
 {"q": "Copilot's brief of a lease gives the renewal rent. Before it goes to the leasing committee, what do you do?",
  "o": ["Trust it, because Copilot read the whole lease", "Round it to the nearest hundred dinars first", "Check it against the rent clause in the lease", "Ask Copilot again whether it is sure"],
  "a": 2, "day": 1, "topic": "Verify against the source", "where": "Day 1 · Block 5 · the lease brief"},
 # Day 2 (5)
 {"q": "Before you ask Copilot in Excel about the footfall data, what helps most?",
  "o": ["Data formatted as a table, in a file saved in OneDrive", "The file has more than ten thousand rows of data", "The workbook is shared with the whole team first", "The sheet already has two or three charts in it"],
  "a": 0, "day": 2, "topic": "Copilot in Excel", "where": "Day 1 · Block 6 and Day 2 · Block 1 · table and OneDrive"},
 {"q": "Zone C visitors rose 38% in November. Copilot says “the new café caused it”. What is this statement?",
  "o": ["A checked fact, because Copilot calculated it", "An assumption to check against the events list", "A formula error that Excel will flag in red", "Proof that the new café should move to a bigger unit"],
  "a": 1, "day": 2, "topic": "Fact or assumption", "where": "Day 2 · Block 1 · supported observation vs assumption"},
 {"q": "Copilot's Excel formula gives a total you did not expect. What do you do?",
  "o": ["Use it, because Copilot formulas are always correct", "Ask it to explain the formula, then check the data", "Delete the column and move on to the next task", "Decide that the data in the file must be wrong"],
  "a": 1, "day": 2, "topic": "Explain the formula", "where": "Day 2 · Block 1 · explain the formula"},
 {"q": "You send the same hotel occupancy update every Sunday. What is the best Copilot habit?",
  "o": ["Type the same request again from memory each week", "Turn the routine into a Copilot skill and run it", "Ask a colleague to write the update for you instead", "Avoid Copilot for any work you do every week"],
  "a": 1, "day": 2, "topic": "Copilot skills", "where": "Day 2 · Block 3 · turn a routine into a skill"},
 {"q": "Copilot drafted a letter to a tenant. Who is accountable for what is sent?",
  "o": ["Microsoft, because it built Copilot", "Copilot, because it wrote the draft", "The IT team, because they set it up", "You, the person who reviews and sends it"],
  "a": 3, "day": 2, "topic": "A person decides", "where": "Day 2 · Block 3 · the quality checklist (Owner)"},
]
MAP_KEY = " · ".join(f"{i} {'abcd'[q['a']]}" for i, q in enumerate(MAP, 1))

LLM = {"tree": LLM_TREE, "foot": "Percentages are illustrative."}
SORT_LABELS = {"green": "Green · go ahead", "amber": "Amber · only when the task needs it", "red": "Red · never in a prompt"}

# ------------------------------------------------------------------ the approved slide plan (the validator checks the decks against it)
SLIDES = {1: 64, 2: 50}

# ------------------------------------------------------------------ MAP tests and the final survey (CODED portal; ids filled after the drafts exist)
PORTAL = "https://platform.joincoded.com/sv/"
_SLUG = "coded-mabanee-microsoft-copilot-for-beginners-"
FORMS = {
    "pre":    {"name": "Pre-MAP test", "when": "Day 1 · Wed 2 Dec · 09:10", "slug": _SLUG + "map-test-pre-day-1", "url": PORTAL + _SLUG + "map-test-pre-day-1", "id": "8256ac93-9008-4525-9acd-cc9a0d7ecb77"},
    "post":   {"name": "Post-MAP test", "when": "Day 2 · Thu 3 Dec · 14:35", "slug": _SLUG + "map-test-post-day-2", "url": PORTAL + _SLUG + "map-test-post-day-2", "id": "795145a3-b305-4117-9920-2658dd3e4bed"},
    "survey": {"name": "Final satisfaction survey", "when": "Day 2 · Thu 3 Dec · 14:45", "slug": _SLUG + "final-satisfaction-survey", "url": PORTAL + _SLUG + "final-satisfaction-survey", "id": "f282d073-f532-4f84-8582-e1ba0822fa35"},
}
SURVEY_PLACES = ["slides", "staff"]      # the approval answer: slides and trainer pages, never the public site
MAP_MIN = 10

# ------------------------------------------------------------------ the workshop home (hub)
DAYS[1].update({"cat": "Communicate and analyze", "icon": "mail", "tag": "four elements · Word · Outlook · Excel",
                "bullets": ["How Copilot works, what it can see, and why it can be wrong", "Goal, Context, Source, Expectations, and the data rules",
                            "A notice in Word, a tenant reply in Outlook, a lease brief and a footfall chart in Excel"]})
DAYS[2].update({"cat": "Put it to work", "icon": "dash", "tag": "PowerPoint · skills · Mini Project",
                "bullets": ["Fact or assumption: test a claim against the data", "A six-slide deck in the company template, then a Copilot skill for a weekly routine",
                            "Your Mini Project: one task from source pack to checked output"]})
HUB = {
    "headline": ["Microsoft Copilot", "for Beginners"],
    "sub": ("A two-day, hands-on workshop for Mabanee teams. Ask Copilot with a clear goal, context, source and expectations. Draft in Word, reply in Outlook, "
            "analyze in Excel, present in PowerPoint, and turn a weekly routine into a Copilot skill. Check everything before it goes out."),
    "meta": "Microsoft 365 Copilot",
    "program_title": "Two days, from a first prompt to a routine Copilot runs for you every week.",
    "program_lead": ("One fictional Kuwaiti company, Qurtuba Gate Properties, carries both days: a mall with three zones, a 210-room hotel and a leasing team. "
                     "Every file is made up, so you can practice safely. Bring your laptop, signed in to Microsoft 365 with your work account."),
    "habit_eyebrow": "How the days run", "habit_title": "Copilot drafts. You check.",
    "habit_text": "Copilot drafts. You check. You decide. Run the five checks before anything goes out:", "habit_list": CHECKS,
    "files_title": "One company. One story both days.",
    "takeaway_text": ("The cheat sheet: the four elements of a good prompt, one move per app, the quality checklist and Copilot skills. "
                      "The safe-use card says what is green, amber and red. The take-home guide gives a four-week plan. Every prompt of each day is on that day's prompt sheet with a COPY button."),
    "map_text": "13 questions. The same on Day 1 and Day 2. Not graded. It shows what the workshop changes.",
    "about": "Microsoft Copilot for Beginners is a CODED Professionals workshop for Mabanee.",
    "day_tool_note": "Use Microsoft 365 Copilot in the apps, or Copilot Chat, signed in with your Mabanee work account.",
}
SHEET = {"howto": ["<b>Watch the trainer first.</b> Then find the same card here.",
                   "<b>Download the file</b> on the card and save it to your OneDrive. Open it in Word, Outlook, Excel or PowerPoint, then open Copilot in the app.",
                   "Click <b>COPY</b>, paste the prompt into Copilot, then press <code>Enter</code>.",
                   "<b>No Copilot in the app?</b> Open Copilot Chat, attach the file with <b>+</b>, and paste the same prompt.",
                   "<b>Check the answer</b> against the file before you trust it: names, dates, numbers and promises."],
         "note": "<b>Answers vary.</b> Copilot may word things differently from the trainer's screen. That is normal, and it is why we check. Use only the fictional files here, or green tasks from your own work."}
TASK_FALLBACK_LINE = "Copilot slow, or not in this app? Use Copilot Chat with the file, or continue from the backup."

# ------------------------------------------------------------------ the safe-use card (the AI branch's card page)
CARD = {"lede": "<b>Business numbers: yes. Personal details: only what the task needs.</b> Mabanee's data policy always comes first.",
        "meta": [("shield", "Green, amber, red"), ("check", "Three risks"), ("pin", "Policy first")],
        "cards": SAFE, "risks_title": "Three risks, three habits", "risks_head": ["Risk", "What it looks like", "The habit"], "risks": RISKS,
        "policy_title": "Mabanee's policy comes first",
        "policy": ["Use the Copilot your company approved, signed in with your work account.",
                   "Your enterprise account keeps prompts and data inside the company and out of model training. The rules are still about putting only what the task needs into a prompt.",
                   "Chats are saved and drafts get forwarded. A civil ID pasted once ends up in new places.",
                   "When you are not sure, treat the data as amber and ask your manager or IT first."]}

# ------------------------------------------------------------------ trainer pages: facilitator kit sections, runbook pre-flight, lesson plan intro
LESSON_INTRO = ("CODED × Mabanee client workshop. 20 employees from leasing, mall operations, hotel and guest services, marketing, facilities, finance and HR. "
                "Beginners with Copilot. Story: Qurtuba Gate Properties (fictional).")
RUNBOOK_PREFLIGHT = ["Sign in to Microsoft 365 on the presenting laptop. Open Copilot in Word, Outlook, Excel and PowerPoint and type one test prompt in each.",
                     "Save today's sample files to the presenting laptop's OneDrive. Copilot in Excel needs the file in OneDrive or SharePoint, and works best on data formatted as a table.",
                     "Open qurtuba-tenant-ac-thread.eml in Outlook. If it does not open, use the Word copy in Copilot Chat.",
                     "Copilot Chat: check that + → More → Chat with agents and skills is there (Skills). Check that Agent Builder opens (the fallback).",
                     "Open this runbook, the backup results and the answer key on your own screen. Test the projector with the deck at full screen (F)."]
FACILITATOR = [
 ("open", "Before Day 1", "confirm by Tuesday 1 December", [("ul", [
    "The three portal surveys are linked to the cohort MABCP-Dec/Dec-26. They are published only after the QA passes.",
    "Ask Mabanee IT to confirm: Copilot in Word, Outlook, Excel and PowerPoint for each participant; OneDrive saving; file downloads from the workshop site; .eml files open in Outlook.",
    "Ask whether Copilot Skills and Agent Builder are switched on. Task 2.3 needs one of them.",
    "Every live Copilot step has a backup result and a Copilot Chat path, so the day works even if one app is missing."])]),
 ("room", "Room and laptops", "pre-flight", [("ol", [
    "Tables of four, facing the screen. Pairs sit side by side for Tasks 1.2, 1.6, 2.1 and 2.3.",
    "Wi-Fi name and password on the board before 08:45.",
    "Day 1, 09:00: every laptop signs in to Microsoft 365 and opens Copilot Chat. The pre-MAP link at 09:10 is also the pre-flight check.",
    "Print one safe-use card and one cheat sheet per person."])]),
 ("failplan", "If something fails", "Plan A, B, C", [("table", [["What fails", "Plan B", "Plan C"],
    ["Copilot is slow or busy", "Keep talking about the point. Use the prompt player slide.", "Show the backup result."],
    ["No Copilot inside one app", "Copilot Chat: attach the file with + and paste the same prompt.", "Continue from the backup result."],
    ["The .eml file does not open", "Use qurtuba-tenant-ac-thread.docx in Copilot Chat.", "Pairs work from the backup summary."],
    ["Skills are switched off", "Build the same routine as an agent in Agent Builder.", "Write the skill description in Word; show the backup run."],
    ["No internet", "Phone hotspot.", "The decks, sample files and backup results work offline."]])]),
 ("demos", "Mini Project demonstrations", "13:55-14:20", [("ul", [
    "Ask for volunteers first. Then pick people so that all four scenarios are shown: A leasing pack, B performance update, C tenant or guest workflow, D marketing.",
    "About five demos of five minutes: the business need, the skill or prompts, the output, the checks, and the value.",
    "Give feedback on the five rubric points. The rubric is for feedback only, not a grade."]),
    ("table", [["Point", "What good looks like"]] + [list(r) for r in D.RUBRIC])]),
]

# ------------------------------------------------------------------ browser labs: one per day, on its own public page; answers only in the staff lab key
LABS = {
 1: {"title": "Check three Copilot results against their sources", "intro": "Work through the steps at your own pace after Task 1.5. Your done marks stay in this browser.",
     "steps": [
        {"title": "Find the latest date in the thread", "do": [f"Download {FILE_ACDOC} and read the emails in order.", "Find every date given for the technician's visit."],
         "hint": "A later email changes the first date.", "check": {"kind": "flag", "label": "Type the weekday of the technician's visit", "answer": "Saturday"},
         "answer": [("p", f"Email 4 promised {D.AC_TECH_OLD}. Email 9 moved the visit to {D.AC_TECH_NEW}, after the part arrives on {D.AC_PART_ARRIVES}.")]},
        {"title": "Check the renewal rent", "do": [f"Download {FILE_LEASE}.", "Find clause 4.1 and read both rents."],
         "hint": "Two rents sit side by side: the current rent and the renewal rent.", "check": {"kind": "flag", "label": "Type the renewal rent in KWD a month (digits only)", "answer": str(D.LEASE_RENT_NEW)},
         "answer": [("p", f"Clause 4.1: the renewal rent is {D.kwd(D.LEASE_RENT_NEW)} a month from {D.LEASE_START}. The current rent is {D.kwd(D.LEASE_RENT_NOW)}.")]},
        {"title": "Find the zone that grew most", "do": [f"Download {FILE_FOOT} and open the Footfall sheet.", "Compare October and November for each zone."],
         "hint": "Divide the change by the October number.", "check": {"kind": "flag", "label": "Type the zone, for example Zone A", "answer": D.TOP_ZONE_NOV},
         "answer": [("p", f"{D.TOP_ZONE_NOV}: {D.GROWTH_NOV[D.TOP_ZONE_NOV]}% more visitors. Zone A grew {D.GROWTH_NOV['Zone A']}% and Zone B {D.GROWTH_NOV['Zone B']}%.")]},
     ]},
 2: {"title": "Test the claims, then check the week", "intro": "Use the footfall file and the hotel file. Check each result yourself before you trust it.",
     "steps": [
        {"title": "Find the typing error", "do": [f"Open the Tenant sales sheet in {FILE_FOOT}.", "Look for a number that is far out of line with the same store's other months."],
         "hint": "One October number has an extra zero.", "check": {"kind": "flag", "label": "Type the tenant name", "answer": D.TYPO_TENANT},
         "answer": [("p", f"{D.TYPO_TENANT}, October: typed as {D.kwd(D.TYPO_WRONG)}. The true value is {D.kwd(D.TYPO_TRUE)}.")]},
        {"title": "Test the café claim", "do": ["Open the Events sheet.", "Find what happened in Zone C in November."],
         "hint": "Look for an event in Zone C between 6 and 28 November.", "check": {"kind": "flag", "label": "Type the name of the event", "answer": D.FESTIVAL[0]},
         "answer": [("p", f"The {D.FESTIVAL[0]} ran in Zone C, {D.FESTIVAL[2]}. The new café alone is an assumption; the festival is the supported explanation to check first.")]},
        {"title": "Check the hotel week", "do": [f"Open {FILE_HOTEL}.", f"Look at the week {D.WEEK_LABEL}."],
         "hint": "Find the day with the lowest occupancy that week.", "check": {"kind": "flag", "label": "Type the weekday of the lowest day", "answer": "Tuesday"},
         "answer": [("p", "Tuesday 24 November: occupancy fell from 73% to 61% (a cancelled group). The next day it rose to 81%. Both changes are more than 10 points.")]},
     ]},
}

# ------------------------------------------------------------------ portal survey payloads (surveys.py): the Arabic text and the portal settings
PROG_AR = "مايكروسوفت Copilot للمبتدئين"
CLIENT_AR = "مباني"
CONF_AR = ["أستطيع كتابة طلب (prompt) وتحسينه بتحديد الهدف والسياق والمصدر والتوقعات.",
           "أستطيع تلخيص مستند أو سلسلة رسائل بريد إلكتروني باستخدام Copilot ومراجعة الملخص مقابل المصدر.",
           "أستطيع إعداد مسودة مفيدة في Word ورد في Outlook بالأسلوب المناسب.",
           "أستطيع تحليل جدول تشغيلي صغير في Excel باستخدام Copilot وتقديم ملاحظة واحدة تم التحقق منها.",
           "أستطيع إنشاء عرض تقديمي قصير وتحسينه من معلومات تمت مراجعتها.",
           "أستطيع تحويل مهمة متكررة إلى مهارة (skill) في Copilot ونقل النتائج التي تم التحقق منها بين تطبيقات Microsoft 365.",
           "أستطيع تطبيق ضوابط التعامل مع البيانات والمراجعة البشرية قبل أن يخرج أي شيء من يدي."]
MAP_AR = [
 ("عندما يجيبك Copilot، ماذا يفعل؟", ["يبحث عن الإجابة في قائمة حقائق تم التحقق منها", "يتنبأ بالكلمات المرجّحة من الأنماط ومن محتواك", "يبحث في الإنترنت العام فقط عن كل إجابة", "ينسخ إجابة كتبها موظف في مايكروسوفت من قبل"]),
 ("يسأل فهد روبوت محادثة عاماً عن رسوم مواقف قرطبة غيت، فيعطيه إجابة واثقة لكنها خاطئة. ماذا يُسمّى هذا؟", ["خطأ في المزامنة بين تطبيقين على جهازه", "مشكلة في صلاحيات حسابه", "هلوسة: إجابة سلسة لكنها خاطئة", "استجابة بطيئة أو متأخرة من الخادم"]),
 ("عندما يستخدم Copilot محتوى عملك، ما الملفات التي يمكنه الاعتماد عليها؟", ["أي ملف في الشركة بغض النظر عن مالكه", "كل رسالة بريد داخل إدارتك", "المحتوى الذي لديك صلاحية فتحه فقط", "الصفحات التي يجدها على الإنترنت العام فقط"]),
 ("في إطار حماية بيانات المؤسسات (Enterprise Data Protection)، ماذا يحدث لطلباتك وبيانات شركتك؟", ["تبقى داخل بيئة مؤسستك ولا تُستخدم لتدريب النموذج", "تُشارك للمساعدة في تدريب نماذج مايكروسوفت العامة", "يستطيع عملاء مايكروسوفت الآخرون البحث عنها وقراءتها", "تُحفظ على جهازك فقط ولا تُحفظ في السحابة أبداً"]),
 ("تطلب من Copilot «لخّص تحديث المواقف»، فيلخّص المستند الخطأ. أي عنصر كان ناقصاً في الطلب؟", ["الهدف", "السياق", "التوقعات", "المصدر"]),
 ("مسودة Copilot لإشعار المواقف قريبة من المطلوب، لكنها طويلة ورسمية جداً. ما أفضل خطوة تالية؟", ["البدء من جديد بطلب مختلف تماماً", "أن تطلب منه جعل المسودة أقصر وأكثر ودّاً", "إرسالها كما هي لأن Copilot كتبها", "حذفها وإعادة كتابة الإشعار كله يدوياً"]),
 ("يشتكي مستأجر من عطل في المكيّف، وتريد مساعدة Copilot في الرد. ماذا تضع في الطلب؟", ["الرقم المدني للمستأجر ورقم العقد من أجل الدقة", "ملف المستأجر كاملاً حتى تتوفر كل التفاصيل", "الموقف والحقائق التي يحتاجها الرد", "لا شيء، لأن Copilot يجب ألا يساعد مع المستأجرين"]),
 ("يذكر ملخص Copilot لعقد الإيجار قيمة الإيجار عند التجديد. قبل أن يصل إلى لجنة التأجير، ماذا تفعل؟", ["تثق به لأن Copilot قرأ العقد كله", "تقرّبه إلى أقرب مئة دينار أولاً", "تتحقق منه مقابل بند الإيجار في العقد", "تسأل Copilot مرة أخرى إن كان متأكداً"]),
 ("قبل أن تسأل Copilot في Excel عن بيانات عدد الزوار، ما الذي يساعد أكثر؟", ["بيانات منسّقة كجدول في ملف محفوظ في OneDrive", "أن يحتوي الملف على أكثر من عشرة آلاف صف", "أن يكون الملف مشاركاً مع الفريق كله أولاً", "أن تحتوي الورقة على رسمين أو ثلاثة مسبقاً"]),
 ("ارتفع عدد زوار المنطقة C بنسبة 38% في نوفمبر. يقول Copilot «المقهى الجديد هو السبب». ما هذه العبارة؟", ["حقيقة مؤكدة لأن Copilot حسبها", "افتراض يجب التحقق منه مقابل قائمة الفعاليات", "خطأ في معادلة سيظهره Excel باللون الأحمر", "دليل على أن المقهى الجديد يجب أن ينتقل إلى وحدة أكبر"]),
 ("تعطي معادلة Copilot في Excel مجموعاً لم تتوقعه. ماذا تفعل؟", ["تستخدمها لأن معادلات Copilot صحيحة دائماً", "تطلب منه شرح المعادلة ثم تتحقق من البيانات", "تحذف العمود وتنتقل إلى المهمة التالية", "تقرر أن البيانات في الملف لا بد أنها خاطئة"]),
 ("ترسل تحديث نسبة إشغال الفندق نفسه كل يوم أحد. ما أفضل عادة في Copilot؟", ["كتابة الطلب نفسه من الذاكرة كل أسبوع", "تحويل المهمة إلى مهارة (skill) في Copilot وتشغيلها", "أن تطلب من زميل كتابة التحديث بدلاً منك", "تجنّب Copilot في أي عمل تكرره كل أسبوع"]),
 ("كتب Copilot مسودة رسالة إلى مستأجر. من المسؤول عمّا يُرسل؟", ["مايكروسوفت لأنها صنعت Copilot", "Copilot لأنه كتب المسودة", "فريق تقنية المعلومات لأنه أعدّه", "أنت، الشخص الذي يراجعها ويرسلها"]),
]
DAY_AR = {1: "تواصل أوضح وتحليل يومي", 2: "من المعلومات إلى حل عملي"}
SURVEY = {
    "program": "CODED × Mabanee", "program_ar": PROG_AR, "client": "Mabanee", "cohort": "MABCP-Dec/Dec-26",
    "subtitle": {"en": "CODED × Mabanee", "ar": f"CODED × {CLIENT_AR}"}, "folder": "5a8bdac9-9744-4656-9fc6-2941fc2e91ab",
    "name_prefix": "CODED × Mabanee", "note": "", "test_min": MAP_MIN,
    "confidence_ar": CONF_AR, "map_ar": MAP_AR, "day_ar": DAY_AR,
    "relevance": ("The content was high quality and relevant to my work at Mabanee.", "كان المحتوى عالي الجودة وذا صلة بعملي في مباني."),
    "hands_on": ("The hands-on parts, such as the Qurtuba Gate sample files, the prompt sheets, the in-slide demos and the Mini Project, helped me apply what I learned.",
                 "ساعدتني الأجزاء التطبيقية، مثل ملفات قرطبة غيت التدريبية وأوراق الطلبات والعروض التفاعلية داخل الشرائح والمشروع المصغّر، على تطبيق ما تعلّمته."),
    "materials": ("The program website, the cheat sheet, the safe-use card and the take-home guide were clear and useful.",
                  "كانت مواد البرنامج (الموقع وورقة المراجعة السريعة وبطاقة الاستخدام الآمن ودليل ما بعد البرنامج) واضحةً ومفيدة."),
    "logistics": ("The venue, the daily timing and access to Microsoft 365 Copilot worked well for me.",
                  "كان المكان والتوقيت اليومي وإمكانية الوصول إلى Microsoft 365 Copilot مناسباً لي."),
    "dept_label": ("Your department", "الإدارة التي تعمل بها"),
}
