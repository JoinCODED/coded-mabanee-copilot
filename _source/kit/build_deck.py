# -*- coding: utf-8 -*-
"""The slides of Microsoft Copilot for Beginners (CODED × Mabanee): the shared deck settings.
The day functions live in deck_day1.py and deck_day2.py; the engine's deck.py renders every call.
One helper call is one slide. Every note is written as N(...) parts and never repeats the slide text.
The engine adds the close slide of each day from CLOSE."""
from deck import *
import content as C
import data as D
from deck_day1 import day1
from deck_day2 import day2

# sections of the progress bar, and the 'where we are' strip on every task slide
SECTIONS = {
 1: [("Opening", "g-mark", ["open"]), ("Blocks 1-2", "g-code", ["b1", "b2"]), ("Blocks 3-4", "g-frame", ["b3", "b4"]),
     ("Blocks 5-6", "g-impact", ["b5", "b6"]), ("Close", "g-progress", ["close"])],
 2: [("Opening", "g-mark", ["open", "c0"]), ("Blocks 1-2", "g-code", ["c1", "c2"]), ("Block 3", "g-frame", ["c3"]),
     ("Mini Project", "g-impact", ["c4", "c5"]), ("Close", "g-progress", ["c6", "close"])],
}
FLOW = {
 1: (["B1", "B2", "B3", "B4", "B5", "B6"], {"b1": 0, "b2": 1, "b3": 2, "b4": 3, "b5": 4, "b6": 5}),
 2: (["B1", "B2", "B3", "Project"], {"c1": 0, "c2": 1, "c3": 2, "c4": 3, "c5": 3}),
}
COVER_NOTES = {
 1: N(do="Welcome the room. Introduce yourself and CODED in one minute.",
      more=["Housekeeping: coffee at 10:15, lunch and Dhuhr at 11:45, a short break at 13:45. Prayer room and toilets.",
            "Laptop check: every laptop signs in to Microsoft 365 and opens Copilot Chat. Helpers walk the room.",
            "Everything today uses Qurtuba Gate Properties, a made-up company, so nobody touches real tenant or guest data."],
      say="Quick hands-up: who has opened Copilot at work this month?", silent="ask who has typed one question into any AI chat. That is enough to start."),
 2: N(do="Welcome back.", more=["Laptop check: Copilot Chat is open, and the footfall file from yesterday is downloaded.",
      "Today: Excel again, PowerPoint, skills, then most of the afternoon on your own Mini Project."],
      say="Yesterday you checked a notice, a reply, a brief and a chart. Today you turn that work into something you can repeat.",
      silent="ask one person which check they used at work after yesterday."),
}
OUTCOMES_NOTES = {d: N(do="Read the outcomes. Ask which one matters most for their own job.", expect="Most people pick email or presentations.",
                       say="These are things you will do yourself today, on made-up Qurtuba Gate files.", silent="pick the one you use most and say why.") for d in (1, 2)}
ROAD = {
 1: {"title": "One company. <span class=\"hl\">One full working day.</span>", "lede": "Qurtuba Gate Properties is fictional. A mall, a hotel and a leasing team.",
     "n": N(do="Point to the breaks: the cup button starts the break clock. Lunch and Dhuhr is at 11:45.",
            say="One made-up company all day, so you can make mistakes safely.")},
 2: {"title": "From one task <span class=\"hl\">to a routine.</span>", "lede": "Half of today is your own Mini Project.",
     "n": N(do="Point to the Mini Project blocks after 11:20. Lunch and Dhuhr is at 11:35.",
            say="This morning gives you the tools. This afternoon you use them on one real kind of task.")},
}
CLOSE = {
 1: {"big": "Ask well → draft → <span class=\"hl\">check.</span>", "next": "Tomorrow: Excel again, PowerPoint, skills and your Mini Project.",
     "n": N(do="Recap the day in one line.", more=["Ask everyone to bring the same laptop tomorrow, signed in."], say="Thank you. See you tomorrow at 9:00.")},
 2: {"big": "Copilot drafts. <span class=\"hl\">You decide.</span>", "next": "Thank you. Copilot drafts. You check. You decide.",
     "n": N(do="Recap the two days in one line.", more=["Point to the take-home guide and the safe-use card on the workshop site."],
            say="Pick one routine and turn it into a skill this week.")},
}

TOPICS = {
 1: {"open": "Opening", "b1": "Block 1 · How Copilot works", "b2": "Block 2 · The four elements and the data rules", "b3": "Block 3 · Word",
     "b4": "Block 4 · Outlook", "b5": "Block 5 · Long documents", "b6": "Block 6 · Excel", "close": "Close"},
 2: {"open": "Opening", "c0": "Callback", "c1": "Block 1 · Fact or assumption", "c2": "Block 2 · PowerPoint", "c3": "Block 3 · Skills and the checklist",
     "c4": "Mini Project", "c5": "Demonstrations", "c6": "Next step, post-MAP and survey", "close": "Close"},
}
DAYFN = {1: day1, 2: day2}

# Microsoft's diagram (Day 1 Block 2) and the four element colors, as in Microsoft's picture
EXTRA_CSS = """
.mb-ms{margin:8px auto 0;display:flex;flex-direction:column;align-items:center;gap:8px}
.mb-ms img{max-height:430px;max-width:100%;border-radius:14px;background:#fff;padding:10px;box-shadow:0 24px 60px -30px rgba(0,0,0,.9)}
.mb-ms figcaption{font-size:14px;color:var(--ink-dim,#AFBACB)}
.mb-four{margin:6px auto 0;max-width:1100px;background:#fff;border-radius:16px;padding:26px 32px;font-size:27px;line-height:1.5;font-weight:600;color:#1B2533}
.mb-four .g{color:#1F6FD1}.mb-four .c{color:#13776C}.mb-four .s{color:#B232A6}.mb-four .x{color:#B04E1B}
.mb-tags{display:flex;gap:12px;justify-content:center;margin-top:14px;flex-wrap:wrap}
.mb-tags span{border-radius:999px;padding:6px 18px;font-size:17px;font-weight:700;background:#fff;border:2px solid currentColor}
.mb-tags .g{color:#1F6FD1}.mb-tags .c{color:#13776C}.mb-tags .s{color:#B232A6}.mb-tags .x{color:#B04E1B}
"""
