# -*- coding: utf-8 -*-
"""Day 2 of Microsoft Copilot for Beginners (CODED × Mabanee): From information to a practical work solution.
One helper call is one slide. Every note is written as N(...) parts and never repeats the slide text.
opening(2) adds the cover, the outcomes and today's map; the engine adds the close slide."""
from deck import *
import content as C
import content_demos as CD
from content_demos import DEMOS
import data as D

ZC_EXTRA = D.FOOTFALL["Zone C"][-1] - D.FOOTFALL["Zone C"][-2]      # 113,240 more visitors in Zone C


def day2():
    s = opening(2)
    # ------------------------------------------------------------------ Callback · yesterday's chart (09:00-09:10)
    s.append(rule("c0rule", "c0", "Callback · Day 1", "Yesterday's chart <span class=\"hl\">raised a question.</span>",
        f"{D.TOP_ZONE_NOV} grew {D.GROWTH_NOV[D.TOP_ZONE_NOV]}% in November. Today we ask why, and whether the answer is a fact.",
        n=N(do="Show yesterday's footfall chart from Task 1.7 on the presenting laptop.", more=[f"Yesterday's checked sentence: {D.OBS_D1}"],
            say="Two quick questions on yesterday, then we go back to that chart.", expect="Most people remember that Zone C grew most.",
            silent="read the checked sentence from Task 1.7 aloud.", time="09:00-09:10")))
    s.append(check("c0chk1", "c0", "You ask Copilot to summarize the parking update, and it summarizes the wrong document. <b>Which element was missing?</b>",
        [("The goal", 0, "The goal was there: a summary. Copilot used the wrong file."),
         ("The source", 1, "Right. Name the file, and put it last in the prompt."),
         ("The expectations", 0, "Expectations shape the answer. They do not pick the file.")]))
    s.append(check("c0chk2", "c0", f"Copilot's reply to {D.TENANT} gives the technician visit as Thursday. <b>What do you do?</b>",
        [("Send it: Copilot read the whole thread", 0, "Copilot can miss a later change. The thread decides."),
         ("Check the date in the latest email first", 1, f"Right. The visit moved to {D.AC_TECH_NEW_SHORT} in a later email."),
         ("Ask Copilot whether it is sure", 0, "It may say yes again. Check the source yourself.")]))

    # ------------------------------------------------------------------ Block 1 · Fact or assumption (09:10-09:50)
    s.append(story("c1story", "c1", "Block 1 · Fact or assumption", "Thursday 3 December, 09:10",
        f"Zone C visitors jumped <b>{D.GROWTH_NOV['Zone C']}%</b> in November. Copilot says <b>“the new café drove the increase.”</b> The GM wants it in the pack.",
        "A neat answer <span class=\"hl\">is not always a true one.</span>", "Separate a supported observation from an assumption.",
        n=N(do="Ask: would you put Copilot's sentence in the board pack?", more=[f"The café is {D.NEW_CAFE}, which opened on 1 November."],
            expect="Some say yes: it sounds logical.", silent="Ask what proof the GM would want to see.", time="09:10-09:50")))
    s.append(scene("c1scene", "c1", "Block 1 · the picture", "A receipt <span class=\"hl\">or a rumor?</span>",
        "A receipt shows where a number came from. A rumor sounds right, but nobody can show you the source.",
        "Ask: can I point to it in the file?",
        [{"ground": 268}, {"doc": (130, 230), "tone": "ok", "label": "Receipt", "anim": "pop"},
         {"person": (350, 268), "tone": "dim", "label": "Rumor", "anim": "nod"},
         {"pill": "In the file", "at": (130, 70), "tone": "ok", "delay": 0}, {"pill": "Sounds right", "at": (350, 70), "tone": "bad", "delay": 1.5},
         {"magnifier": (215, 200), "tone": "hot", "anim": "bob"}],
        n=N(do="Ask: when you hear a reason in a meeting, how do you know it is true?", expect="Someone shows the data or the event.",
            silent="give an example: a sales rise that was really a holiday.", say="Copilot gives both receipts and rumors. Your job is to tell them apart.")))
    s.append(term("c1term", "c1", "Block 1 · the idea", "Supported, <span class=\"hl\">or assumed?</span>", "Observation vs assumption",
        "<b>Supported:</b> it points to data. <b>Assumed:</b> nobody checked it.",
        "“Zone C visitors rose 38%.”", "“The café <b>caused</b> it.” Check before you write it.", "An unusual result is a question, not an answer.",
        n=N(do="Read both sentences. Ask which one you can prove from the Footfall sheet.", expect="The 38% rise is in the data; the cause is not.",
            more=["A cause needs evidence: an event, a change, a date that matches."], silent="Point to the Footfall sheet: the rise is there, the reason is not.")))
    s.append(stats("c1stats", "c1", "Block 1 · the numbers", "Three numbers <span class=\"hl\">to weigh.</span>",
        [(f"+{D.GROWTH_NOV['Zone C']}%", "Zone C visitors", "October to November."),
         (f"{D.kwd(D.SPV_OCT['Zone C'], 2)} → {D.kwd(D.SPV_NOV['Zone C'], 2)}", "Sales per visitor", "More visitors, less spent each."),
         (D.kwd(D.NEW_CAFE_SALES_NOV), "New café sales", "Its whole November.")],
        "Does a small café explain the jump?", src="Source: qurtuba-mall-footfall-sales-2026.xlsx (fictional)",
        n=N(do="Ask: could one café bring more than 100,000 extra visitors?", more=[f"Zone C had {ZC_EXTRA:,} more visitors in November than in October."],
            expect="No: the café is too small to explain it.", silent="Ask what else could bring families to Zone C in November.")))
    s.append(player("c1pp", "c1", "d21"))
    s.append(task("c1task", "c1", "t21", steps=["Find the unusual result.", "Label two observations: supported or assumption.", "Find one number that looks wrong."]))
    s.append(check("c1chk", "c1", f"Debrief: the Events sheet shows the <b>{D.FESTIVAL[0]}</b> in Zone C, {D.FESTIVAL[2]}. <b>What can you write?</b>",
        [("“The new café caused the rise.”", 0, "That is still an assumption. The data points elsewhere."),
         ("“The rise matches the festival dates; check it with Marketing.”", 1, "Right. A supported link, and a named check."),
         ("“Zone C is now our most popular zone for good.”", 0, "One month with an event does not prove a lasting change.")]))
    s.append(rule("c1typo", "c1", "Block 1 · the typo", "One number was <span class=\"hl\">ten times too big.</span>",
        f"{D.TYPO_TENANT} in October: <b>{D.TYPO_WRONG:,}</b> in the file, about <b>{D.TYPO_TRUE:,}</b> in every other month's pattern. Copilot added it without a question.",
        n=N(do="Show the Tenant sales sheet. Sort by October and point to the top row.", expect="People see that one café cannot sell ten times more than the others.",
            more=["Copilot calculates what is in the file. A typo in the file becomes a typo in the answer.", "Ask the tenant or Finance for the right value before you fix it."],
            say="Copilot's math was right. The data was wrong. Only your check caught it.", silent="Ask: which month looks strange for this café?")))
    s.append(check("c1chk2", "c1", f"You find {D.TYPO_TENANT}'s October sales at <b>{D.TYPO_WRONG:,}</b>. <b>What do you do first?</b>",
        [("Change it to 41,200 yourself", 0, "It is likely, but confirm it first. Never guess a number."),
         ("Flag it and confirm the value with Finance or the tenant", 1, "Right. Flag it, confirm it, then fix the file."),
         ("Ask Copilot to remove the row", 0, "Removing the row hides the problem and changes every total.")]))

    # ------------------------------------------------------------------ Block 2 · PowerPoint (09:50-10:30)
    s.append(story("c2story", "c2", "Block 2 · PowerPoint", "Thursday 3 December, 09:50",
        f"{D.NOURA.split(' (')[0]} presents the Q3 leasing update at 12:00. <b>Six slides, in the company template.</b> The deck is not ready.",
        "A deck <span class=\"hl\">should not take all morning.</span>", "Build a first-draft deck in the company template, then check every number.",
        n=N(do="Ask: how do your teams build a deck today?", expect="Open the company template and copy from a report or an extract.",
            silent="Say what most teams told us: they fill the template by hand every week.", time="09:50-10:30")))
    s.append(scene("c2scene", "c2", "Block 2 · the picture", "A designer who <span class=\"hl\">follows your brand book.</span>",
        "You hand over your notes and the brand book. The designer builds the slides. You check the story and the numbers.",
        "Your template. Your report. Your final check.",
        [{"ground": 268}, {"person": (80, 268), "tone": "hot", "label": "You", "anim": "nod"},
         {"move": "doc", "path": [(110, 210), (210, 180), (300, 210)], "dur": 5},
         {"laptop": (330, 250), "label": "Designer"}, {"doc": (430, 240), "tone": "ok", "label": "Brand book"},
         {"pill": "Report", "at": (150, 60), "tone": "hot", "delay": 0}, {"pill": "Template", "at": (330, 60), "tone": "hot", "delay": 1.5}],
        n=N(do="Ask: what would you give a designer so the deck looks like Qurtuba Gate?", expect="The template, the logo, the report.",
            silent="name them yourself: the template and the report.", say="Copilot in PowerPoint is the designer. The template is its brand book.")))
    s.append(term("c2term", "c2", "Block 2 · the idea", "Open the template. <span class=\"hl\">Point to the report.</span>", "A deck from a file",
        "Copilot <b>creates a deck from a Word file</b>, in your open template.",
        "Open the template…", "…then <b>create a presentation from</b> the report.", "Template first, never a blank deck.",
        n=N(do="Show the Copilot button in PowerPoint on the presenting laptop, with the template open.", more=["Name the Word file in the prompt; Copilot uses the template's layouts."],
            expect="People see their usual starting point.", silent="Ask: what usually takes longest, the layout or the content?",
            fallback="If Copilot is not in PowerPoint, use Copilot Chat: upload the report and ask for a six-slide outline.")))
    s.append(listslide("c2list", "c2", "Block 2 · refine the draft", "A first draft, <span class=\"hl\">then three passes.</span>",
        ["<b>One message</b> per slide.", "<b>Every number</b> checked against the report.", "<b>Speaker notes</b> in your own words.", "<b>Your template</b> kept on every slide."],
        "Copilot builds it. You make it right.",
        n=N(do="Walk through the passes using the Q3 report.", more=[f"Q3 occupancy in the report: {D.Q3_OCC_ALL}% overall, {D.Q3_RENEWALS} renewals, {D.Q3_NEW_TENANTS} new tenants."],
            expect="The number check is the pass people skip.", silent="Ask which pass would take them longest.")))
    s.append(player("c2pp", "c2", "d22"))
    s.append(check("c2chk", "c2", f"Copilot's slide says <b>“Occupancy 90%”</b>. The report says {D.Q3_OCC_ALL}%. <b>What do you do?</b>",
        [("Keep 90%: it is close enough", 0, "The committee will use this number. It must match."),
         (f"Change it to {D.Q3_OCC_ALL}% and check the other numbers", 1, "Right. One wrong number means you check them all."),
         ("Delete the slide", 0, "The slide is useful. Fix the number.")]))
    s.append(task("c2task", "c2", "t22", steps=["Open the company template.", "Create a deck from the Q3 report.", "One message per slide.", "Check every number."]))

    # ------------------------------------------------------------------ Block 3 · Skills and the checklist (10:40-11:20)
    s.append(story("c3story", "c3", "Block 3 · Skills", "Sunday 29 November, 08:30",
        f"Every Sunday, {D.HESSA.split(' (')[0]} writes the same hotel update by hand: <b>the occupancy table, a summary, an email.</b> It takes an hour.",
        "Same job every week. <span class=\"hl\">Describe it once.</span>", "Turn a weekly routine into a Copilot skill.",
        n=N(do="Ask: which report do you write the same way every week?", more=["Hessa works in Hotel Guest Relations. The manager reads the email on Sunday morning."],
            expect="Weekly reports, status emails, performance updates.", silent="Offer Hessa's update as the example for the room.", time="10:40-11:20")))
    s.append(scene("c3scene", "c3", "Block 3 · the picture", "The routine you write <span class=\"hl\">for a new colleague.</span>",
        "You write the steps, the rules and the output once, and attach the template. Every week, they follow it.",
        "A skill is that written routine, for Copilot.",
        [{"ground": 268}, {"person": (86, 268), "tone": "hot", "label": "You", "anim": "nod"}, {"person": (396, 268), "label": "New colleague", "anim": "bob", "delay": .4},
         {"move": "doc", "path": [(118, 214), (240, 168), (362, 214)], "dur": 5},
         {"pill": "Steps", "at": (140, 34), "tone": "hot", "delay": 0}, {"pill": "Rules", "at": (340, 34), "tone": "hot", "delay": 1.5},
         {"pill": "Output", "at": (140, 78), "tone": "hot", "delay": 3}, {"pill": "Files", "at": (340, 78), "tone": "hot", "delay": 4.5}],
        n=N(do="Ask: what would you write down for someone who takes over your weekly report?", expect="The steps, what to check, what the email looks like.",
            silent="list them yourself: steps, rules, output, files.", say="You hand it over once. Then you only check the result.")))
    s.append(term("c3term", "c3", "Block 3 · the idea", "A skill <span class=\"hl\">remembers the routine.</span>", "Copilot skill",
        "A <b>skill</b>: reusable instructions Copilot follows each time.",
        "Like the written routine…", "…you describe the job <b>once</b>, then run it every week.", "Describe it once. Check it every time.",
        n=N(do="Stress the last line: the skill saves the typing, not the checking.", more=["Source: Microsoft Support, Create and edit skills with Copilot."],
            expect="People ask whether it learns by itself. It follows what you wrote.", silent="Ask: what part of Hessa's job does a skill not replace?")))
    s.append(listslide("c3flow", "c3", "Block 3 · the flow", "Five steps, <span class=\"hl\">tested in Copilot.</span>",
        ["<b>Describe</b> the routine in chat.", "<b>Answer</b> Copilot's questions.", "<b>Save</b> the skill from the card.", "<b>Try</b> it on a sample file.", "<b>Improve</b> one instruction."],
        "Describe it once. Run it every week.",
        n=N(do="Run the flow live on the presenting laptop as you name each step.", more=["Copilot asks questions back before it builds: the column names, percent or count, how to average.",
            "The screenshots of each step are in _source/research/copilot-skills/ (trainer reference)."],
            expect="People are surprised that Copilot interviews them first.", silent="Ask: why would Copilot ask about the column names?",
            fallback="If the live run is slow, use the playback two slides on.")))
    s.append(tslide("c3where", "c3", "Block 3 · in Copilot", "Where each step <span class=\"hl\">lives.</span>", ["Step", "In Copilot"],
        [["<b>Create</b>", "Chat: “Create a skill called …”"], ["<b>Save</b>", "The card: Save skill"],
         ["<b>Run</b>", "+ → More → Chat with agents and skills"], ["<b>Auto</b>", "Plugins → Added: the switch"]],
        "Test on a sample first.",
        n=N(do="Point to each place on the presenting laptop.", more=["After saving, the card shows Edit and Try skill.", "The switch reads: Let Copilot use this skill automatically."],
            expect="The Run path is the one people forget.", silent="Ask one person to find Plugins on their own laptop.")))
    s.append(player("c3pp", "c3", "d23"))
    s.append(check("c3chk", "c3", "Hessa's skill writes the Sunday email. <b>Who checks the numbers?</b>",
        [("Nobody: the skill already checked them", 0, "A skill follows instructions. It does not take responsibility."),
         ("Hessa, before the email goes out", 1, "Right. The skill saves the typing. You still check."),
         ("The hotel manager who reads it", 0, "The reader trusts the sender. The check is Hessa's job.")]))
    s.append(rule("c3fallback", "c3", "Block 3 · the fallback", "Skills switched off? <span class=\"hl\">Build an agent.</span>",
        "Some companies turn skills off. Then paste the same instructions into a new agent in Agent Builder.",
        n=N(do="Show Agents, then New agent, on the presenting laptop.", more=["Admins can manage skill availability. Agent Builder is older and is more often switched on.", "The instructions you wrote for the skill work in the agent too."],
            expect="A few laptops may not show skills.", silent="Ask who sees Agents and Skills on their screen.",
            say="The idea is the same: describe the routine once.")))
    s.append(check("c3chk2", "c3", "Your laptop shows <b>no skills</b>, but Agents works. <b>What do you do?</b>",
        [("Skip the task", 0, "The routine still works. Use the other tool."),
         ("Paste the same instructions into a new agent", 1, "Right. Same routine, different home."),
         ("Ask IT to switch skills on now", 0, "IT cannot help in the next ten minutes. Use the fallback.")]))
    s.append(scene("c3relay", "c3", "Block 3 · across apps", "A relay race. <span class=\"hl\">Check the baton.</span>",
        "Numbers start in Excel, become a summary in Word, slides in PowerPoint and an email in Outlook. Check at every handover.",
        "One wrong number travels to every app.",
        [{"ground": 268}, {"person": (60, 268), "label": "Excel"}, {"person": (180, 268), "label": "Word"},
         {"person": (300, 268), "label": "PowerPoint"}, {"person": (420, 268), "label": "Outlook"},
         {"move": "doc", "path": [(70, 200), (180, 190), (300, 190), (410, 200)], "dur": 6},
         {"pill": "check", "at": (120, 120), "tone": "ok", "delay": 0}, {"pill": "check", "at": (240, 120), "tone": "ok", "delay": 2},
         {"pill": "check", "at": (360, 120), "tone": "ok", "delay": 4}],
        n=N(do="Ask: where would the 412,000 typo end up if nobody checked?", expect="In the summary, the deck and the email.",
            silent="answer it yourself: in every app after Excel.", say="Moving output between apps is fast. Checking at each step keeps it right.")))
    s.append(listslide("c3check", "c3", "Block 3 · the quality checklist", "Five checks <span class=\"hl\">before it goes out.</span>",
        ["<b>Facts</b> match the source.", "<b>Numbers:</b> check two or three.", "<b>Tone</b> fits the reader.", "<b>Data:</b> only what the task needs.", "<b>Owner:</b> a person decides."],
        "Copilot drafts. You check. You decide.",
        n=N(do="Read each check. Ask the room which one Hessa's skill can write into its instructions.", more=[f"{a}: {b}" for a, b in D.CHECKLIST],
            expect="The skill can show its numbers; a person still decides.", silent="Point to the cheat sheet: the full checklist is there.")))
    s.append(task("c3task", "c3", "t23", steps=["Create the skill in Copilot Chat.", "Answer its questions. Save it.", "Run it on the November file.", "Check it. Improve one instruction."]))

    # ------------------------------------------------------------------ Mini Project (kickoff 11:20-11:35, build 12:15-13:30, refine 13:40-13:55)
    s.append(story("c4story", "c4", "Mini Project", "Thursday 3 December, 11:20",
        "Your manager asks: <b>which weekly task will you do faster from next week?</b> You have the afternoon.",
        "One task. <span class=\"hl\">One checked output. One skill.</span>", "Take one Qurtuba Gate task from source pack to a checked result.",
        n=N(do="Ask three people which kind of task they would pick.", more=["Work solo or in pairs. Two or three apps, not all of them."],
            expect="Reports, replies, decks, campaigns.", silent="Offer the performance update as the default.", time="11:20-11:35")))
    s.append(tslide("c4pick", "c4", "Mini Project", "Pick <span class=\"hl\">one scenario.</span>", ["", "Scenario", "Output"],
        [["A", "Leasing meeting pack", "Deck, cover email"], ["B", "Performance update", "Summary, chart, email"],
         ["C", "Tenant or guest replies", "Summary, reply, checks"], ["D", "National Day campaign", "Brief, posts, tenant email"]],
        "Keep it bounded.",
        n=N(do="Read the four rows. Ask each table to choose before lunch.", more=[f"{a} · {b}: {c} Files: {d_}" for a, b, c, d_ in D.SCENARIOS],
            expect="B and C are the most common picks.", silent="Ask: which one is closest to your real job?")))
    s.append(listslide("c4good", "c4", "Mini Project · what good looks like", "A result your manager <span class=\"hl\">can use on Monday.</span>",
        ["<b>One output</b> and its email.", "<b>A skill</b> that repeats it.", "<b>Your checks</b>, written down.", "<b>Ready</b> after one final read."],
        "Small and checked beats big and unchecked.",
        n=N(do="Read the four points. Point to the pack: the scenario briefs and the rubric are inside.", more=["The rubric has five points, 1 to 4 each. It is for feedback, not a grade."],
            expect="People ask how big it should be. Answer: one task.", silent="Ask: what is the smallest useful version of your task?")))
    s.append(check("c4chk", "c4", "Your project sends the November numbers to the GM. <b>What is in scope?</b>",
        [("A flow that emails it automatically every month", 0, "Out of scope: no automation tools in this program."),
         ("A checked summary, the email, and a skill that repeats it", 1, "Right. Bounded, checked, reusable."),
         ("A dashboard for every month of 2026", 0, "Too big for one afternoon. Keep the task bounded.")]))
    s.append(task("c4task", "c4", "t24", steps=["Pick a scenario. Plan it.", "Build the output in two or three apps.", "Turn it into a skill.", "Run the checklist."]))
    s.append(timer_slide("c4build", "c4", "Mini Project · 12:15", "Build it. <span class=\"hl\">Check it.</span>",
        "Build your output, then the skill that repeats it. Run the five checks before you call it done.", 75,
        n=N(do="Start the timer. Walk the room: every 15 minutes, visit each table.", more=["At 12:45, ask each pair to show you one checked number.", "At 13:15, ask who has saved a skill."],
            expect="Most pairs finish the output first and the skill last.", silent="Ask a quiet pair which scenario they chose and what is stuck.",
            fallback="Anyone without skills builds the routine in Agent Builder.", time="12:15-13:30")))
    s.append(timer_slide("c4refine", "c4", "Mini Project · 13:40", "Swap, test, <span class=\"hl\">improve.</span>",
        "Swap with the next pair. Run their skill on their file. Give one check they missed. Then fix yours.", 15,
        n=N(do="Start the timer. Pairs swap laptops with their neighbors.", expect="Each pair finds at least one missing check.",
            silent="Ask a pair what their neighbor's skill got wrong.", fallback="If a skill does not run on another laptop, the pair reads its instructions aloud instead.", time="13:40-13:55")))

    # ------------------------------------------------------------------ Demonstrations (13:55-14:20)
    s.append(rule("c5rule", "c5", "Demonstrations", "Five demos. <span class=\"hl\">Five minutes each.</span>",
        "The need, the method, the output and its value. Volunteers first; then we fill the missing scenarios.",
        n=N(do="Ask for volunteers. Then pick people so all four scenarios are shown.", more=["Keep each demo to five minutes: three to show, two for feedback."],
            expect="Two or three volunteers; pick the rest.", silent="Pick a pair you saw finish a skill.", time="13:55-14:20")))
    s.append(listslide("c5fb", "c5", "Demonstrations · feedback", "Five points. <span class=\"hl\">One to four each.</span>",
        ["<b>Relevance</b> to the work task.", "<b>Prompt clarity</b>, reusable.", "<b>Accuracy</b> of every number.", "<b>Quality</b> of the output.", "<b>Responsible</b> data handling."],
        "Feedback, not a grade.",
        n=N(do="Give one strength and one improvement per demo, using these five points.", more=[f"{a}: {b}" for a, b in D.RUBRIC],
            expect="Accuracy and handling are where most feedback lands.", silent="Ask the room to score one point together.")))
    s.append(timer_slide("c5go", "c5", "Demonstrations · 13:55", "Show the need, <span class=\"hl\">then the result.</span>",
        "Start with the business need. Show the output, one checked number and the skill.", 25,
        n=N(do="Run the timer for the whole demo round. Thank each presenter by name.", expect="Five demos that cover A, B, C and D.",
            silent="Show your own model output for the missing scenario.", fallback="If time runs short, take three demos and name the missing scenarios.")))

    # ------------------------------------------------------------------ Next step, post-MAP and survey (14:20-15:00)
    s.append(listslide("c6next", "c6", "Your next step", "One routine. <span class=\"hl\">Next week.</span>",
        ["<b>Name</b> one weekly routine.", "<b>Its goal</b> and <b>its source</b>.", "<b>Its check</b> before it goes out.", "<b>Make it a skill</b> on Sunday."],
        "Small, safe, checked.",
        n=N(do="Ask everyone to write the four lines on the take-home guide.", expect="Weekly reports and replies lead.",
            silent="Share your own next step first.", time="14:20-14:35")))
    s.append(timer_slide("c6write", "c6", "Your next step · 14:25", "Write it down. <span class=\"hl\">Share one.</span>",
        "Write your routine, its goal, its source and its check. Then two people read theirs aloud.", 5,
        n=N(do="Start the timer. After it ends, ask two people to share.", expect="Short, real routines from different departments.",
            silent="Ask the person nearest you to share theirs.")))
    s.append(check("c6chk", "c6", "Copilot drafted a letter to a tenant. <b>Who is accountable for what is sent?</b>",
        [("Copilot", 0, "Copilot drafts. It is not accountable."),
         ("You, the person who reviews and sends it", 1, "Right. Copilot drafts. You check. You decide."),
         ("The IT department", 0, "IT runs the tool. You own what you send.")]))
    s.append(wrap("w2", "c6", "Copilot drafts. <span class=\"hl\">You decide.</span>",
        [(1, "You built", "A deck, a skill, a Mini Project."), (2, "You found", "A café blamed for a festival."), (3, "The habit", "Draft, check, decide.")],
        "Next week: one routine, made a skill.",
        n=N(more=["Point to the take-home guide, the cheat sheet and the safe-use card on the website."], say="Thank you for two strong days.")))
    s.append(mapslide("c6map", "c6", "after"))
    return s
