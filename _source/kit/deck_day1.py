# -*- coding: utf-8 -*-
"""Day 1 of Microsoft Copilot for Beginners (CODED × Mabanee): Clearer communication and everyday analysis.
One helper call is one slide. Notes are N(...) parts and never repeat the slide text."""
import base64, os
from deck import *
import content as C
import content_demos as CD
from content_demos import DEMOS
import data as D

_KIT = os.path.dirname(os.path.abspath(__file__))
def _ms_img():
    with open(os.path.join(_KIT, "ms-prompt-elements.png"), "rb") as f:
        return base64.b64encode(f.read()).decode()

MS_HTML = ('<figure class="mb-ms"><img src="data:image/png;base64,{b}" alt="Microsoft diagram: the four elements of a prompt, Goal, Context, Source and Expectations">'
           '<figcaption>Source: Microsoft Support, “Write a great prompt in Microsoft 365 Copilot”</figcaption></figure>')
FOUR_HTML = ('<div class="mb-four"><span class="g">Draft a notice for all mall tenants about the B2 car park closure</span> '
             '<span class="c">so store managers can plan staff parking for three nights.</span> '
             '<span class="x">Keep it calm, under 150 words, with the dates first.</span> '
             '<span class="s">Use the facilities notes in qurtuba-parking-works-notes.docx.</span></div>'
             '<div class="mb-tags"><span class="g">Goal</span><span class="c">Context</span><span class="x">Expectations</span><span class="s">Source</span></div>')


def day1():
    # ------------------------------------------------------------------ opener (after the pre-MAP)
    opener = [
        story("o1story", "open", "Opener · the parking notice", "Wednesday, 09:20",
              "Yousef types one short line into Copilot: <b>“Write a notice about the parking works.”</b>",
              "One line. <span class=\"hl\">What comes back?</span>", "See what one instruction changes.",
              n=N(do="Read the story aloud. Ask: what would you type?", more=["Facilities closes level B2 of the car park for three nights. The notice must go to every tenant today."],
                  expect="Short answers like “write a parking notice”.", silent="say what most people type: one short line, like Yousef.")),
        showcase("ws", "open", CD.SHOWCASE,
                 n=N(do="Press → for each step.",
                     more=["First the weak prompt and its result. Read the red flags aloud.", "Then the four elements, one per press: Goal, Context, Source, Expectations. Ask what each one adds.",
                           "Then the strong result. Point at the dates, the level and the valet.", "Optional: run both prompts live in Copilot Chat (prompt sheet, Demo 1.0)."],
                     silent="ask before the strong prompt: would you send the weak notice to 180 stores?",
                     say="Same tool, same notes. The only thing that changed is what we asked for.", time="10 min")),
    ]
    s = opening(1, opener=opener)

    # ------------------------------------------------------------------ Block 1 · How Copilot works and what it can see (09:30-10:15)
    s.append(story("b1story", "b1", "Block 1 · How Copilot works", "Wednesday, 08:40",
        "Fahad asks a public chatbot for the mall's <b>Ramadan opening hours.</b> It answers in one second.",
        "Polite, fast <span class=\"hl\">and wrong.</span>", "See why AI can sound sure and be wrong.",
        n=N(do="Ask: has an AI tool ever given you a wrong date, name or number?", more=["The chatbot gave 10:00 AM to midnight. The real hours were never published online."],
            expect="Two or three short stories from the room.", silent="share one of your own: a wrong date in an AI draft.", time="09:30-10:15")))
    s.append(scene("b1scene", "b1", "Block 1 · the picture", "Your phone guesses <span class=\"hl\">your next word.</span>",
        "Type “I will be there in” and the keyboard offers a few likely words.",
        "Copilot does the same, at a huge scale.",
        [{"ground": 268}, {"person": (110, 268), "tone": "hot", "label": "You", "anim": "nod"}, {"phone": (250, 236), "anim": "glow"},
         {"pill": "5 minutes", "at": (380, 120), "tone": "hot", "delay": 0}, {"pill": "a bit", "at": (380, 170), "delay": 1.5}, {"pill": "10", "at": (380, 220), "delay": 3}],
        n=N(do="Ask two people to type the phrase on their phone and read the suggestions.", expect="“5 minutes”, “a bit”, “10”.",
            more=["If nobody tries, do it on your own phone under the camera."], say="Your keyboard learned from what you type. Copilot learned from a huge amount of text.")))
    s.append(term("b1t1", "b1", "Block 1 · the idea", "What Copilot <span class=\"hl\">really does.</span>", "Prediction",
        "A large language model writes by <b>predicting the next word</b>.",
        "Like your keyboard…", "…it picks a <b>likely</b> word. Times and dates are words too.", "It predicts. It does not check.",
        n=N(do="Link back to the phone keyboard: same idea, a much bigger memory.", more=["Microsoft 365 Copilot runs on large language models like this."],
            expect="People connect “likely” with “not checked”.", silent="ask: is a likely opening hour always the true one?")))
    s.append(llmslide("b1llm", "b1", "Demo 1.1 · live widget", "It writes by guessing <span class=\"hl\">the next word.</span>",
        "Every possible next word gets a score. The model picks one, then repeats.", "Likely is not the same as <b>true</b>.",
        n=N(do="Read the start of the sentence aloud. Ask the room which word comes next, and click their choice.",
            more=["Click Pick the top word: the most likely path.", "Start again and pick an unlikely word. The sentence still sounds sure of itself.", "The percentages are illustrative."],
            say="It is not looking up the answer. It predicts the next word, again and again.", silent="ask one person to choose for the room.", time="5 min")))
    s.append(term("b1t2", "b1", "Block 1 · the risk", "Fluent <span class=\"hl\">and wrong.</span>", "Hallucination",
        "An answer that <b>sounds right but is not true</b>.",
        "A likely next word…", "…is not always a <b>true</b> one.", "Check every name, date and number.",
        n=N(do="Go back to Fahad's story: the hours were likely, not true.", more=["A confident new hire can also be wrong on day one. You still check their work."],
            expect="Hallucination means confident and wrong.", silent="ask: what would have caught Fahad's mistake?")))
    s.append(check("b1chk", "b1", "The chatbot gave Fahad the wrong opening hours. <b>Why?</b>",
        [("It is broken and needs an update", 0, "It worked as designed. It predicted likely words."),
         ("It predicted likely words, and nothing checked them", 1, "Right. Prediction is not checking. You check."),
         ("The mall's website must be wrong", 0, "The hours were never online. It filled the gap with a guess.")]))
    s.append(scene("b1scene2", "b1", "Block 1 · the picture", "An intern with <span class=\"hl\">your badge.</span>",
        "Copilot at work opens only the rooms your own badge opens.",
        "Your permissions are its permissions.",
        [{"ground": 268}, {"building": (300, 268)}, {"person": (120, 268), "tone": "hot", "label": "Copilot", "anim": "bob"},
         {"lock": (380, 200), "tone": "bad", "label": "Not yours"}, {"doc": (230, 210), "tone": "ok", "label": "Your files"}, {"pill": "Badge", "at": (120, 160), "tone": "hot", "delay": 0}],
        n=N(do="Ask: which rooms in the building can your access card open?", expect="Our floor, the shared areas, not finance or HR.",
            say="Copilot at work is the same. It sees the files, emails and chats you can already open. Nothing more.",
            silent="give your own example: you cannot open the payroll folder, so Copilot cannot either.")))
    s.append(term("b1t3", "b1", "Block 1 · the idea", "Grounded in <span class=\"hl\">your work.</span>", "Grounding",
        "Copilot answers from <b>your files, emails and chats</b>, inside your permissions.",
        "A public chatbot…", "…sees only the web. Copilot also sees <b>your work</b>.", "Same kind of engine. Different walls.",
        n=N(do="Contrast the two: the public chatbot never saw the mall's hours; Copilot at work could find an internal memo you can open.",
            more=["Microsoft calls the link to your work content Microsoft Graph."], expect="Grounding means it can use your real files.", silent="ask: what could Copilot find for Fahad that the chatbot could not?")))
    s.append(cards3("b1edp", "b1", "Block 1 · the boundary", "Why a company <span class=\"hl\">can use it.</span>",
        [("Graph", "Your work", "What you can open.", ""),
         ("Permissions", "Your access", "Nothing more.", ""),
         ("Data protection", "Your tenant", "Stays inside. No training.", "")],
        "It protects data. It does not check facts.",
        n=N(do="Walk through the three cards left to right.", more=["Microsoft calls the third one Enterprise Data Protection.",
            "Expect a push-back later: if it is protected, why any rules at all? We answer it in Block 2."],
            expect="People relax about data, and still remember to check facts.", silent="ask: which card worries you least, and why?")))
    s.append(check("b1chk2", "b1", "Noura cannot open the finance folder. <b>Can her Copilot read it?</b>",
        [("Yes, Copilot sees the whole company", 0, "No. It uses her permissions only."),
         ("No, Copilot only opens what Noura can open", 1, "Right. Her badge is its badge."),
         ("Yes, if she asks politely", 0, "Wording does not change permissions.")]))
    s.append(tslide("b1apps", "b1", "Block 1 · where it lives", "One Copilot. <span class=\"hl\">Five places.</span>", ["App", "Its move"],
        [["<b>Word</b>", "Drafts and rewrites"], ["<b>Outlook</b>", "Summarizes threads, drafts replies"], ["<b>Excel</b>", "Answers questions about data"],
         ["<b>PowerPoint</b>", "Builds a first deck"], ["<b>Teams</b>", "Recaps meetings and chats"]],
        "Today: Word, Outlook, Excel.",
        n=N(do="Show the Copilot button in each app on the presenting laptop, quickly.", more=["We use Teams only for this tour. PowerPoint is tomorrow."],
            expect="Most people have seen the button but never clicked it.", silent="ask: which app do you open first every morning?")))
    s.append(task("b1task", "b1", "t11", steps=["Sign in and open Copilot Chat.", "Ask two general work questions.", "Ask for Qurtuba Gate's parking fee.", "Can you trust each answer?"]))

    # ------------------------------------------------------------------ Block 2 · The four elements and the data rules (10:25-11:15)
    s.append(story("b2story", "b2", "Block 2 · The four elements", "Wednesday, 10:30",
        "Yousef's notice comes back with <b>the wrong mall, no dates</b> and a cheerful tone.",
        "Short prompt, <span class=\"hl\">generic answer.</span>", "Write a prompt with four elements.",
        n=N(do="Ask: what was missing from Yousef's request?", expect="Which mall, which level, which dates, who reads it.",
            silent="point back to the weak notice from the opener.", time="10:25-11:15")))
    s.append(scene("b2scene", "b2", "Block 2 · the picture", "Brief it like <span class=\"hl\">a new colleague.</span>",
        "On day one, a new colleague needs a clear brief, not one line.",
        "A prompt is that brief, written down.",
        [{"ground": 268}, {"person": (90, 268), "tone": "hot", "label": "You", "anim": "nod"}, {"person": (390, 268), "label": "New colleague", "anim": "bob", "delay": .4},
         {"move": "doc", "path": [(122, 214), (240, 168), (358, 214)], "dur": 5},
         {"pill": "Goal", "at": (150, 40), "tone": "hot", "delay": 0}, {"pill": "Context", "at": (330, 40), "tone": "hot", "delay": 1.5},
         {"pill": "Source", "at": (150, 84), "tone": "hot", "delay": 3}, {"pill": "Expectations", "at": (330, 84), "tone": "hot", "delay": 4.5}],
        n=N(do="Point to each pill as it appears. Ask what a new colleague would ask if one were missing.", expect="What is it for? Which file? How long?",
            say="You would never tell a new colleague only “write a notice”. You would brief them.", silent="name one missing element yourself, then ask the room for the next.")))
    s.append(widget("b2ms", "b2", "d12", "Block 2 · Microsoft's own guide", "Four elements <span class=\"hl\">of a good prompt.</span>",
        MS_HTML.format(b=_ms_img()), "Goal · Context · Source · Expectations.",
        n=N(do="Read the four questions on the picture: what, why, which sources, how.",
            more=["This picture is from Microsoft's own Copilot help page, so it matches the product they use at work.",
                  "Mabanee's outline calls this Context, Task, Format and Tone. It is the same idea: Goal is the task, and Expectations covers format and tone."],
            expect="People notice that Source is the new part.", silent="ask: which of the four do you usually leave out?", time="3 min")))
    s.append(widget("b2four", "b2", "d12", "Block 2 · the same colors, our notice", "Four colors. <span class=\"hl\">One clear request.</span>",
        FOUR_HTML, "Put the source last.",
        n=N(do="Read the prompt aloud, one color at a time.", more=["Microsoft's tip: put the file or email at the end, because later parts get more weight."],
            expect="People can name each color.", silent="cover the orange part and ask: does Copilot still know the tone?")))
    s.append(term("b2t1", "b2", "Block 2 · the idea", "Expectations: <span class=\"hl\">only when it misses.</span>", "Expectations",
        "How Copilot should respond: <b>length, tone, layout</b>.",
        "Copilot often guesses the tone…", "…from your <b>goal and context</b>.", "Add Expectations when the first answer misses.",
        n=N(do="Explain: modern Copilot reads tone from the situation. A tenant notice comes back formal without being told.",
            more=["Goal, Context and Source do most of the work. Expectations is your steering wheel."], expect="People stop writing long tone instructions.",
            silent="ask: when would you still say the length? (A word limit for a letter or a slide.)")))
    s.append(player("b2pp", "b2", "d12"))
    s.append(check("b2chk", "b2", "Copilot summarized <b>the wrong document</b>. Which element was missing?",
        [("Goal", 0, "The goal was clear: a summary. It used the wrong file."),
         ("Source", 1, "Right. Name the file, email or folder Copilot should use."),
         ("Expectations", 0, "Expectations shape the answer. They do not pick the file.")]))
    s.append(scene("b2iter", "b2", "Block 2 · the picture", "A tailor's <span class=\"hl\">first fitting.</span>",
        "The first suit has pins in it. You say what to change.",
        "The first answer is a first draft.",
        [{"ground": 268}, {"person": (150, 268), "tone": "hot", "label": "You"}, {"person": (330, 268), "label": "Tailor", "anim": "nod"},
         {"pill": "Shorter", "at": (240, 70), "tone": "hot", "delay": 0}, {"pill": "Warmer", "at": (240, 115), "delay": 1.5}, {"pill": "As a table", "at": (240, 160), "delay": 3}],
        n=N(do="Ask: who has had clothes altered? Nobody expects the first fitting to be perfect.",
            say="Talk back to the draft: shorter, warmer, as a table. That is the method, not a failure.",
            expect="People accept that one prompt is rarely enough.", silent="say one follow-up you use often.")))
    s.append(task("b2task", "b2", "t12", steps=["Add the four elements.", "Run one, compare."]))
    s.append(rule("b2rule", "b2", "Block 2 · before any file", "Business numbers: yes. <span class=\"hl\">Personal details: only what the task needs.</span>",
        "The data stays protected. The rule keeps it where it belongs.",
        n=N(do="Answer the two push-backs before anyone asks.",
            more=["“Why not civil IDs, if we have an enterprise account?” The account protects it, but chats are saved and drafts get forwarded, so the number ends up in new places. Only use it when the task needs it.",
                  "“Then how do I crunch numbers?” Sales, footfall, occupancy and rents are business data. That is what Copilot at work is for."],
            expect="Relief: they can use their numbers.", silent="ask: which data in your job would you hesitate to paste?")))
    s.append(cards3("b2cards", "b2", "Block 2 · the safe-use card", "Green, amber, red: <span class=\"hl\">sort before you paste.</span>",
        [("green", "Green", "Go ahead", "Business data for the task. Fictional files.", ""),
         ("amber", "Amber", "Only if needed", "Civil IDs and personal details.", ""),
         ("red", "Red", "Never", "Card numbers and passwords.", "")],
        "Mabanee's policy comes first.",
        n=N(do="Give one example per card from the mall, the hotel and leasing.",
            more=["Green: November footfall, a lease renewal rent. Amber: a guest's passport number for a booking issue. Red: a guest's card number, any password.",
                  "Card numbers have strict payment-security rules and stay in the payment system."],
            expect="Questions about guests' personal details: amber, only if the task needs them.", silent="ask: is the footfall file green or red?")))
    s.append(sortslide("b2sort", "b2", "Demo 1.3 · the safe-use card", 'Green, amber or red? <span class="hl">Tap a card.</span>', C.SORT, C.SORT_LABELS, did="d13",
        n=N(say="Call it out first: green, amber or red? Then tap the card.", more=["Amber always means: only when the task needs it, and only if Mabanee's policy allows it."])))
    s.append(check("b2chk2", "b2", "Hessa wants Copilot to summarize <b>November hotel occupancy</b>. Which color?",
        [("Green: business numbers for the task", 1, "Right. Occupancy is business data. Go ahead."),
         ("Amber: it is internal", 0, "Internal business numbers are green in the approved Copilot."),
         ("Red: never use hotel data", 0, "Hotel numbers are what Copilot at work is for.")]))
    s.append(task("b2task2", "b2", "t13", steps=["Pick a real task from your job.", "Write one four-element prompt.", "Remove any personal data."]))

    # ------------------------------------------------------------------ Block 3 · Word (11:15-11:45)
    s.append(story("b3story", "b3", "Block 3 · Word", "Wednesday, 11:15",
        "Facilities closes car park level <b>B2 for three nights.</b> The tenant notice must go out by noon.",
        "Rough notes. <span class=\"hl\">Forty-five minutes.</span>", "Draft and rewrite in Word.",
        n=N(do="Ask: who writes notices like this in your team, and how long does it take?", more=[f"Dalal in Facilities sent bullet points: the dates, the hours, the valet and a shuttle."],
            expect="Thirty minutes to an hour, with a manager's check.", silent="say how long your last notice took.", time="11:15-11:45")))
    s.append(scene("b3scene", "b3", "Block 3 · the picture", "A sous-chef <span class=\"hl\">does the chopping.</span>",
        "The sous-chef prepares everything. The chef tastes it and plates it.",
        "Copilot drafts. You plate it.",
        [{"ground": 268}, {"person": (130, 268), "label": "Copilot", "anim": "bob"}, {"person": (350, 268), "tone": "hot", "label": "You", "anim": "nod"},
         {"move": "doc", "path": [(160, 210), (240, 180), (320, 210)], "dur": 4}, {"pill": "Draft", "at": (130, 150), "delay": 0}, {"pill": "Check and send", "at": (350, 150), "tone": "hot", "delay": 2}],
        n=N(do="Ask: in a restaurant, who is responsible for the plate that goes out?", expect="The chef.",
            say="Copilot saves the chopping time. The plate that goes to the tenants is still yours.", silent="answer it yourself: the chef, always.")))
    s.append(term("b3t1", "b3", "Block 3 · the idea", "Draft from <span class=\"hl\">your real notes.</span>", "Draft with Copilot",
        "In Word, Copilot <b>drafts from a file you name</b>.",
        "Point it at the facilities notes…", "…and the draft uses <b>your dates</b>, not guesses.", "Name the file in the prompt.",
        n=N(do="Show Draft with Copilot in a blank Word document on the presenting laptop.", more=["Type / to pick a file from OneDrive, or name it in the prompt."],
            expect="People see the file picker for the first time.", silent="ask: what happens to the dates if you do not name the file?")))
    s.append(term("b3t2", "b3", "Block 3 · rewrite", "Same facts. <span class=\"hl\">New reader.</span>", "Rewrite",
        "Ask Copilot to rewrite for <b>a different reader</b>.",
        "A notice for store managers…", "…becomes a short letter for <b>hotel guests</b>.", "Name the facts that must not change.",
        n=N(do="Ask: what does a hotel guest care about that a store manager does not?", expect="Where to park tonight, the valet, how long it lasts.",
            more=["Add one line to the rewrite request: keep every date, level and hour."], silent="give the answer: the valet and the shuttle.")))
    s.append(player("b3pp", "b3", "d14"))
    s.append(check("b3chk", "b3", "The guest letter says <b>B3 is closed</b>. The notes say B2. What now?",
        [("Send it: guests will not notice", 0, "One wrong level sends guests to a closed floor."),
         ("Fix it, then check the other facts", 1, "Right. One wrong fact means you check them all."),
         ("Ask Copilot if it is sure", 0, "It may say yes again. The notes decide.")]))
    s.append(task("b3task", "b3", "t14", steps=["Draft the tenant notice from the notes.", "Rewrite it as a guest letter.", "Check dates, levels and the shuttle."]))

    # ------------------------------------------------------------------ Block 4 · Outlook (12:30-13:15)
    s.append(story("b4story", "b4", "Block 4 · Outlook", "Wednesday, 12:30",
        f"Maryam is back from two days at another site. <b>{D.AC_EMAILS} emails</b> from an unhappy tenant about a broken air conditioner.",
        "Eleven emails. <span class=\"hl\">One reply.</span>", "Summarize a thread and draft the reply.",
        n=N(do="Ask: how long does it take you to catch up on a long thread after two days away?", more=[f"The tenant is {D.TENANT}, unit {D.TENANT_UNIT}. Several people promised several things."],
            expect="Twenty minutes or more, and something gets missed.", silent="say how many unread emails you had after your last leave.", time="12:30-13:15")))
    s.append(scene("b4scene", "b4", "Block 4 · the picture", "The colleague who <span class=\"hl\">takes perfect minutes.</span>",
        "After a long meeting, one colleague can tell you exactly what was agreed.",
        "Copilot can be that colleague for a thread.",
        [{"ground": 268}, {"mail": (110, 150), "delay": 0}, {"mail": (150, 190), "delay": .5}, {"mail": (110, 230), "delay": 1},
         {"line": [(170, 190), (270, 190)], "dash": True}, {"doc": (330, 220), "tone": "hot", "label": "Minutes", "anim": "glow"},
         {"pill": "Promised", "at": (330, 70), "tone": "ok", "delay": 1}, {"pill": "Still open", "at": (330, 115), "tone": "hot", "delay": 2.5}],
        n=N(do="Ask: what makes good minutes useful?", expect="Who promised what, and what is still open.",
            say="A summary you can act on separates what was promised from what is still open.", silent="say it yourself: decisions, owners, open points.")))
    s.append(term("b4t1", "b4", "Block 4 · the idea", "Promised or <span class=\"hl\">still open?</span>", "Thread summary",
        "Ask Copilot for <b>two lists</b> from a thread or an email.",
        "Eleven emails…", "…become two lists: <b>promised</b> and <b>still open</b>.", "Then check the latest email yourself.",
        n=N(do="Show both places: Copilot Chat with the file uploaded, and Copilot in Outlook for a thread in your mailbox.", more=["Promises change during a thread. The newest email wins.", "The Summarize button in Outlook gives a quick summary; for the two lists, type the prompt in the Copilot pane or in Copilot Chat."],
            expect="People ask how far back it reads: the whole thread.", silent="ask: which email should decide a date, the first or the last?")))
    s.append(term("b4t2", "b4", "Block 4 · the reply", "Draft the reply. <span class=\"hl\">Then read it.</span>", "Draft with Copilot",
        "Copilot <b>drafts the reply</b> from the thread.",
        "“Warm, under 150 words…”", "…and <b>no compensation promised</b>.", "Check every date and promise.",
        n=N(do="Show the reply prompt in Copilot Chat. In Outlook, the same prompt works in the Copilot pane or with Draft with Copilot.", more=["The tenant asked for a rent reduction. Nobody agreed it, so the reply must not promise it."],
            expect="People see why a reply can promise too much.", silent="ask: what is the most expensive word in a tenant reply?")))
    s.append(player("b4pp", "b4", "d15", n=N(more=["This demo uses the hotel booking email. The task uses the tenant thread, so the room finds the date change on their own."])))
    s.append(task("b4task", "b4", "t15", steps=["Upload the thread to Copilot Chat.", "Ask: promised and still open.", "Draft the reply.", "Check every date and promise."]))
    s.append(check("b4chk", "b4", "Debrief: email 4 says Thursday. Email 9 says Saturday. <b>Which date goes in the reply?</b>",
        [("Thursday: it was promised first", 0, "Promises change. The newest email wins."),
         ("Saturday: the latest email changed it", 1, "Right. Always check the last word in the thread."),
         ("Leave the date out to be safe", 0, "The tenant needs the date. Give the right one.")]))

    # ------------------------------------------------------------------ Block 5 · From a long document to a checked brief (13:15-13:45)
    s.append(story("b5story", "b5", "Block 5 · Long documents", "Wednesday, 13:15",
        f"Noura has <b>ten minutes</b> to brief the leasing committee on {D.LEASE_TENANT}'s renewal.",
        "Four pages. <span class=\"hl\">Ten minutes.</span>", "Turn a long document into a checked brief.",
        n=N(do="Ask: how do you prepare when you have ten minutes and a long document?", more=[f"The café is in unit {D.LEASE_UNIT}. The excerpt is four pages of clauses."],
            expect="Skim, or trust someone else's summary.", silent="ask who has signed something without reading all of it.", time="13:15-13:45")))
    s.append(scene("b5scene", "b5", "Block 5 · the picture", "Maker and <span class=\"hl\">checker.</span>",
        "One person makes the entry. A second person checks it before it counts.",
        "Copilot makes. You check.",
        [{"ground": 268}, {"person": (120, 268), "label": "Maker", "anim": "bob"}, {"doc": (240, 220)}, {"person": (360, 268), "tone": "hot", "label": "Checker", "anim": "nod"},
         {"magnifier": (300, 160), "tone": "hot"}, {"stamp": "CHECKED", "at": (240, 90), "delay": 2}],
        n=N(do="Ask: where do you use maker-checker today?", expect="Payments, contracts, price changes.",
            say="Nothing goes to the committee unchecked, even when a machine made it.", silent="give one example from finance: two signatures on a payment.")))
    s.append(term("b5t1", "b5", "Block 5 · the idea", "Ask for <span class=\"hl\">the exact clause.</span>", "Verify",
        "Ask Copilot to <b>quote the clause</b> behind a figure.",
        "“The new rent is…”", "…“quote the clause”, then <b>read it yourself</b>.", "No clause, no trust.",
        n=N(do="Show the follow-up prompt: quote the clause for the renewal rent.", more=["Copilot can point to the clause. You still open the lease and read it."],
            expect="People see how to check fast.", silent="ask: why read the clause if Copilot quoted it?")))
    s.append(player("b5pp", "b5", "d16"))
    s.append(listslide("b5list", "b5", "Block 5 · what to check", "Four figures. <span class=\"hl\">Four checks.</span>",
        ["The <b>renewal rent</b>", "The <b>rent increase</b>", "The <b>service charge</b>", "The <b>fit-out period</b>"],
        "Read the whole clause, every time.",
        n=N(do="Point to the last line. Do not name the trap yet: let pairs find it in Task 1.6, then debrief.", more=["The committee decides on the new rent. A brief with the old rent is a costly mistake."],
            expect="People slow down on the rent.", silent="ask: what happens if the committee approves the wrong rent?")))
    s.append(check("b5chk", "b5", "The brief gives a rent figure with <b>no clause number</b>. What do you do?",
        [("Trust it: Copilot read the lease", 0, "Reading is not checking. Find the clause."),
         ("Find the clause and compare", 1, "Right. Open the page and read the figure."),
         ("Round it to the nearest hundred", 0, "Rounding hides an error. Check it.")]))
    s.append(task("b5task", "b5", "t16", steps=["Ask for a five-line brief.", "Check the four figures in the lease.", "Fix anything that does not match."]))

    # ------------------------------------------------------------------ Block 6 · Excel (13:55-14:45)
    s.append(story("b6story", "b6", "Block 6 · Excel", "Wednesday, 13:55",
        "The general manager asks Fahad: <b>which zone grew most in November?</b> Are visitors spending more?",
        "Two questions. <span class=\"hl\">One spreadsheet.</span>", "Ask, calculate, chart, then verify.",
        n=N(do="Ask: how would you answer this today, without Copilot?", more=["The file has monthly visitors and sales by zone, January to November."],
            expect="Filters, a PivotTable, and half an hour.", silent="say how long it would take you.", time="13:55-14:45")))
    s.append(scene("b6scene", "b6", "Block 6 · the picture", "Labeled shelves <span class=\"hl\">in a store room.</span>",
        "A new worker finds anything fast when every shelf has a label.",
        "A table is labeled shelves for Copilot.",
        [{"ground": 268}, {"chart": (150, 230), "tone": "hot"}, {"pill": "Month", "at": (330, 70), "tone": "hot", "delay": 0},
         {"pill": "Zone", "at": (330, 115), "tone": "hot", "delay": 1.2}, {"pill": "Visitors", "at": (330, 160), "tone": "hot", "delay": 2.4},
         {"person": (420, 268), "label": "Copilot", "anim": "bob"}],
        n=N(do="Ask: what happens in a store room with no labels?", expect="Things get lost or picked wrong.",
            say="Copilot works best with clear column names in a real table. Then it finds the right numbers.", silent="say it yourself: everything takes longer and goes wrong.")))
    s.append(listslide("b6list", "b6", "Block 6 · before you ask", "Two steps <span class=\"hl\">before Copilot.</span>",
        ["<b>Format as a table:</b> Home, Format as Table.", "<b>Save it</b> in OneDrive or SharePoint.", "<b>Then</b> open Copilot in Excel."],
        "A table works best.",
        n=N(do="Do both steps live on the presenting laptop.", more=["Copilot in Excel works on files saved in OneDrive or SharePoint. It can read table-like ranges, but works best on data formatted as a table."],
            expect="Some people have never used Format as Table.", silent="ask: whose file is saved on the desktop?", fallback="if Copilot in Excel is not available, upload the file to Copilot Chat instead.")))
    s.append(term("b6t1", "b6", "Block 6 · the idea", "A column <span class=\"hl\">from one sentence.</span>", "Formula column",
        "Describe a calculation. Copilot <b>writes the formula</b> for a new column.",
        "“Sales divided by visitors…”", "…becomes a <b>Sales per visitor</b> column.", "Read the formula before you insert it.",
        n=N(do="Show where Copilot shows the formula before it inserts the column.", more=["Copilot can also make a chart or a PivotTable from a sentence."],
            expect="People like seeing the formula first.", silent="ask: why read the formula before you keep it?")))
    s.append(player("b6pp", "b6", "d17"))
    s.append(check("b6chk", "b6", "Copilot gives the November growth by zone. <b>What before you tell the GM?</b>",
        [("Nothing: Copilot calculated it", 0, "Calculated from what? Check two cells."),
         ("Check two numbers against the sheet", 1, "Right. Two cells, one minute."),
         ("Ask for the same answer again", 0, "The same question can give the same mistake.")]))
    s.append(term("b6t2", "b6", "Block 6 · verify", "One sentence <span class=\"hl\">you checked.</span>", "Checked observation",
        "A finding you <b>confirmed in the data</b> yourself.",
        "“Zone C grew most…”", "…<b>and you found the two cells</b> that prove it.", "Say only what you checked.",
        n=N(do="Show how to find October and November for one zone and compare them by hand.", more=["One checked sentence beats a page of unchecked insight."],
            expect="People write shorter, safer sentences.", silent="ask: which two cells prove the growth?")))
    s.append(check("b6chk2", "b6", "More visitors came to a zone. <b>Does that mean they spent more?</b>",
        [("Yes, more visitors means more spending", 0, "Not always. Check sales per visitor."),
         ("Not always: check sales per visitor", 1, "Right. The new column answers it."),
         ("No, more visitors always spend less", 0, "There is no rule. The data decides.")]))
    s.append(task("b6task", "b6", "t17", steps=["Make tables, save to OneDrive.", "Ask your two questions.", "Add three Sales per visitor columns and a chart.", "Write one checked sentence."]))

    # ------------------------------------------------------------------ wrap (14:45-15:00)
    s.append(wrap("w1", "close", "Ask well, draft, <span class=\"hl\">check.</span>",
        [("You built", "Five outputs", "Notice, reply, brief, chart, prompt."), ("You checked", "Every source", "Dates, rents, cells."),
         ("The habit", "Every time", "Draft, check, decide.")],
        "Tomorrow, one number in this file will not add up.",
        n=N(more=["Ask: which of today's five outputs will you use at work this week?", "Remind them: same laptop tomorrow, 9:00, signed in."], time="14:45-15:00")))
    return s
