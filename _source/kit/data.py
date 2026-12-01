# -*- coding: utf-8 -*-
"""Every fictional name, date and number for Microsoft Copilot for Beginners (CODED × Mabanee).
The fictional company is Qurtuba Gate Properties. Change numbers here only: slides, prompts, files,
answer keys, labs and backups all read this file."""
import random

COMPANY = "Qurtuba Gate Properties"
SHORT = "Qurtuba Gate"
MALL = "Qurtuba Gate Mall"
HOTEL = "Qurtuba Gate Hotel"
FICTION = "Fictional training file. Qurtuba Gate Properties and every name, number and company in it are made up."
MALL_STORES = 180
HOTEL_ROOMS = 210
ZONES = ["Zone A", "Zone B", "Zone C"]
ZONE_NAME = {"Zone A": "Fashion", "Zone B": "Family and Kids", "Zone C": "Dining and Leisure"}
ZONE_UNITS = {"Zone A": 70, "Zone B": 60, "Zone C": 50}

def kwd(x, dec=0):
    """KWD 4,620 · KWD 2,467,440 · KWD 52.6 (dec=1)"""
    return f"KWD {x:,.{dec}f}"

# ------------------------------------------------------------------ people (first names and team only)
FAHAD = "Fahad (Mall Operations)"
YOUSEF = "Yousef (Marketing)"
MARYAM = "Maryam (Tenant Relations)"
NOURA = "Noura (Leasing)"
DALAL = "Dalal (Facilities)"
HESSA = "Hessa (Hotel Guest Relations)"

# ------------------------------------------------------------------ Day 1 · Block 1 · the story and the question Copilot cannot know
B1_STORY_TIME = "Wednesday 2 December, 08:40"
PARKING_FEE_TRUE = "KWD 0.500 an hour after the first 3 free hours"   # in no public source: Copilot cannot know it

# ------------------------------------------------------------------ Day 1 · Block 3 · the parking works notes (Task 1.4)
PARK_LEVEL = "B2"
PARK_NIGHTS = ["Tuesday 8 December", "Wednesday 9 December", "Thursday 10 December"]
PARK_DATES = "Tuesday 8 to Thursday 10 December 2026"
PARK_HOURS = "11:00 PM to 6:00 AM"
PARK_REASON = "resurfacing and new line markings"
PARK_VALET = "free valet parking at Gate 3"
PARK_SHUTTLE = "a free shuttle from level B3 to the main entrance every 10 minutes"
PARK_CONTACT = "the Facilities desk, extension 4410"
PARK_OPEN_LEVELS = ["B1", "B3"]

# ------------------------------------------------------------------ Day 1 · Block 4 · the tenant air-conditioning thread (Task 1.5)
TENANT = "Sanabel Kids Wear"
TENANT_UNIT = "B-114"
TENANT_CONTACT = "Ms. Reem (store manager, Sanabel Kids Wear)"
AC_FIRST_EMAIL = "Tuesday 24 November"
AC_EMAILS = 11
AC_TECH_OLD = "Thursday 3 December"          # first promised visit (email 4)
AC_TECH_NEW = "Saturday 5 December, 9:00 AM" # moved in email 9: the reply must use this
AC_TECH_NEW_SHORT = "Saturday 5 December"
AC_PART = "the compressor part"
AC_PART_ARRIVES = "Friday 4 December"
AC_COOLERS = "two portable cooling units, delivered on Thursday 26 November"
AC_ASK = "a rent reduction for the days without air conditioning"
AC_ASK_STATUS = "not agreed: Leasing will review it, no decision yet"
AC_PROMISED = [
    ("Two portable cooling units", "Done: delivered Thursday 26 November"),
    ("A technician visit to replace the compressor", f"Moved to {AC_TECH_NEW} (email 9), after the part arrives on {AC_PART_ARRIVES}"),
    ("A daily update from Tenant Relations until the repair is done", "Ongoing"),
]
AC_OUTSTANDING = [
    ("The repair itself", f"Not done: waiting for {AC_PART}"),
    ("The rent reduction the tenant asked for", "No decision: Leasing will review"),
]

# ------------------------------------------------------------------ Day 1 · Task 1.5 extra · the hotel booking inquiry
BOOKING_CO = "Al-Rimal Engineering"
BOOKING_ROOMS = 18
BOOKING_DATES = "Thursday 14 to Sunday 17 January 2027"
BOOKING_NIGHTS = 3
BOOKING_MEETING = "a meeting room for 20 people on Friday 15 January"
BOOKING_ASK = "the corporate rate and airport transfers"

# ------------------------------------------------------------------ Day 1 · Block 5 · the lease renewal excerpt (Task 1.6)
LEASE_TENANT = "Saffron & Sage"
LEASE_UNIT = "C-021"
LEASE_AREA = 186                    # square meters
LEASE_RENT_NOW = 4200               # KWD a month, current
LEASE_RENT_NEW = 4620               # KWD a month, from the renewal (10% higher)
LEASE_START = "1 February 2027"
LEASE_YEARS = 5
LEASE_ESC = "5% every 3 years"      # rent increase
LEASE_SERVICE = 18                  # KWD per square meter a year
LEASE_SERVICE_YEAR = LEASE_SERVICE * LEASE_AREA   # 3,348 KWD a year
LEASE_FITOUT = 60                   # days, rent free
LEASE_DEPOSIT = "three months' rent"
LEASE_BREAK = "a break option after year 3, with 6 months' written notice"
LEASE_FIGURES = [  # the four figures Task 1.6 checks: (term, the lease says, clause, page)
    ("Renewal rent", f"{kwd(LEASE_RENT_NEW)} a month (the current rent is {kwd(LEASE_RENT_NOW)})", "4.1", 2),
    ("Rent increase", LEASE_ESC, "4.3", 2),
    ("Service charge", f"{kwd(LEASE_SERVICE)} per square meter a year ({kwd(LEASE_SERVICE_YEAR)} a year for {LEASE_AREA} m²)", "5.1", 3),
    ("Fit-out period", f"{LEASE_FITOUT} days, rent free", "6.2", 3),
]

# ------------------------------------------------------------------ Day 1 · Block 6 and Day 2 · Block 1 · footfall and sales (Tasks 1.7, 2.1)
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
# monthly visitors by zone, Jan to Nov 2026 (Nov is the last full month before the workshop)
FOOTFALL = {
    "Zone A": [398000, 371000, 455000, 402000, 388000, 352000, 341000, 349000, 386000, 412000, 431000],
    "Zone B": [342000, 330000, 401000, 351000, 349000, 336000, 359000, 362000, 340000, 365000, 389000],
    "Zone C": [281000, 268000, 336000, 287000, 279000, 266000, 271000, 274000, 289000, 298000, 411240],
}
# monthly sales by zone in KWD (sum of tenant-reported sales)
ZONE_SALES = {
    "Zone A": [3540000, 3264000, 4186000, 3618000, 3453000, 3098000, 2967000, 3071000, 3435000, 3667000, 3880000],
    "Zone B": [2052000, 1980000, 2446000, 2106000, 2094000, 2016000, 2154000, 2172000, 2040000, 2190000, 2334000],
    "Zone C": [1798000, 1715000, 2150000, 1837000, 1786000, 1702000, 1734000, 1753000, 1850000, 1907200, 2467440],
}
def growth(z, a="Oct", b="Nov"):
    i, j = MONTHS.index(a), MONTHS.index(b)
    return round((FOOTFALL[z][j] - FOOTFALL[z][i]) / FOOTFALL[z][i] * 100, 1)
def spv(z, m="Nov"):
    i = MONTHS.index(m)
    return round(ZONE_SALES[z][i] / FOOTFALL[z][i], 2)
GROWTH_NOV = {z: growth(z) for z in ZONES}                 # A 4.6 · B 6.6 · C 38.0
TOP_ZONE_NOV = max(ZONES, key=lambda z: GROWTH_NOV[z])     # Zone C
SPV_OCT = {z: spv(z, "Oct") for z in ZONES}                # A 8.90 · B 6.00 · C 6.40
SPV_NOV = {z: spv(z, "Nov") for z in ZONES}                # A 9.00 · B 6.00 · C 6.00
NOV_TOTAL_FOOTFALL = sum(FOOTFALL[z][-1] for z in ZONES)
# the Day 1 checked observation (Task 1.7 model answer)
OBS_D1 = (f"{TOP_ZONE_NOV} grew most from October to November ({GROWTH_NOV[TOP_ZONE_NOV]}% more visitors), "
          f"but its sales per visitor fell from {kwd(SPV_OCT['Zone C'], 2)} to {kwd(SPV_NOV['Zone C'], 2)}.")

# tenant sales sheet: (tenant, zone, category, Sep, Oct, Nov) in KWD
TENANT_SALES = [
    ("Lamsa Abayas", "Zone A", "Fashion", 61200, 64800, 67100),
    ("Dar Al Oud Perfumes", "Zone A", "Beauty", 48400, 51300, 55900),
    ("Marina Shoes", "Zone A", "Fashion", 39100, 40200, 41800),
    ("Sanabel Kids Wear", "Zone B", "Kids", 28700, 29400, 24100),
    ("Toy Harbor", "Zone B", "Kids", 33600, 35100, 47800),
    ("Al Bayt Home", "Zone B", "Home", 44900, 45800, 46300),
    ("Saffron & Sage", "Zone C", "Dining", 39800, 412000, 43900),   # PLANTED: October typed 412,000; the true value is 41,200
    ("Shuwaikh Grill House", "Zone C", "Dining", 52600, 54100, 61800),
    ("Cineplex Qurtuba", "Zone C", "Leisure", 71300, 73900, 96400),
    ("Bean & Dates Cafe", "Zone C", "Dining", 0, 0, 27900),         # opened 1 Nov 2026
]
TYPO_TENANT = "Saffron & Sage"
TYPO_MONTH = "Oct"
TYPO_WRONG = 412000
TYPO_TRUE = 41200

# Events sheet (Task 2.1 compares the Zone C rise against it)
EVENTS = [
    ("Back to School Week", "Zone B", "30 Aug to 5 Sep 2026"),
    ("Autumn Fashion Week", "Zone A", "8 to 17 Oct 2026"),
    ("Winter Kids Festival", "Zone C", "6 to 28 Nov 2026"),
    ("National Day preparation (decorations only)", "All zones", "from 15 Feb 2027"),
]
FESTIVAL = EVENTS[2]
NEW_CAFE = "Bean & Dates Cafe"      # opened 1 Nov 2026: the café Copilot blames for the Zone C rise
NEW_CAFE_SALES_NOV = 27900          # too small to explain 113,240 more visitors

# ------------------------------------------------------------------ Day 2 · Block 2 · the Q3 leasing update (Task 2.2)
Q3_OCCUPIED = {"Zone A": 67, "Zone B": 55, "Zone C": 44}
Q3_OCC = {z: round(Q3_OCCUPIED[z] / ZONE_UNITS[z] * 100, 1) for z in ZONES}        # A 95.7 · B 91.7 · C 88.0
Q3_OCC_ALL = round(sum(Q3_OCCUPIED.values()) / MALL_STORES * 100, 1)               # 92.2
Q3_RENEWALS = 14
Q3_RENEWAL_RENT = "+6.5%"     # average rent change on renewal
Q3_NEW_TENANTS = 6
Q3_PIPELINE = 9               # units in negotiation
Q3_VACANT = MALL_STORES - sum(Q3_OCCUPIED.values())   # 14
MESSY_WRONG = "Occupancy 94%"  # the messy deck's figure that does not match the update (92.2%)

# ------------------------------------------------------------------ Day 2 · Block 3 · the hotel occupancy file (Task 2.3, Mini Project B)
def _hotel():
    rnd = random.Random(2026)
    rows = []
    base = [72, 70, 74, 79, 86, 91, 88]   # 1 Nov 2026 is a Sunday: Sun..Sat pattern
    for d in range(1, 31):
        occ = base[(d - 1) % 7] + rnd.randint(-4, 4)
        if d in (19, 20): occ = 97 if d == 19 else 98   # a medical congress: two full nights
        if d == 24: occ = 61                             # a sudden drop: a cancelled group
        adr = round(46 + (occ - 70) * 0.45 + rnd.uniform(-1.5, 1.5), 1)
        rooms = round(HOTEL_ROOMS * occ / 100)
        rows.append({"date": f"{d} Nov 2026", "day": d, "occ": occ, "adr": adr, "rooms": rooms, "rev": round(rooms * adr, 1)})
    return rows
HOTEL_NOV = _hotel()
HOTEL_AVG_OCC = round(sum(r["occ"] for r in HOTEL_NOV) / len(HOTEL_NOV), 1)
HOTEL_AVG_ADR = round(sum(r["adr"] for r in HOTEL_NOV) / len(HOTEL_NOV), 1)
HOTEL_REV = round(sum(r["rev"] for r in HOTEL_NOV), 1)
# the week the skill runs on in the demo: Sunday 22 to Saturday 28 November
WEEK = [r for r in HOTEL_NOV if 22 <= r["day"] <= 28]
WEEK_LABEL = "Sunday 22 to Saturday 28 November 2026"
WEEK_AVG_OCC = round(sum(r["occ"] for r in WEEK) / 7, 1)
WEEK_AVG_ADR = round(sum(r["adr"] for r in WEEK) / 7, 1)
WEEK_REV = round(sum(r["rev"] for r in WEEK), 1)
WEEK_FLAGS = [(WEEK[i]["date"], WEEK[i - 1]["occ"], WEEK[i]["occ"]) for i in range(1, 7) if abs(WEEK[i]["occ"] - WEEK[i - 1]["occ"]) > 10]
SKILL_NAME = "Weekly hotel occupancy update"

# ------------------------------------------------------------------ Day 2 · Mini Project scenarios and the National Day campaign brief
SCENARIOS = [
    ("A", "Leasing meeting pack", "Prepare the pack for next week's leasing committee: the Q3 leasing update as a short deck in the company template, and the cover email.", "qurtuba-q3-leasing-update.docx · qurtuba-company-template.pptx · qurtuba-lease-renewal-excerpt.docx"),
    ("B", "Mall or hotel performance update", "Write the November performance update: a checked summary and chart, and the email to the general manager.", "qurtuba-mall-footfall-sales-2026.xlsx or qurtuba-hotel-occupancy-nov-2026.xlsx"),
    ("C", "Tenant or guest communication workflow", "Build the reply routine for tenant or guest messages: a summary, a reply in the right tone, and the checks.", "qurtuba-tenant-ac-thread.docx · qurtuba-hotel-booking-inquiry.eml"),
    ("D", "Marketing initiative", "Plan the National Day campaign: a one-page brief, three social posts and the email to tenants.", "qurtuba-mini-project-pack.docx (the campaign brief)"),
]
ND_DATES = "Thursday 25 and Friday 26 February 2027"
ND_BUDGET = 35000           # KWD
ND_TARGET = "12% more visitors than the same two days in 2026"
ND_ZONES = "all three zones, with the main stage in Zone C"
RUBRIC = [("Relevance", "The output solves the business need in the scenario."),
          ("Prompt clarity", "Goal, context, source and expectations are clear; the skill can be reused."),
          ("Accuracy", "Every fact and number matches the source pack."),
          ("Quality", "The output is clear, well structured and ready after a final check."),
          ("Responsible handling", "No personal data beyond the task; the checks are written down.")]

# ------------------------------------------------------------------ the quality checklist (Day 2 Block 3, cheat sheet, Mini Project)
CHECKLIST = [("Facts", "Every name, date and promise matches the source."),
             ("Numbers", "Check two or three numbers yourself against the file."),
             ("Tone", "Right for the reader: tenant, guest, manager or committee."),
             ("Data", "Only the data the task needs. No card numbers or passwords."),
             ("Owner", "A person reads it and decides before it goes out.")]

# QA round 1: the weighted ADR (revenue / rooms sold) is the hotel-industry figure; the key accepts both
WEEK_ROOMS = sum(r["rooms"] for r in WEEK)
WEEK_AVG_ADR_W = round(WEEK_REV / WEEK_ROOMS, 1)   # 50.2 (the simple mean of the daily ADR is WEEK_AVG_ADR, 49.6)
