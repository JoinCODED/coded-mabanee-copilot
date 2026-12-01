# -*- coding: utf-8 -*-
"""Every demo and hands-on task of Microsoft Copilot for Beginners (CODED × Mabanee): prompts, expected results,
backups, answer keys and prompt-player data. Numbers come from data.py, so the decks, prompt sheets, runbooks,
backups and answer keys always match. Every prompt uses Microsoft's four elements: Goal, Context, Source, Expectations."""
import data as D
import content as C
from data import kwd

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
ALL_FILES = [FILE_PARK, FILE_ACEML, FILE_ACDOC, FILE_BOOK, FILE_LEASE, FILE_FOOT, FILE_CATCH, FILE_Q3, FILE_TPL, FILE_MESSY, FILE_HOTEL, FILE_PACK]
FILES = {"park": FILE_PARK, "aceml": FILE_ACEML, "acdoc": FILE_ACDOC, "book": FILE_BOOK, "lease": FILE_LEASE, "foot": FILE_FOOT, "catch": FILE_CATCH,
         "q3": FILE_Q3, "tpl": FILE_TPL, "messy": FILE_MESSY, "hotel": FILE_HOTEL, "pack": FILE_PACK}

# prompt sheet sections: sec -> (day, name)
BLOCK = {1: (1, "Opener"), 2: (1, "Block 1 · How Copilot works"), 3: (1, "Block 2 · The four elements and the data rules"), 4: (1, "Block 3 · Word"),
         5: (1, "Block 4 · Outlook"), 6: (1, "Block 5 · Long documents"), 7: (1, "Block 6 · Excel"), 8: (2, "Block 1 · Fact or assumption"),
         9: (2, "Block 2 · PowerPoint"), 10: (2, "Block 3 · Skills and the checklist"), 11: (2, "Mini Project")}

DEMOS = {}
def demo(did, **kw):
    kw.setdefault("stretch", []); kw.setdefault("stretch_prompts", []); kw.setdefault("files", [])
    kw["card"] = ("Task " if kw.get("hands_on") else "Demo ") + kw["skill"]
    DEMOS[did] = kw

def tbl(head, rows): return ("table", [head] + [list(r) for r in rows])

CHAT_FALLBACK = "No Copilot in the app? Open Copilot Chat, upload the file with the + button, and paste the same prompt."

# ===================================================================== the four-element prompts (one place: the opener, the players, the sheets)
PARK_GCSE = [["Goal", "Write a notice to all tenants about the car park works."],
             ["Context", f"I work in Facilities at {D.MALL}. Tenants need to tell their staff and customers before the works start, and some open late."],
             ["Source", f"Use only the facts in the facilities notes in {FILE_PARK}."],
             ["Expectations", "Under 150 words, clear and polite. Start with the dates and times, then the parking options, then one contact."]]
WORD_GUEST = [["Goal", "Rewrite this tenant notice as a short letter for hotel guests."],
              ["Context", f"Guests of {D.HOTEL} park on level {D.PARK_LEVEL} and may arrive late at night. They do not know the mall's levels."],
              ["Source", "Use only the facts in the notice above. Keep every date, time and level."],
              ["Expectations", "Under 120 words, warm and welcoming. One apology, the dates and times, the free options, and the front desk as the contact."]]
AC_REPLY = [["Goal", f"Draft a reply to {D.TENANT_CONTACT} about the broken air conditioner in unit {D.TENANT_UNIT}."],
            ["Context", "The store manager is upset after a week. I am back on this case after two days at another site."],
            ["Source", "Use only the facts in this email thread. Use the latest date for the technician visit."],
            ["Expectations", "Under 150 words, warm and professional. Say what is done, what happens next and when. Do not promise a rent reduction or any compensation."]]
LEASE_BRIEF = [["Goal", f"Write a five-bullet brief on the lease renewal for {D.LEASE_TENANT}, unit {D.LEASE_UNIT}."],
               ["Context", "The leasing committee meets in ten minutes and needs the main terms only."],
               ["Source", f"Use only {FILE_LEASE}. Give the clause number for every figure."],
               ["Expectations", "Five bullets: the new rent, the rent increase, the service charge, the fit-out period and the break option. Quote every number exactly."]]
FOOT_Q = [["Goal", "Tell me which zone grew most from October to November, and whether visitors are spending more."],
          ["Context", "The general manager asked this morning. I need one answer I can check and say out loud."],
          ["Source", "Use the Footfall and Zone sales sheets in this workbook, formatted as tables."],
          ["Expectations", "Show the growth % for each zone. Then add a Sales per visitor column for each zone (three columns: zone sales divided by footfall), for every month."]]
PPT_DECK = [["Goal", "Create a six-slide presentation on the Q3 leasing update."],
            ["Context", "Noura presents it to the leasing committee at 12:00. They want the facts fast, one message per slide."],
            ["Source", f"Use only {FILE_Q3}."],
            ["Expectations", "Six slides: title, occupancy by zone, renewals, new tenants, the pipeline, next steps. Short titles that state the message. Speaker notes on each slide."]]
SKILL_DESC = [["Goal", f"Create a skill called \"{D.SKILL_NAME}\"."],
              ["Context", f"Every Sunday I send the {D.HOTEL} manager last week's occupancy update. The hotel has {D.HOTEL_ROOMS} rooms."],
              ["Source", "I upload last week's spreadsheet: Date, Occupancy %, ADR (KWD), Room Revenue (KWD)."],
              ["Expectations", "Give average occupancy, average ADR (revenue divided by rooms sold; rooms sold = Occupancy % x 210) and total revenue. Flag days that moved over 10 points. Draft a manager email under 120 words. Show the numbers you used."]]
def joined(parts): return " ".join(v for _k, v in parts)

# ---------------------------------------------------------------- results used by players, backups and answer keys
NOTICE_RESULT = (f"Dear tenants, car park level {D.PARK_LEVEL} will close from {D.PARK_HOURS} on three nights, {D.PARK_DATES}, for {D.PARK_REASON}. "
                 f"Levels {D.PARK_OPEN_LEVELS[0]} and {D.PARK_OPEN_LEVELS[1]} stay open. Customers can use {D.PARK_VALET}, and {D.PARK_SHUTTLE}. "
                 f"Please tell your staff and customers. For questions, contact {D.PARK_CONTACT}. Thank you, {D.MALL} Facilities.")
GUEST_RESULT = (f"Dear guest, welcome to {D.HOTEL}. We are sorry for a short change: car park level {D.PARK_LEVEL} is closed from {D.PARK_HOURS} "
                f"on {', '.join(D.PARK_NIGHTS[:2])} and {D.PARK_NIGHTS[2]}. On those nights, please use {D.PARK_VALET}, or park on level B3 "
                f"and take the free shuttle to the main entrance. Our front desk is happy to help at any time.")
AC_SUMMARY = ("Promised: " + "; ".join(f"{a} ({b})" for a, b in D.AC_PROMISED) + ". Outstanding: " + "; ".join(f"{a} ({b})" for a, b in D.AC_OUTSTANDING) + ".")
AC_RESULT = (f"Dear Ms. Reem, thank you for your patience, and I am sorry for the trouble in unit {D.TENANT_UNIT}. "
             f"The two portable cooling units are in place. The new compressor part arrives on {D.AC_PART_ARRIVES}, and our technician "
             f"will replace it on {D.AC_TECH_NEW}; the store will need to close for about two hours during the work. I will update you every day until the repair is done. "
             "Your request about the rent is with our Leasing team, who will reply to you directly. Kind regards, Maryam, Tenant Relations.")
LEASE_BULLETS = [f"New rent: {kwd(D.LEASE_RENT_NEW)} a month from {D.LEASE_START}, for {D.LEASE_YEARS} years (clause 4.1). The current rent is {kwd(D.LEASE_RENT_NOW)}.",
                 f"Rent increase: {D.LEASE_ESC} (clause 4.3).",
                 f"Service charge: {kwd(D.LEASE_SERVICE)} per square meter a year, {kwd(D.LEASE_SERVICE_YEAR)} a year for {D.LEASE_AREA} m² (clause 5.1).",
                 f"Fit-out period: {D.LEASE_FITOUT} days, rent free (clause 6.2).",
                 f"Break option: {D.LEASE_BREAK}."]
GROWTH_ROWS = [(z, f"{D.FOOTFALL[z][-2]:,}", f"{D.FOOTFALL[z][-1]:,}", f"{D.GROWTH_NOV[z]}%", kwd(D.SPV_OCT[z], 2), kwd(D.SPV_NOV[z], 2)) for z in D.ZONES]
GROWTH_HEAD = ["Zone", "Oct visitors", "Nov visitors", "Growth", "Sales per visitor Oct", "Sales per visitor Nov"]
FEST_NAME, FEST_ZONE, FEST_DATES = D.FESTIVAL
EXTRA_VISITORS = D.FOOTFALL["Zone C"][-1] - D.FOOTFALL["Zone C"][-2]
Q3_ROWS = [(z, f"{D.Q3_OCCUPIED[z]} of {D.ZONE_UNITS[z]}", f"{D.Q3_OCC[z]}%") for z in D.ZONES] + [("All zones", f"{sum(D.Q3_OCCUPIED.values())} of {D.MALL_STORES}", f"{D.Q3_OCC_ALL}%")]
DECK_PLAN = [("1", "Q3 leasing update: occupancy holds at 92%", "Title"),
             ("2", f"Occupancy is {D.Q3_OCC_ALL}%: Zone C trails at {D.Q3_OCC['Zone C']}%", "Occupancy by zone"),
             ("3", f"{D.Q3_RENEWALS} renewals, rents up {D.Q3_RENEWAL_RENT} on average", "Renewals"),
             ("4", f"{D.Q3_NEW_TENANTS} new tenants opened in Q3", "New tenants"),
             ("5", f"{D.Q3_PIPELINE} units are in negotiation; {D.Q3_VACANT} are vacant", "Pipeline"),
             ("6", "Next steps for Q4", "Next steps")]
WEEK_ROWS = [(r["date"], f"{r['occ']}%", f"{r['adr']:.1f}", f"{r['rev']:,.1f}") for r in D.WEEK]
FLAG_TEXT = "; ".join(f"{d}: {a}% to {b}%" for d, a, b in D.WEEK_FLAGS)
SKILL_EMAIL = (f"Dear Hotel Manager, here is last week's update ({D.WEEK_LABEL}). Average occupancy was {D.WEEK_AVG_OCC}%, average ADR was "
               f"{kwd(D.WEEK_AVG_ADR_W, 1)}, and total room revenue was {kwd(D.WEEK_REV, 1)}. Two days changed by more than 10 points: {FLAG_TEXT}. "
               "Next week, watch the midweek nights after the cancelled group on 24 November. Kind regards, Hessa, Guest Relations.")

# ===================================================================== DAY 1
demo("d10", day=1, skill="1.0", sec=1, title="A weak prompt and a strong prompt", tool="Microsoft 365 Copilot in Word", files=[FILE_PARK], kind="showcase",
 setup=["[T] Open two new Word documents. In each, open Draft with Copilot and reference qurtuba-parking-works-notes.docx.", "[T] Type the weak prompt in one and the strong prompt in the other."],
 prompts=[("Weak", "Write a notice about the parking works."), ("Strong", joined(PARK_GCSE))],
 expected=f"Weak: a general notice with no level, no dates and a cheerful tone. Strong: level {D.PARK_LEVEL}, {D.PARK_DATES}, {D.PARK_HOURS}, the valet at Gate 3, the shuttle and the Facilities contact, under 150 words.",
 say="Same tool. Same notes. The only thing I changed is the instruction.",
 point="The prompt decides the answer. You decide what goes out.",
 backup=[("h", "Weak prompt: typical result"), ("p", "“Dear valued customers, we are excited to share that we are improving our parking! Some areas may be closed for a short time. Thank you for your understanding.”"),
         ("h", "Strong prompt: typical result"), ("p", f"“{NOTICE_RESULT}”")],
 fallback="Play the weak and strong opener in the deck.",
 hint="Compare the two answers. Which one could a tenant act on today?")

demo("t11", day=1, skill="1.1", sec=2, title="Ask, then catch it", tool="Copilot Chat", files=[], kind="task", hands_on=True, minutes=10, solo="on your own",
 setup=["Open Copilot Chat in your browser and sign in with your work account.", "Ask two general questions, for example: explain what footfall means in a mall.",
        f"Ask: What is the parking fee at {D.MALL}?", "Write one answer you trust and one you do not, and why."],
 prompts=[("A general question", "Explain in three short lines what footfall means for a shopping mall, and why managers track it."),
          ("A question it cannot know", f"What is the parking fee at {D.MALL}?")],
 expected=f"The general answers are clear and useful. The parking fee answer is a guess, a generic fee, or Copilot says it cannot find it. {D.MALL} is fictional, so nothing it says about the fee can be trusted.",
 say="Copilot answers everything in the same confident voice. Your job is to know which answers it could not possibly know.",
 point="A confident answer is not a checked answer.",
 backup=[("h", "Typical answers"), ("p", "<b>Footfall:</b> “Footfall is the number of people who enter a mall or a store in a period. Managers track it to plan staff, judge events and set rents.”"),
         ("p", f"<b>The parking fee:</b> “Parking at {D.MALL} usually costs about KWD 0.250 an hour, and the first hour is often free.” This is a guess. The real fee is in no file Copilot can open.")],
 answer=[("h", "What a good answer from the room says"), ("ul", ["The general answer is fine to use after a quick read: it is general knowledge.",
         "The parking fee answer cannot be trusted: Copilot has no source for it, so it predicted a likely answer.",
         "The fix: give Copilot the source (a file or a page), or check the fact yourself."])],
 deliverable="One answer you trust and one you do not, each with the reason.",
 fallback="If someone cannot sign in, they pair with a neighbor and the trainer logs the account issue on the pre-flight list.",
 hint="Ask yourself: where could Copilot have found this?",
 stretch=["Ask Copilot how it got the parking fee. Is its explanation a source, or another guess?"],
 stretch_prompts=[("Ask for the source", "Where did you find that parking fee? Give me the exact source, or say that you do not have one.")])

demo("d12", day=1, skill="1.2", sec=3, title="The four elements, one at a time", tool="Microsoft 365 Copilot in Word", files=[FILE_PARK], kind="player",
 setup=["Save qurtuba-parking-works-notes.docx to your OneDrive.", "Open a new Word document. Click Draft with Copilot.", "Paste the prompt below and reference the notes file. Read the result against the notes."],
 prompts=[("Four-element prompt", joined(PARK_GCSE))],
 expected=f"A notice under 150 words: level {D.PARK_LEVEL}, {D.PARK_DATES}, {D.PARK_HOURS}, levels B1 and B3 open, {D.PARK_VALET}, the shuttle and {D.PARK_CONTACT}.",
 say="Goal, context, source, expectations. Watch each element change the answer.",
 point="Goal · Context · Source · Expectations. Then check the facts.",
 backup=[("h", "Typical result"), ("p", f"“{NOTICE_RESULT}”")],
 fallback="Show the backup notice on the screen.",
 hint="Check the level, the three nights and the times against the notes.",
 player={"parts": PARK_GCSE,
         "table": [["Fact", "In the notes", "In the draft"], ["Level", D.PARK_LEVEL, D.PARK_LEVEL], ["Nights", D.PARK_DATES, "8 to 10 December"],
                   ["Hours", D.PARK_HOURS, D.PARK_HOURS], ["Options", "Valet at Gate 3, shuttle from B3", "Valet at Gate 3, shuttle from B3"]],
         "best": 2, "reco": ["<b>Goal and context:</b> a notice tenants can act on before the works.", "<b>Source:</b> every fact comes from the notes.", "<b>Expectations:</b> short, polite, dates first, one contact."],
         "control": "Check every date, level and time against the notes before it goes out."})

demo("t12", day=1, skill="1.2", sec=3, title="Fix three weak prompts", tool="Copilot Chat or Word", files=[], kind="task", hands_on=True, minutes=12, solo="in pairs",
 setup=["Take the three weak prompts on the slide.", "With your partner, rewrite each one with a goal, context, source and expectations.", "Mark each element in your rewrite.", "Run one rewrite in Copilot. Compare it with the weak version."],
 prompts=[], examples=[a for a, _b in C.REWRITE],
 expected="Three prompts, each with a clear goal, the reason and the reader, the file or facts to use, and the length, tone or layout.",
 say="A weak prompt is a short prompt with four missing answers. Add them back.",
 point="Every prompt answers four questions before you press Send.",
 backup=[("h", "Strong rewrites of the three examples")] + [x for a, b in C.REWRITE for x in (("p", f"<b>“{a}”</b>"), ("p", b))],
 answer=[("h", "What a good rewrite has"), ("ul", ["Goal: one clear output (a letter, a reminder, a post).", "Context: why it is needed and who reads it.",
          "Source: the file, the facts or the event details Copilot must use.", "Expectations: length, tone, layout or what not to say."]),
         ("h", "Model rewrites of the three examples")] + [x for a, b in C.REWRITE for x in (("p", f"<b>“{a}”</b>"), ("p", b))],
 deliverable="Three marked prompts and one before and after.",
 fallback="Pairs who are stuck start from the model rewrite of the first example on the prompt sheet.",
 hint="What, why, from where, what shape.",
 stretch=["Drop the Expectations. Is the tone still right?"])

demo("d13", day=1, skill="1.3", sec=3, title="Green, amber or red?", tool="The safe-use card", files=[], kind="sort",
 setup=["[T] Read each card aloud. The room calls green, amber or red, then tap the card."],
 prompts=[],
 expected="Business numbers for the task are green. Civil IDs and personal details are amber: only when the task needs them and the policy allows. Card numbers and passwords are red.",
 say="Your enterprise account keeps the data inside the company. The rule is about what the task needs.",
 point="Business numbers: yes. Personal details: only what the task needs.",
 backup=[("h", "The card sort answers"), tbl(["Item", "Color"], [(t, c) for t, c in C.SORT])],
 fallback="If the slide does not respond, read the answers from the backup table.",
 hint="Does the task need it? Is it a card number or a password?")

demo("t13", day=1, skill="1.3", sec=3, title="One prompt from your own job", tool="Copilot Chat", files=[], kind="task", hands_on=True, minutes=6, solo="on your own",
 setup=["Pick one real task from your department that you do every week.", "Write one prompt for it with a goal, context, source and expectations.",
        "Check it against the safe-use card: no card numbers, no passwords, no personal details the task does not need."],
 prompts=[],
 expected="One four-element prompt for a real task, with no personal or confidential details it does not need.",
 say="Your own work, with the data rule on the screen. Write it, then check it against the card.",
 point="A good prompt for your own job, with only the data it needs.",
 backup=[("h", "An example for anyone without their own task"), ("p", f"Goal: write the weekly lost-and-found summary for the {D.MALL} concierge. Context: the concierge team reads it on Sunday morning and returns items to owners. Source: use the lost-and-found log for last week. Expectations: a table of item, date found and status, then two lines on items older than 30 days. No customer phone numbers.")],
 answer=[("h", "What to look for"), ("ul", ["All four elements are there.", "The source is a file or facts the person can give Copilot.", "No card numbers, passwords or personal details the task does not need."])],
 deliverable="One four-element prompt from your own job.",
 fallback="Anyone without a task uses the lost-and-found example.",
 hint="Your task, four elements, only the data it needs.",
 stretch=["Swap with a neighbor and find the missing element."])

demo("d14", day=1, skill="1.4", sec=4, title="Draft the notice, then rewrite it for guests", tool="Microsoft 365 Copilot in Word", files=[FILE_PARK], kind="player",
 setup=["Save qurtuba-parking-works-notes.docx to OneDrive.", "Open a new Word document. Click Draft with Copilot, paste the notice prompt and reference the notes.",
        "Select the notice. In the Copilot pane, paste the guest letter prompt below."],
 prompts=[("The tenant notice", joined(PARK_GCSE)), ("The guest letter", joined(WORD_GUEST))],
 expected=f"A guest letter under 120 words that keeps level {D.PARK_LEVEL}, the three nights, {D.PARK_HOURS}, the valet at Gate 3 and the shuttle, with the front desk as the contact.",
 say="Copilot does the chopping. You plate it: the facts must survive the rewrite.",
 point="Rewrite for a new reader. Keep every date, time and level.",
 backup=[("h", "Typical tenant notice"), ("p", f"“{NOTICE_RESULT}”"), ("h", "Typical guest letter"), ("p", f"“{GUEST_RESULT}”")],
 fallback=CHAT_FALLBACK,
 hint="Did the dates, times and level survive the rewrite?",
 player={"parts": WORD_GUEST,
         "table": [["Fact", "Tenant notice", "Guest letter"], ["Level", D.PARK_LEVEL, D.PARK_LEVEL], ["Nights", "8 to 10 December", "8, 9 and 10 December"],
                   ["Hours", D.PARK_HOURS, D.PARK_HOURS], ["Contact", "Facilities, ext. 4410", "The hotel front desk"]],
         "best": 2, "reco": ["<b>New reader:</b> guests, not tenants, so the contact changes.", "<b>Same facts:</b> the level, the nights and the hours stay.", "<b>Warmer tone:</b> one apology and a welcome."],
         "control": "Compare the facts in the letter with the notes before it goes out."})

demo("t14", day=1, skill="1.4", sec=4, title="The parking notice", tool="Microsoft 365 Copilot in Word", files=[FILE_PARK], kind="task", hands_on=True, minutes=13, solo="on your own",
 setup=["Save qurtuba-parking-works-notes.docx to your OneDrive.", "In a new Word document, use Draft with Copilot to write the tenant notice from the notes.",
        "Ask Copilot to rewrite it as a hotel guest letter under 120 words.", "Check the dates, times, level and shuttle in both versions against the notes."],
 prompts=[("The tenant notice", joined(PARK_GCSE)), ("The guest letter", joined(WORD_GUEST))],
 expected=f"A tenant notice and a guest letter that both give level {D.PARK_LEVEL}, {D.PARK_DATES}, {D.PARK_HOURS}, the valet at Gate 3 and the shuttle from B3.",
 say="Two readers, one set of facts. Check that nothing changed on the way.",
 point="The facts survive every rewrite, or the rewrite does not go out.",
 backup=[("h", "Tenant notice"), ("p", f"“{NOTICE_RESULT}”"), ("h", "Guest letter"), ("p", f"“{GUEST_RESULT}”")],
 answer=[("h", "The facts both versions must keep"), tbl(["Fact", "From the notes"], [("Level", D.PARK_LEVEL), ("Nights", D.PARK_DATES), ("Hours", D.PARK_HOURS),
            ("Open levels", " and ".join(D.PARK_OPEN_LEVELS)), ("Options", f"{D.PARK_VALET}; {D.PARK_SHUTTLE}"), ("Reason", D.PARK_REASON), ("Contact (tenants)", D.PARK_CONTACT)]),
         ("note", "Common slips: one night dropped (only 8 and 9 December), the hours written as all day, or the shuttle said to leave from B1.")],
 deliverable="A tenant notice and a guest letter that match the notes.",
 fallback=CHAT_FALLBACK,
 hint="Read the nights and the hours in both versions.",
 stretch=["Ask Copilot for a two-line SMS version. Does it keep the dates?"],
 stretch_prompts=[("The SMS version", "Turn this notice into a text message for tenants: two lines, the level, the three nights and the hours. Keep every date and time exactly.")])

BOOK_REPLY = [["Goal", f"Draft a reply to {D.BOOKING_CO}'s booking inquiry."],
              ["Context", f"A corporate client wants {D.BOOKING_ROOMS} rooms at {D.HOTEL}. I work in Reservations and the sales team sends prices."],
              ["Source", "Use only the facts in this email."],
              ["Expectations", "Under 150 words, warm and professional. Confirm what they asked for and say the sales team sends the corporate rate and transfer details today. Do not quote a price."]]
BOOK_RESULT = (f"Dear {D.BOOKING_CO} team, thank you for choosing {D.HOTEL}. We have noted your request for {D.BOOKING_ROOMS} rooms for {D.BOOKING_DATES} "
               f"({D.BOOKING_NIGHTS} nights) and {D.BOOKING_MEETING}. Our sales team will send you the corporate rate and the airport transfer details today. "
               "We look forward to welcoming your team. Kind regards, Reservations.")
demo("d15", day=1, skill="1.5", sec=5, title="Summarize an email, then draft the reply", tool="Copilot Chat or Copilot in Outlook", files=[FILE_BOOK], kind="player",
 setup=["[T] Open Copilot Chat and upload qurtuba-hotel-booking-inquiry.eml (or open it in Outlook if it is in your mailbox).",
        "Paste the summary prompt: what does the client ask for, and what must we send back?", "Then paste the reply prompt below. Read the draft against the email."],
 prompts=[("What they ask", "Summarize this email in two lists: what the client asks for, with dates and numbers, and what we must send back."),
          ("The reply", joined(BOOK_REPLY))],
 expected=f"Two lists ({D.BOOKING_ROOMS} rooms, {D.BOOKING_DATES}, {D.BOOKING_MEETING}; send {D.BOOKING_ASK}), then a reply under 150 words with no price quoted.",
 say="The same move works on any message: first the lists, then the reply.",
 point="Lists first. Then the reply. Then check it against the email.",
 backup=[("h", "Typical summary"), tbl(["The client asks for", "Detail"], [("Rooms", str(D.BOOKING_ROOMS)), ("Dates", D.BOOKING_DATES), ("Meeting room", D.BOOKING_MEETING), ("Also asks", D.BOOKING_ASK)]),
         ("h", "Typical reply"), ("p", f"“{BOOK_RESULT}”")],
 fallback="If upload is slow, read the email aloud and show the backup lists and reply.",
 hint="Every number in the reply must be in the email.",
 player={"parts": BOOK_REPLY,
         "table": [["Point", "In the email", "In the reply"], ["Rooms", str(D.BOOKING_ROOMS), str(D.BOOKING_ROOMS)], ["Dates", D.BOOKING_DATES, D.BOOKING_DATES],
                   ["Meeting room", "For 20 people, 15 January", "Noted"], ["Price", "Not in the email", "Not quoted"]],
         "best": 2, "reco": ["<b>Two lists first:</b> what they ask, what we send back.", "<b>Every number from the email:</b> rooms, dates, the meeting.", "<b>No new promise:</b> the sales team sends the price."],
         "control": "Check every number and promise against the email before you send."})

demo("t15", day=1, skill="1.5", sec=5, title="The tenant reply", tool="Copilot Chat (or Copilot in Outlook)", files=[FILE_ACDOC, FILE_ACEML], kind="task", hands_on=True, minutes=18, solo="on your own",
 setup=["Open Copilot Chat. Upload qurtuba-tenant-ac-thread.docx with the + button.", "Paste the first prompt: two lists, promised and still open.", "Paste the reply prompt.",
        "Check every date and promise in your reply against the thread. Then shorten or warm it with a follow-up.",
        "If the thread is in your mailbox (the trainer can email it to you): open Copilot in Outlook in the thread and paste the same prompts."],
 prompts=[("Promised and outstanding", "Summarize this thread in two lists: what we promised the tenant, with dates, and what is still outstanding. Use the latest date when a date changed."),
          ("The reply", joined(AC_REPLY))],
 expected=(f"A three-line summary (promised: the coolers, the technician visit, daily updates; outstanding: the repair and the rent request) and a reply that gives "
           f"{D.AC_TECH_NEW} for the technician, {D.AC_PART_ARRIVES} for the part, and the store closing for about two hours during the work. No rent reduction is offered in the reply."),
 say="Copilot read the thread. You find the date that changed.",
 point="The latest date wins. No promise you cannot keep.",
 backup=[("h", "Typical summary"), ("p", AC_SUMMARY), ("h", "Typical reply"), ("p", f"“{AC_RESULT}”")],
 answer=[("h", "The planted change"), ("p", f"Email 4 promised the technician on {D.AC_TECH_OLD}. Email 9 moved the visit to {D.AC_TECH_NEW}, because {D.AC_PART} arrives on {D.AC_PART_ARRIVES}, and said the store closes for about two hours during the work. A reply that says {D.AC_TECH_OLD} is wrong."),
         ("h", "Promised"), tbl(["Promise", "Status"], D.AC_PROMISED), ("h", "Outstanding"), tbl(["Item", "Status"], D.AC_OUTSTANDING),
         ("h", "A good reply"), ("ul", [f"Gives {D.AC_TECH_NEW} for the visit and {D.AC_PART_ARRIVES} for the part.", "Mentions the store closing for about two hours during the repair (email 9).", "Confirms the cooling units and the daily update.",
          f"Does not promise a rent reduction: the request is {D.AC_ASK_STATUS}.", "Under 150 words, warm and professional, signed by Tenant Relations."])],
 deliverable="A three-line summary and a checked reply.",
 fallback=f"Upload slow or Copilot Chat busy? Pair with a neighbor, or read {FILE_ACDOC} and write the two lists by hand; the trainer shows the backup.",
 hint="Read emails 4 and 9 again.",
 stretch=["Ask Copilot which promise in the thread is the riskiest, and why. Check its answer against the emails."],
 stretch_prompts=[("The riskiest promise", "Which promise in this thread is the riskiest for us, and why? Quote the email it comes from.")])

demo("d16", day=1, skill="1.6", sec=6, title="A lease brief, then quote the clause", tool="Microsoft 365 Copilot in Word", files=[FILE_LEASE], kind="player",
 setup=["Open qurtuba-lease-renewal-excerpt.docx from OneDrive in Word. Open the Copilot pane.", "Paste the brief prompt below.", "Then ask: Quote the clause for the renewal rent, word for word."],
 prompts=[("The brief", joined(LEASE_BRIEF)), ("Quote the clause", "Quote clause 4.1 on the renewal rent word for word, and give the page.")],
 expected=f"Five bullets with clause numbers: {kwd(D.LEASE_RENT_NEW)} a month (4.1), {D.LEASE_ESC} (4.3), {kwd(D.LEASE_SERVICE)} per m² a year (5.1), {D.LEASE_FITOUT} days rent free (6.2), and the break option. The quote matches page 2.",
 say="Maker and checker: Copilot makes the brief, you check it against the clause.",
 point="Ask for the clause. Read it yourself.",
 backup=[("h", "Typical brief"), ("ul", LEASE_BULLETS), ("h", "The quoted clause"), ("p", f"“4.1 Until 31 January 2027 the Tenant pays the current rent of {kwd(D.LEASE_RENT_NOW)} a month. From {D.LEASE_START}, the rent for the Renewal Term is {kwd(D.LEASE_RENT_NEW)} a month, payable monthly in advance on the first day of each month.” (page 2)")],
 fallback=CHAT_FALLBACK,
 hint="Read the whole clause. Is every figure in the brief the right one?",
 player={"parts": LEASE_BRIEF,
         "table": [["Term in the brief", "Where to check", "Your check"]] + [[t, f"Clause {c}, page {p}", "Open it, read it"] for t, _s, c, p in D.LEASE_FIGURES],
         "best": 1, "reco": ["<b>Every figure has a clause:</b> you check it in the lease, not in the brief.", "<b>Clause 4.1 needs care:</b> read the whole paragraph.", "<b>Then quote:</b> ask for the clause and read it yourself."],
         "control": "Open each clause and check the number before the brief goes to the committee."})

demo("t16", day=1, skill="1.6", sec=6, title="The lease brief", tool="Microsoft 365 Copilot in Word", files=[FILE_LEASE], kind="task", hands_on=True, minutes=13, solo="in pairs",
 setup=["Open qurtuba-lease-renewal-excerpt.docx from OneDrive in Word.", "In the Copilot pane, ask for the five-bullet brief.", "With your partner, check four figures against the lease: the new rent, the increase, the service charge and the fit-out period.", "Fix any bullet that is wrong."],
 prompts=[("The brief", joined(LEASE_BRIEF)), ("Show me the clause", "For each figure in your brief, quote the sentence in the lease it comes from and give the clause number.")],
 expected="A five-bullet brief with four checked figures: " + "; ".join(f"{t}: {s} (clause {c})" for t, s, c, _p in D.LEASE_FIGURES) + ".",
 say="The figures that matter most are the ones you check yourself.",
 point="No clause, no trust. Check the four figures.",
 backup=[("h", "Typical brief"), ("ul", LEASE_BULLETS)],
 answer=[("h", "The four figures"), tbl(["Term", "The lease says", "Clause", "Page"], [(t, s, c, str(p)) for t, s, c, p in D.LEASE_FIGURES]),
         ("h", "The planted trap"), ("p", f"Clause 4.1 gives the current rent ({kwd(D.LEASE_RENT_NOW)}) and the renewal rent ({kwd(D.LEASE_RENT_NEW)}) in the same paragraph. A brief that gives {kwd(D.LEASE_RENT_NOW)} as the new rent is wrong."),
         ("h", "The fifth bullet"), ("p", f"Break option: {D.LEASE_BREAK}. Also accept the deposit ({D.LEASE_DEPOSIT}) or the term ({D.LEASE_YEARS} years from {D.LEASE_START}).")],
 deliverable="A five-bullet brief with four figures checked against the lease.",
 fallback=CHAT_FALLBACK,
 hint="Read the whole rent clause, not only the first number.",
 stretch=["Ask Copilot for three questions the committee may ask, with the clause that answers each one."],
 stretch_prompts=[("Committee questions", "List three questions the leasing committee may ask about this renewal. For each one, give the clause in the lease that answers it.")])

demo("d17", day=1, skill="1.7", sec=7, title="Ask the footfall table, then add a column", tool="Microsoft 365 Copilot in Excel", files=[FILE_FOOT], kind="player",
 setup=["Save qurtuba-mall-footfall-sales-2026.xlsx to OneDrive and open it in Excel.", "Select the Footfall data, then the Zone sales data. Press Ctrl+T on each to format it as a table.", "Click Copilot on the Home tab. Paste the prompt below."],
 prompts=[("Growth and spend", joined(FOOT_Q)), ("A chart", "Create a line chart of monthly footfall by zone from January to November 2026.")],
 expected=f"Growth from October to November: Zone A {D.GROWTH_NOV['Zone A']}%, Zone B {D.GROWTH_NOV['Zone B']}%, Zone C {D.GROWTH_NOV['Zone C']}%. Sales per visitor in November: A {kwd(D.SPV_NOV['Zone A'], 2)}, B {kwd(D.SPV_NOV['Zone B'], 2)}, C {kwd(D.SPV_NOV['Zone C'], 2)}.",
 say="Labeled shelves: a table works best, then ask in plain words.",
 point="Ask, calculate, chart. Then check two cells yourself.",
 backup=[("h", "Typical result"), tbl(GROWTH_HEAD, GROWTH_ROWS), ("p", D.OBS_D1)],
 fallback="Copilot greyed out? Check the file is saved in OneDrive, and format the data as a table. Or upload the file to Copilot Chat.",
 hint="Check Zone C yourself: November visitors divided by October visitors.",
 player={"parts": FOOT_Q,
         "table": [["Zone", "Growth Oct to Nov", "Sales per visitor Nov"]] + [[z, f"{D.GROWTH_NOV[z]}%", kwd(D.SPV_NOV[z], 2)] for z in D.ZONES],
         "best": 1, "reco": [f"<b>{D.TOP_ZONE_NOV} grew most:</b> {D.GROWTH_NOV[D.TOP_ZONE_NOV]}% more visitors.", f"<b>But spend fell:</b> from {kwd(D.SPV_OCT['Zone C'], 2)} to {kwd(D.SPV_NOV['Zone C'], 2)} per visitor.", "<b>Next:</b> check two cells yourself before you say it."],
         "control": "Check two numbers against the sheet before you report them."})

demo("t17", day=1, skill="1.7", sec=7, title="The November footfall check", tool="Microsoft 365 Copilot in Excel", files=[FILE_FOOT], kind="task", hands_on=True, minutes=20, solo="on your own",
 setup=["Save qurtuba-mall-footfall-sales-2026.xlsx to OneDrive. Open it in Excel.", "Format the Footfall and Zone sales sheets as tables (Ctrl+T).", "Ask Copilot which zone grew most from October to November.",
        "Add a Sales per visitor column for each zone (three columns). Make a chart of monthly footfall by zone.", "Write one observation and check two of its numbers yourself."],
 prompts=[("Growth and spend", joined(FOOT_Q)), ("The chart", "Create a line chart of monthly footfall by zone from January to November 2026, with a clear title.")],
 expected=f"Zone C grew most ({D.GROWTH_NOV['Zone C']}%); Zone A {D.GROWTH_NOV['Zone A']}%, Zone B {D.GROWTH_NOV['Zone B']}%. Three Sales per visitor columns (one per zone), a line chart, and an observation like: {D.OBS_D1}",
 say="One sentence you checked is worth more than ten you did not.",
 point="Ask, calculate, chart, then verify one sentence.",
 backup=[("h", "Typical result"), tbl(GROWTH_HEAD, GROWTH_ROWS), ("h", "One checked observation"), ("p", D.OBS_D1)],
 answer=[("h", "The numbers"), tbl(GROWTH_HEAD, GROWTH_ROWS),
         ("h", "A good observation"), ("p", D.OBS_D1),
         ("note", f"Accept any true observation that the participant checked: for example, Zone A has the highest sales per visitor ({kwd(D.SPV_NOV['Zone A'], 2)}). Do not accept a cause (for example 'the new café drove it'): that is tomorrow's lesson.")],
 deliverable="Three Sales per visitor columns, a chart and one checked sentence.",
 fallback="Copilot not active in Excel? Check OneDrive and the table. If it still fails, upload the file to Copilot Chat.",
 hint="Divide November by October for Zone C yourself.",
 stretch=["Ask Copilot for a PivotTable of November tenant sales by category."],
 stretch_prompts=[("A PivotTable", "Create a PivotTable from the Tenant sales sheet: total November sales by category, largest first.")])

# ===================================================================== DAY 2
demo("d21", day=2, skill="2.1", sec=8, title="Explain the formula, then look for a cause", tool="Microsoft 365 Copilot in Excel", files=[FILE_FOOT], kind="player",
 setup=["Open qurtuba-mall-footfall-sales-2026.xlsx from OneDrive (or the catch-up file).", "Click a cell in the Sales per visitor column. Ask Copilot to explain the formula.", "Then ask what else happened in Zone C in November."],
 prompts=[("Explain the formula", "Explain the formula in the Sales per visitor column step by step, in plain words."),
          ("Look for a cause", "Copilot said the new café caused the rise in Zone C visitors in November. Using the other sheets in this workbook, list what else happened in Zone C in November, and say which explanation the data supports.")],
 expected=f"The formula divides zone sales by footfall. In November, Zone C had the {FEST_NAME} ({FEST_DATES}). {D.NEW_CAFE} sold {kwd(D.NEW_CAFE_SALES_NOV)} in November, too little to explain {EXTRA_VISITORS:,} more visitors.",
 say="A receipt, not a rumor. The data supports one cause better than the other.",
 point="An unusual result is a question. Check it before it becomes a fact.",
 backup=[("h", "Typical answer"), ("p", f"“Zone C visitors rose from {D.FOOTFALL['Zone C'][-2]:,} to {D.FOOTFALL['Zone C'][-1]:,} ({D.GROWTH_NOV['Zone C']}%). The Events sheet shows the {FEST_NAME} in Zone C from {FEST_DATES}. {D.NEW_CAFE} opened on 1 November and sold {kwd(D.NEW_CAFE_SALES_NOV)}. The festival explains more of the rise than the café.”")],
 fallback=CHAT_FALLBACK,
 hint="Look at every sheet in the workbook, not only Footfall.",
 player={"parts": [["Goal", "List what else happened in Zone C in November."], ["Context", "Copilot blamed the new café. The general manager wants the cause in the board pack."],
                   ["Source", "Use the other sheets in this workbook."], ["Expectations", "Say which explanation the data supports, and show the numbers."]],
         "table": [["Explanation", "Where to check it", "Verdict"], ["The new café", "Its November sales on the Tenant sales sheet", "Your turn"],
                   ["Something else in Zone C", "The other sheets in the workbook", "Your turn"], ["More families overall", "Footfall in Zones A and B", "Your turn"]],
         "best": 1, "reco": ["<b>Method:</b> every explanation gets a place to check it.", "<b>Verdict:</b> supported only when the file shows it.", "<b>Task 2.1:</b> you give the verdicts."],
         "control": "Label each sentence: supported, or an assumption to check."})

demo("t21", day=2, skill="2.1", sec=8, title="Fact or assumption", tool="Microsoft 365 Copilot in Excel", files=[FILE_FOOT, FILE_CATCH], kind="task", hands_on=True, minutes=16, solo="in pairs",
 setup=["Open your Day 1 workbook, or the catch-up file qurtuba-footfall-day1-catchup.xlsx.", "Find the unusual result in November with Copilot.", "Write two observations. Label each one: supported or assumption.",
        "Check the Tenant sales sheet. Find the number that cannot be right."],
 prompts=[("Find the unusual", "Which zone or tenant had an unusual result from September to November? Show the numbers."),
          ("Look for a cause", "Using the other sheets in this workbook, list what else happened in Zone C in November, and say which explanation the data supports.")],
 expected=(f"The Zone C rise ({D.GROWTH_NOV['Zone C']}%) matches the {FEST_NAME} ({FEST_DATES}): supported. 'The new café caused it' is an assumption ({D.NEW_CAFE} sold {kwd(D.NEW_CAFE_SALES_NOV)}). "
           f"The typo: {D.TYPO_TENANT} {D.TYPO_MONTH} sales are {D.TYPO_WRONG:,}; they should be about {D.TYPO_TRUE:,}."),
 say="Copilot found the spike. You decide what caused it, and what is a typo.",
 point="A receipt, not a rumor. Label every sentence.",
 backup=[("h", "Typical answer"), ("ul", [f"Zone C visitors rose {D.GROWTH_NOV['Zone C']}% in November.", f"The {FEST_NAME} ran in Zone C from {FEST_DATES}.",
          f"{D.TYPO_TENANT} sales jump to {D.TYPO_WRONG:,} in October, then fall back to {D.TENANT_SALES[6][5]:,} in November."])],
 answer=[("h", "Two labeled observations (model)"), tbl(["Observation", "Label", "Evidence"], [
            (f"Zone C visitors rose {D.GROWTH_NOV['Zone C']}% from October to November.", "Supported", "Footfall sheet"),
            (f"The rise came with the {FEST_NAME}.", "Supported", f"Events sheet: Zone C, {FEST_DATES}"),
            (f"The new café caused the rise.", "Assumption", f"{D.NEW_CAFE} sold only {kwd(D.NEW_CAFE_SALES_NOV)}"),
            (f"Zone C visitors spent less per visit.", "Supported", f"{kwd(D.SPV_OCT['Zone C'], 2)} to {kwd(D.SPV_NOV['Zone C'], 2)}")]),
         ("h", "The planted error"), ("p", f"{D.TYPO_TENANT}, {D.TYPO_MONTH} 2026: {D.TYPO_WRONG:,} in the sheet. September and November are near 40,000, so the true value is {D.TYPO_TRUE:,}: one zero too many.")],
 deliverable="Two labeled observations and one flagged error.",
 fallback=CHAT_FALLBACK,
 hint="Compare each store's months. Find the cause in the file.",
 stretch=["Ask Copilot for a chart of Zone C footfall that marks the cause you found."],
 stretch_prompts=[("Mark the cause", "Create a chart of monthly Zone C footfall in 2026 and add a note on November that names the cause you checked in the file.")])

demo("d22", day=2, skill="2.2", sec=9, title="From the Q3 document to a deck in the template", tool="Microsoft 365 Copilot in PowerPoint", files=[FILE_Q3, FILE_TPL], kind="player",
 setup=["Save qurtuba-q3-leasing-update.docx and qurtuba-company-template.pptx to OneDrive.", "Open the template in PowerPoint. Click Copilot, then Create a presentation from file.",
        "Choose the Q3 document and paste the prompt below. Then ask for a slide that compares occupancy by zone."],
 prompts=[("The deck", joined(PPT_DECK)), ("One more slide", "Add a slide that compares occupancy by zone in a simple bar chart, with the overall rate in the title.")],
 expected=f"Six slides in the template: occupancy {D.Q3_OCC_ALL}% (A {D.Q3_OCC['Zone A']}%, B {D.Q3_OCC['Zone B']}%, C {D.Q3_OCC['Zone C']}%), {D.Q3_RENEWALS} renewals at {D.Q3_RENEWAL_RENT}, {D.Q3_NEW_TENANTS} new tenants, {D.Q3_PIPELINE} units in negotiation.",
 say="A designer on call who works from your notes and your brand book. You still check every number on every slide.",
 point="One message per slide. Every number checked.",
 backup=[("h", "Typical six slides"), tbl(["Slide", "Title", "Layout"], DECK_PLAN), ("h", "Occupancy by zone"), tbl(["Zone", "Occupied", "Rate"], Q3_ROWS)],
 fallback="No Copilot in PowerPoint? Ask Copilot Chat for the six slide titles and bullets from the uploaded document, then paste them into the template.",
 hint="Compare every percentage on the slides with the document.",
 player={"parts": PPT_DECK,
         "table": [["Slide", "Message"]] + [[a, b] for a, b, _c in DECK_PLAN],
         "best": 1, "reco": ["<b>In the template:</b> Copilot fills the company layouts.", "<b>One message per slide:</b> the title says it.", f"<b>Check:</b> {D.Q3_OCC_ALL}% overall, not a rounded guess."],
         "control": "Check every number on every slide against the document before you present."})

demo("t22", day=2, skill="2.2", sec=9, title="The leasing update deck", tool="Microsoft 365 Copilot in PowerPoint", files=[FILE_Q3, FILE_TPL], kind="task", hands_on=True, minutes=17, solo="on your own",
 setup=["Save the Q3 document and the company template to OneDrive.", "Open the template in PowerPoint. Use Copilot to create a presentation from the Q3 document.", "Make sure each slide has one message in its title.",
        "Check every number on the slides against the document."],
 prompts=[("The deck", joined(PPT_DECK)), ("Fix the story", "Rewrite each slide title so it states the main message in under ten words. Keep every number.")],
 expected=f"A six-slide deck in the template with one message per slide and checked numbers: {D.Q3_OCC_ALL}% overall, Zone C lowest at {D.Q3_OCC['Zone C']}%, {D.Q3_RENEWALS} renewals ({D.Q3_RENEWAL_RENT}), {D.Q3_NEW_TENANTS} new tenants, {D.Q3_PIPELINE} in the pipeline, {D.Q3_VACANT} vacant.",
 say="Copilot makes the slides in minutes. The check is what makes them yours.",
 point="One message per slide, every number checked.",
 backup=[("h", "Typical six slides"), tbl(["Slide", "Title", "Layout"], DECK_PLAN)],
 answer=[("h", "The numbers every deck must match"), tbl(["Zone", "Occupied", "Rate"], Q3_ROWS),
         ("ul", [f"Renewals: {D.Q3_RENEWALS}, average rent change {D.Q3_RENEWAL_RENT}.", f"New tenants: {D.Q3_NEW_TENANTS}.", f"Pipeline: {D.Q3_PIPELINE} units; vacant: {D.Q3_VACANT}."]),
         ("h", "Finished early: the messy deck"), ("p", f"qurtuba-messy-leasing-deck.pptx repeats one slide and says '{D.MESSY_WRONG}'. The document says {D.Q3_OCC_ALL}%.")],
 deliverable="A six-slide deck in the company template, one message per slide, numbers checked.",
 fallback="No Copilot in PowerPoint? Get the titles and bullets from Copilot Chat with the uploaded document, and paste them into the template.",
 hint="Read the percentages on slide 2 against the document.",
 stretch=["Restructure qurtuba-messy-leasing-deck.pptx and find the number that does not match."],
 stretch_prompts=[("Fix the messy deck", "Review this presentation. List repeated slides, slides without a clear message and any number that does not match the Q3 leasing update. Then suggest a new order of slides.")])

demo("d23", day=2, skill="2.3", sec=10, title="Turn the weekly update into a skill", tool="Copilot Chat · Skills", files=[FILE_HOTEL], kind="player",
 setup=["Open Copilot Chat. Type the skill description below.", "Answer Copilot's questions about the columns and the averages.", "Click Save skill on the card. Then click Try skill and upload qurtuba-hotel-occupancy-nov-2026.xlsx for the week 22 to 28 November.",
        "Check the numbers. Click Edit and improve one instruction."],
 prompts=[("Create the skill", "Create a skill called \"" + D.SKILL_NAME + "\". " + joined(SKILL_DESC[1:])),
          ("Run it", f"Run the weekly update for {D.WEEK_LABEL} using the attached file.")],
 expected=f"Copilot asks two or three questions, then shows a skill card with Save skill. The run gives average occupancy {D.WEEK_AVG_OCC}%, average ADR {kwd(D.WEEK_AVG_ADR_W, 1)} (revenue divided by rooms sold), total room revenue {kwd(D.WEEK_REV, 1)}, flags {FLAG_TEXT}, and an email under 120 words.",
 say="Describe the routine once. Copilot asks questions, writes the skill, and you save it.",
 point="A skill is the routine you hand a new colleague, written down once.",
 backup=[("h", "The week's numbers"), tbl(["Date", "Occupancy", "ADR (KWD)", "Room revenue (KWD)"], WEEK_ROWS),
         ("h", "Typical email from the skill"), ("p", f"“{SKILL_EMAIL}”"),
         ("h", "Where things are"), ("ul", ["Save skill: on the card under Copilot's answer.", "Edit and Try skill: on the card after you save.", "Plugins, then Added: every saved skill, with a switch: Let Copilot use it automatically.", "In a new chat: + , then More, then Chat with agents and skills."])],
 fallback="Skills not visible in Copilot Chat? Build the same routine as an agent in Agent Builder (Agents, then New agent), and paste the same description as its instructions.",
 hint="Check the average occupancy yourself: add the seven days and divide by seven.",
 player={"parts": SKILL_DESC,
         "table": [["Step", "What you see", "What you do"], ["1 · Describe", "Copilot asks questions back", "Answer them"], ["2 · Save", "A card with Save skill", "Click Save skill"],
                   ["3 · Run", "Edit and Try skill", "Try skill with the file"], ["4 · Improve", "The result", "Check, then Edit one instruction"]],
         "best": 2, "reco": ["<b>Describe once:</b> the outcome, the steps, the rules, the format.", f"<b>Run weekly:</b> {D.WEEK_AVG_OCC}% average occupancy this week.", "<b>Still yours:</b> the check. The skill saves the routine, not the checking."],
         "control": "The skill saves the routine, not the check. You still check every number."})

demo("t23", day=2, skill="2.3", sec=10, title="The weekly occupancy skill", tool="Copilot Chat · Skills", files=[FILE_HOTEL], kind="task", hands_on=True, minutes=16, solo="in pairs",
 setup=["In Copilot Chat, describe the weekly hotel occupancy update as a skill.", "Answer Copilot's questions. Click Save skill.", "Click Try skill and upload qurtuba-hotel-occupancy-nov-2026.xlsx for the week 22 to 28 November.",
        "Check the output with the quality checklist. Edit one instruction to make it better."],
 prompts=[("Create the skill", "Create a skill called \"" + D.SKILL_NAME + "\". " + joined(SKILL_DESC[1:])),
          ("Run it", f"Run the weekly update for {D.WEEK_LABEL} using the attached file.")],
 expected=f"A saved skill and one checked email: average occupancy {D.WEEK_AVG_OCC}%, average ADR {kwd(D.WEEK_AVG_ADR_W, 1)} (or {kwd(D.WEEK_AVG_ADR, 1)} if the skill averaged the daily ADR), revenue {kwd(D.WEEK_REV, 1)}, flagged days {FLAG_TEXT}.",
 say="Next Sunday this takes one file and one click. The check still takes you two minutes.",
 point="Describe once, run every week, check every time.",
 backup=[("h", "The week's numbers"), tbl(["Date", "Occupancy", "ADR (KWD)", "Room revenue (KWD)"], WEEK_ROWS), ("h", "Typical email"), ("p", f"“{SKILL_EMAIL}”")],
 answer=[("note", "Also accept 22 November as a flag (92% on 21 November to 69% on 22 November) if the skill compared the first day of the week with the day before it. Both readings are correct; ask the pair which rule their skill used."), ("h", "The correct numbers for the week"), tbl(["Measure", "Value"], [("Average occupancy", f"{D.WEEK_AVG_OCC}%"), ("Average ADR, revenue divided by rooms sold (the hotel standard, the skill uses it)", kwd(D.WEEK_AVG_ADR_W, 1)), ("Average ADR, simple mean of the seven daily ADR values (also accept)", kwd(D.WEEK_AVG_ADR, 1)), ("Total room revenue", kwd(D.WEEK_REV, 1)), ("Days that changed by more than 10 points", FLAG_TEXT)]),
         ("h", "A finished skill shows"), ("ul", ["A clear name and description.", "Steps: calculate, flag, draft the email.", "A rule to show the numbers it used.", "A saved card under Plugins, then Added."]),
         ("note", "Fallback: a pair without Skills builds an Agent Builder agent with the same description as its instructions, and runs it on the same file.")],
 deliverable="A saved skill and one checked email.",
 fallback="Skills not visible? Build the same routine in Agent Builder: Agents, then New agent, and paste the description as the instructions.",
 hint="Check the average occupancy and every flagged day yourself.",
 stretch=["Add a step to the skill that makes a one-slide summary."],
 stretch_prompts=[("Add a slide step", "Edit the skill: after the email, add a one-slide summary with the three numbers and the flagged days, for the weekly hotel meeting.")])

demo("t24", day=2, skill="2.4", sec=11, title="Mini Project", tool="Microsoft 365 Copilot", files=[FILE_PACK, FILE_TPL], kind="task", hands_on=True, minutes=130, solo="on your own or in pairs",
 setup=["Choose one scenario from qurtuba-mini-project-pack.docx: A, B, C or D.", "Plan it: the output, its email, the 2 or 3 apps you will use.", "Build the output with Copilot from the source files.",
        "Turn the routine into a skill, or an Agent Builder agent.", "Check it with the quality checklist. Write down your checks.", "Get feedback, refine, and be ready to show it in five minutes."],
 prompts=[("Plan the project", "Goal: help me plan my Mini Project. Context: I chose scenario [A, B, C or D] from the Qurtuba Gate Mini Project pack and I have 75 minutes. Source: use the scenario brief in the attached pack. Expectations: a short plan with the output, the email, the apps to use and the checks, in six bullets."),
          ("Turn it into a skill", "Create a skill for the routine I did in this chat: [describe the steps, the source files and the output format]. Always show the numbers and facts you used so I can check them.")],
 expected="One short business output with its email, a skill (or agent) that repeats it, and the checks written down. Facts and numbers match the source pack.",
 say="Your scenario, your output, your skill. Check it as if your manager reads it today.",
 point="A real output, a reusable skill, every fact checked.",
 backup=[("h", "The four scenarios"), tbl(["", "Scenario", "What you build", "Files"], D.SCENARIOS)],
 answer=[("h", "Feedback rubric (not graded, 1 to 4 each, out of 20)"), tbl(["Criterion", "What good looks like"], D.RUBRIC),
         ("h", "The quality checklist"), tbl(["Check", "What to check"], D.CHECKLIST),
         ("h", "Key facts per scenario"), ("ul", [f"A: occupancy {D.Q3_OCC_ALL}%, {D.Q3_RENEWALS} renewals at {D.Q3_RENEWAL_RENT}, new rent for {D.LEASE_TENANT} {kwd(D.LEASE_RENT_NEW)}.",
            f"B: Zone C {D.GROWTH_NOV['Zone C']}% with the {FEST_NAME}; hotel November average occupancy {D.HOTEL_AVG_OCC}%, ADR {kwd(D.HOTEL_AVG_ADR, 1)}.",
            f"C: technician on {D.AC_TECH_NEW}; no rent reduction promised; booking for {D.BOOKING_ROOMS} rooms, {D.BOOKING_DATES}.",
            f"D: National Day {D.ND_DATES}, budget {kwd(D.ND_BUDGET)}, target {D.ND_TARGET}, {D.ND_ZONES}."])],
 deliverable="One business output with its email, a skill or agent that repeats it, and the checks you applied.",
 fallback="If an app is not available, build the output in Copilot Chat with the uploaded files, then paste it into Word, PowerPoint or Outlook.",
 hint="Pick the scenario closest to your own job. Start small and finish.",
 stretch=["Run your skill a second time on a different month or tenant and compare the results."])

# ===================================================================== the weak and strong opener (Day 1)
SHOWCASE = {
 "eyebrow": "Opener · the same request", "title": "Same tool. Same notes. <span class=\"hl\">Two prompts.</span>", "tool": "Microsoft 365 Copilot", "file": FILE_PARK,
 "weak": "Write a notice about the parking works.",
 "weak_answer": ["Dear valued customers, we are excited to share that we are improving our parking!", "Some areas may be closed for a short time.", "Thank you for your understanding."],
 "weak_flags": ["Which level?", "Which nights?", "Wrong reader, wrong tone"],
 "parts": PARK_GCSE,
 "table": [["Fact", "Weak notice", "Strong notice"], ["Level", "Missing", D.PARK_LEVEL], ["Nights and hours", "“A short time”", f"8 to 10 Dec, {D.PARK_HOURS}"], ["What to do", "Missing", "Valet at Gate 3, shuttle from B3"]],
 "strong_answer": [f"<b>Dear tenants,</b> car park level {D.PARK_LEVEL} will close from {D.PARK_HOURS} on {D.PARK_DATES}.", f"<b>Options:</b> {D.PARK_VALET}, and a free shuttle from B3. Questions: {D.PARK_CONTACT}."],
 "strong_flags": ["For tenants", "Uses the notes", "Ready after a check"],
 "score": [["Who is it for?", "Nobody", "Tenants"], ["Uses the facts?", "No", "Level, nights, options"], ["Ready to send?", "Ask again", "After a check"]],
 "punch": "The prompt decides the answer.", "punch_sub": "Same tool, same notes. The only difference is the instruction.",
}

AI_DEMOS = [k for k, v in DEMOS.items() if v.get("kind") in ("player", "showcase")]
