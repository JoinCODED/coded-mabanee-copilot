# -*- coding: utf-8 -*-
"""The 12 fictional sample files for Microsoft Copilot for Beginners (CODED × Mabanee), all about Qurtuba Gate Properties.
    python3 gen_files.py OUTDIR        (the kit keeps them in ../files; the site copies them unchanged)
Names never change once built: participants download them."""
import sys, os, datetime as dt
from email.message import EmailMessage
from email.utils import format_datetime
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.chart import LineChart, Reference
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_BREAK
from pptx import Presentation
from pptx.util import Inches, Pt as PPt
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
import data as D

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

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "files")
os.makedirs(OUT, exist_ok=True)
FIXED = dt.datetime(2026, 12, 1, 9, 0, 0)
KW = dt.timezone(dt.timedelta(hours=3))
HEADFILL = PatternFill("solid", fgColor="0E4D5C")
HEADFONT = Font(bold=True, color="FFFFFF")

def stamp(d, title):
    cp = d.core_properties; cp.author = "CODED"; cp.title = title; cp.created = FIXED; cp.modified = FIXED; cp.last_modified_by = "CODED"

def doc(name, title, blocks):
    d = Document()
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
    d.add_heading(title, 1)
    for kind, val in blocks:
        if kind == "p": d.add_paragraph(val)
        elif kind == "b": d.add_paragraph(val, style="List Bullet")
        elif kind == "n": d.add_paragraph(val, style="List Number")
        elif kind == "h": d.add_heading(val, 2)
        elif kind == "break": d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif kind == "table":
            head, rows = val
            t = d.add_table(rows=1, cols=len(head)); t.style = "Light Grid Accent 1"
            for i, h in enumerate(head): t.rows[0].cells[i].text = h
            for r in rows:
                cells = t.add_row().cells
                for i, v in enumerate(r): cells[i].text = str(v)
    d.add_paragraph(D.FICTION).runs[0].italic = True
    stamp(d, title)
    d.save(os.path.join(OUT, name))

# ------------------------------------------------------------------ 1 · parking works notes (Task 1.4)
doc(FILE_PARK, "Car park works: notes for the tenant notice (Dalal, Facilities)", [
    ("p", "From: Dalal (Facilities). To: Tenant Relations and Marketing. Mon 30 Nov 2026."),
    ("p", "Rough notes, please turn into the tenant notice. Must go out by Wed 2 Dec, 12:00."),
    ("b", f"Level {D.PARK_LEVEL} of the {D.MALL} car park CLOSED for 3 nights: {D.PARK_DATES}."),
    ("b", f"Hours each night: {D.PARK_HOURS}. Level {D.PARK_LEVEL} reopens at 6:00 AM each morning."),
    ("b", f"Reason: {D.PARK_REASON}. Contractor on site all three nights."),
    ("b", f"Levels {' and '.join(D.PARK_OPEN_LEVELS)} stay open as normal."),
    ("b", f"For staff and late visitors: {D.PARK_VALET}, 11:00 PM to 1:00 AM."),
    ("b", f"Also {D.PARK_SHUTTLE}."),
    ("b", "Tenants: please tell your night staff and cleaning teams. Deliveries at night use the loading bay, not B2."),
    ("b", "Any cars still on B2 at 11:00 PM will be moved to B3 by security (no charge). Please avoid this."),
    ("b", f"Questions: {D.PARK_CONTACT}."),
    ("p", "Hotel guests also use B2 at night. Hessa will need a short version for guests."),
])

# ------------------------------------------------------------------ 2 · the tenant air-conditioning thread (Task 1.5): 11 emails
ME = "maryam.tr@qurtubagate.example"; REEM = "reem@sanabelkidswear.example"; FAC = "dalal.fac@qurtubagate.example"; LEASE = "noura.leasing@qurtubagate.example"
AC = [  # (n, date, time, from_name, from_addr, subject, body)
 (1, dt.datetime(2026, 11, 24, 10, 12), "Reem, Sanabel Kids Wear", REEM, "Air conditioning not working in unit B-114",
  "Dear Tenant Relations,\n\nThe air conditioning in our store, unit B-114, stopped working this morning. The store is very hot and customers are leaving after a few minutes. Please send someone today.\n\nRegards,\nReem\nStore Manager, Sanabel Kids Wear"),
 (2, dt.datetime(2026, 11, 24, 11, 5), "Maryam, Tenant Relations", ME, "RE: Air conditioning not working in unit B-114",
  "Dear Ms. Reem,\n\nThank you for telling us. I am sorry for the trouble. I have asked Facilities to inspect the unit this afternoon. I will update you by the end of the day.\n\nBest regards,\nMaryam\nTenant Relations, Qurtuba Gate Mall"),
 (3, dt.datetime(2026, 11, 24, 17, 40), "Dalal, Facilities", FAC, "RE: Air conditioning not working in unit B-114",
  "Maryam,\n\nWe inspected B-114. The compressor of the unit's cooling system has failed. We need to order the compressor part from the supplier. Until then we can put two portable cooling units in the store.\n\nDalal, Facilities"),
 (4, dt.datetime(2026, 11, 25, 9, 15), "Maryam, Tenant Relations", ME, "RE: Air conditioning not working in unit B-114",
  f"Dear Ms. Reem,\n\nOur Facilities team found that the compressor has failed. The part is on order. We will deliver two portable cooling units to your store as soon as possible. A technician will replace the compressor on {D.AC_TECH_OLD}.\n\nI will send you a short update every day until the repair is done.\n\nBest regards,\nMaryam"),
 (5, dt.datetime(2026, 11, 25, 12, 30), "Reem, Sanabel Kids Wear", REEM, "RE: Air conditioning not working in unit B-114",
  "Dear Maryam,\n\nThank you. Please make sure the cooling units arrive before the weekend. Our sales are already down this week.\n\nReem"),
 (6, dt.datetime(2026, 11, 26, 14, 0), "Maryam, Tenant Relations", ME, "RE: Air conditioning not working in unit B-114",
  "Dear Ms. Reem,\n\nUpdate: the two portable cooling units were delivered to B-114 today at 13:30. Please tell me if the temperature is still a problem.\n\nBest regards,\nMaryam"),
 (7, dt.datetime(2026, 11, 29, 10, 20), "Reem, Sanabel Kids Wear", REEM, "RE: Air conditioning not working in unit B-114",
  f"Dear Maryam,\n\nThe cooling units help, but the store is still warm in the afternoon. We have lost sales for almost a week. We would like to ask for {D.AC_ASK}.\n\nReem"),
 (8, dt.datetime(2026, 11, 29, 15, 45), "Maryam, Tenant Relations", ME, "RE: Air conditioning not working in unit B-114",
  "Dear Ms. Reem,\n\nI understand. I have passed your request for a rent reduction to our Leasing team. They will review it and reply to you directly. I cannot confirm anything about the rent at this stage.\n\nBest regards,\nMaryam"),
 (9, dt.datetime(2026, 11, 30, 9, 5), "Dalal, Facilities", FAC, "RE: Air conditioning not working in unit B-114",
  f"Maryam,\n\nThe supplier has delayed the compressor part. It now arrives on {D.AC_PART_ARRIVES}. The technician visit moves from {D.AC_TECH_OLD} to {D.AC_TECH_NEW}. Please tell the tenant. The store will need to be closed for about two hours during the work.\n\nDalal"),
 (10, dt.datetime(2026, 11, 30, 11, 0), "Noura, Leasing", LEASE, "RE: Air conditioning not working in unit B-114",
  "Maryam,\n\nWe received the request from Sanabel Kids Wear. Leasing will review it with Finance next week. No decision yet, so please do not promise any reduction.\n\nNoura, Leasing"),
 (11, dt.datetime(2026, 12, 1, 8, 50), "Reem, Sanabel Kids Wear", REEM, "RE: Air conditioning not working in unit B-114",
  "Dear Maryam,\n\nIt has been a week. Can you please confirm when the technician is coming, and whether we will get any reduction? I need to tell the owner today.\n\nReem"),
]
def ac_text():
    parts = []
    for n, when, name, addr, subj, body in reversed(AC):
        parts.append(f"----- Email {n} of {D.AC_EMAILS} -----\nFrom: {name} <{addr}>\nDate: {when.strftime('%A %d %B %Y, %H:%M')}\nSubject: {subj}\n\n{body}\n")
    return "\n".join(parts)

def eml(name, subj, frm, to, when, body):
    m = EmailMessage()
    m["From"] = frm; m["To"] = to; m["Subject"] = subj
    m["Date"] = format_datetime(when.replace(tzinfo=KW)); m["Message-ID"] = f"<{name}@qurtubagate.example>"
    m["X-Note"] = "Fictional training file"
    m.set_content(body + "\n\n" + D.FICTION + "\n")
    with open(os.path.join(OUT, name), "wb") as f: f.write(bytes(m))

eml(FILE_ACEML, "FW: Air conditioning not working in unit B-114 (11 emails)", "Maryam, Tenant Relations <maryam.tr@qurtubagate.example>",
    "Maryam, Tenant Relations <maryam.tr@qurtubagate.example>", dt.datetime(2026, 12, 1, 9, 0),
    "The full email thread with Sanabel Kids Wear (unit B-114), newest first. Forwarded to myself for the reply.\n\n" + ac_text())

blocks = [("p", f"The full email thread with {D.TENANT} (unit {D.TENANT_UNIT}), newest first. {D.AC_EMAILS} emails.")]
for n, when, name, addr, subj, body in reversed(AC):
    blocks.append(("h", f"Email {n} of {D.AC_EMAILS} · {name}"))
    blocks.append(("p", f"From: {name} <{addr}> · {when.strftime('%A %d %B %Y, %H:%M')}"))
    blocks.append(("p", f"Subject: {subj}"))
    for para in body.split("\n\n"): blocks.append(("p", para))
doc(FILE_ACDOC, f"Email thread: air conditioning in unit {D.TENANT_UNIT}", blocks)

# ------------------------------------------------------------------ 3 · the hotel booking inquiry (Task 1.5 extra)
eml(FILE_BOOK, f"Group booking inquiry: {D.BOOKING_ROOMS} rooms, January 2027", "Sara, Al-Rimal Engineering <sara.admin@alrimal-eng.example>",
    "Reservations, Qurtuba Gate Hotel <reservations@qurtubagate.example>", dt.datetime(2026, 11, 30, 13, 20),
    f"Dear Reservations team,\n\n{D.BOOKING_CO} is holding its regional project meeting in Kuwait in January. We would like to book "
    f"{D.BOOKING_ROOMS} rooms at {D.HOTEL} for {D.BOOKING_NIGHTS} nights, {D.BOOKING_DATES}.\n\n"
    f"We also need {D.BOOKING_MEETING}, with a projector and coffee breaks.\n\n"
    f"Could you please send {D.BOOKING_ASK} for 18 guests? Four guests arrive late on Thursday, after 11:00 PM.\n\n"
    "We need your reply by Thursday 3 December so we can confirm the trip.\n\nKind regards,\nSara\nAdministration Manager, Al-Rimal Engineering")

# ------------------------------------------------------------------ 4 · the lease renewal excerpt (Task 1.6): 4 pages
F = {t: (s, c, p) for t, s, c, p in D.LEASE_FIGURES}
doc(FILE_LEASE, f"Lease renewal agreement (excerpt) · Unit {D.LEASE_UNIT}, {D.MALL}", [
    ("p", f"Landlord: {D.COMPANY}. Tenant: {D.LEASE_TENANT} Café Company W.L.L. Premises: unit {D.LEASE_UNIT}, Zone C (Dining and Leisure), {D.MALL}, Kuwait."),
    ("p", "This excerpt contains clauses 1 to 7 of the renewal agreement. Schedules and signature pages are not included."),
    ("h", "1. Definitions"),
    ("p", "1.1 In this agreement, the Lease means the original lease signed on 1 February 2022 and renewed by this agreement."),
    ("p", f"1.2 Premises means unit {D.LEASE_UNIT} with a lettable area of {D.LEASE_AREA} square meters, as shown on the plan in Schedule 1."),
    ("h", "2. Renewal"),
    ("p", f"2.1 The Landlord and the Tenant agree to renew the Lease for a further term of {D.LEASE_YEARS} years starting on {D.LEASE_START} (the Renewal Term)."),
    ("p", "2.2 All terms of the Lease continue unless this agreement changes them."),
    ("h", "3. Use"),
    ("p", "3.1 The Tenant will use the Premises only as a café serving food and drinks, with seating for up to 60 guests."),
    ("p", "3.2 Opening hours follow the mall's hours. The Tenant may open until 1:00 AM on Thursday and Friday nights with the Landlord's written approval."),
    ("break", None),
    ("h", "4. Rent"),
    ("p", f"4.1 Until 31 January 2027 the Tenant pays the current rent of {D.kwd(D.LEASE_RENT_NOW)} a month. From {D.LEASE_START}, the rent for the Renewal Term is {D.kwd(D.LEASE_RENT_NEW)} a month, payable monthly in advance on the first day of each month."),
    ("p", "4.2 Rent is paid by bank transfer to the Landlord's account named in Schedule 2. Late payment carries a charge of 1% of the unpaid amount for each month or part of a month."),
    ("p", f"4.3 The rent increases by {D.LEASE_ESC} of the Renewal Term. The first increase applies on 1 February 2030."),
    ("p", "4.4 Rent does not include utilities, which the Tenant pays separately on the readings of its own meters."),
    ("break", None),
    ("h", "5. Service charge"),
    ("p", f"5.1 The Tenant pays a service charge of {D.kwd(D.LEASE_SERVICE)} per square meter a year for the shared areas of the mall, including cleaning, security, air conditioning of shared areas and car park operation. For the Premises this is {D.kwd(D.LEASE_SERVICE_YEAR)} a year, paid in four equal quarterly payments."),
    ("p", "5.2 The Landlord may review the service charge once a year with 60 days' written notice."),
    ("h", "6. Fit-out"),
    ("p", "6.1 The Tenant will refurbish the Premises to the Landlord's design standards before the start of the Renewal Term or within the fit-out period."),
    ("p", f"6.2 The Landlord gives the Tenant a fit-out period of {D.LEASE_FITOUT} days, rent free, starting on {D.LEASE_START}. The service charge is payable during the fit-out period."),
    ("p", "6.3 The Tenant must have the Landlord's written approval of the fit-out drawings before any work starts."),
    ("break", None),
    ("h", "7. Deposit, break option and other terms"),
    ("p", f"7.1 The Tenant keeps a security deposit equal to {D.LEASE_DEPOSIT} with the Landlord for the Renewal Term."),
    ("p", f"7.2 The Tenant has {D.LEASE_BREAK}. If the Tenant uses the break option, the fit-out period rent is not repaid."),
    ("p", "7.3 The Tenant must hold insurance for its fit-out, stock and public liability, and send the Landlord a copy of the policy each year."),
    ("p", "7.4 The Tenant may not assign or sublet the Premises without the Landlord's written consent."),
    ("p", "7.5 This agreement is governed by the laws of the State of Kuwait."),
])

# ------------------------------------------------------------------ 5 and 6 · the footfall and sales workbook, and the Day 1 catch-up (Tasks 1.7, 2.1)
def head_row(ws, row=1):
    for c in ws[row]: c.font = HEADFONT; c.fill = HEADFILL; c.alignment = Alignment(horizontal="center")

def foot_book(path, catchup):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Footfall"
    ws.append(["Month"] + D.ZONES); head_row(ws)
    for i, m in enumerate(D.MONTHS): ws.append([f"{m} 2026"] + [D.FOOTFALL[z][i] for z in D.ZONES])
    n = len(D.MONTHS) + 1
    for row in ws.iter_rows(min_row=2, max_row=n, min_col=2): [setattr(c, "number_format", "#,##0") for c in row]
    if catchup:
        for j, z in enumerate(D.ZONES):
            col = 5 + j
            ws.cell(1, col, f"Sales per visitor {z} (KWD)")
            for i in range(len(D.MONTHS)):
                ws.cell(i + 2, col, f"='Zone sales'!{'BCD'[j]}{i + 2}/{'BCD'[j]}{i + 2}").number_format = "0.00"
        head_row(ws)
        t = Table(displayName="Footfall", ref=f"A1:G{n}")
        t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(t)
        ch = LineChart(); ch.title = "Monthly visitors by zone, Jan to Nov 2026"; ch.y_axis.title = "Visitors"; ch.height = 9; ch.width = 18
        ch.add_data(Reference(ws, min_col=2, max_col=4, min_row=1, max_row=n), titles_from_data=True)
        ch.set_categories(Reference(ws, min_col=1, min_row=2, max_row=n))
        ws.add_chart(ch, "I2")
    for col, w in zip("ABCDEFG", (12, 12, 12, 12, 26, 26, 26)): ws.column_dimensions[col].width = w
    ws.cell(n + 2, 1, "Visitors counted by the door sensors, all entrances of each zone. Nov 2026 is the last full month.")
    ws.cell(n + 3, 1, D.FICTION)

    zs = wb.create_sheet("Zone sales")
    zs.append(["Month"] + [f"{z} sales (KWD)" for z in D.ZONES]); head_row(zs)
    for i, m in enumerate(D.MONTHS): zs.append([f"{m} 2026"] + [D.ZONE_SALES[z][i] for z in D.ZONES])
    for row in zs.iter_rows(min_row=2, min_col=2): [setattr(c, "number_format", "#,##0") for c in row]
    for col in "ABCD": zs.column_dimensions[col].width = 20
    zs.cell(n + 2, 1, "Total monthly sales reported by all tenants in each zone, from the leasing system."); zs.cell(n + 3, 1, D.FICTION)

    ts = wb.create_sheet("Tenant sales")
    ts.append(["Tenant", "Zone", "Category", "Sep 2026 (KWD)", "Oct 2026 (KWD)", "Nov 2026 (KWD)"]); head_row(ts)
    for r in D.TENANT_SALES: ts.append(list(r))
    for row in ts.iter_rows(min_row=2, min_col=4): [setattr(c, "number_format", "#,##0") for c in row]
    for col, w in zip("ABCDEF", (24, 10, 12, 16, 16, 16)): ts.column_dimensions[col].width = w
    k = len(D.TENANT_SALES) + 3
    ts.cell(k, 1, "Monthly sales reported by a sample of tenants (typed in by the leasing team). Bean & Dates Cafe opened on 1 Nov 2026.")
    ts.cell(k + 1, 1, D.FICTION)

    es = wb.create_sheet("Events")
    es.append(["Event", "Zone", "Dates"]); head_row(es)
    for r in D.EVENTS: es.append(list(r))
    es.append(["Opening of Bean & Dates Cafe", "Zone C", "1 Nov 2026"])
    for col, w in zip("ABC", (44, 12, 22)): es.column_dimensions[col].width = w
    es.cell(len(D.EVENTS) + 4, 1, D.FICTION)

    wb.properties.creator = "CODED"; wb.properties.created = FIXED; wb.properties.modified = FIXED; wb.properties.lastModifiedBy = "CODED"
    wb.save(path)
foot_book(os.path.join(OUT, FILE_FOOT), False)
foot_book(os.path.join(OUT, FILE_CATCH), True)

# ------------------------------------------------------------------ 7 · the Q3 leasing update (Task 2.2, scenario A)
doc(FILE_Q3, f"{D.MALL} · Leasing update, Q3 2026 (July to September)", [
    ("p", f"Prepared by {D.NOURA.split(' (')[0]}, Leasing, for the leasing committee. October 2026."),
    ("h", "1. Summary"),
    ("p", f"Occupancy at the end of Q3 was {D.Q3_OCC_ALL}%: {sum(D.Q3_OCCUPIED.values())} of {D.MALL_STORES} units are let and {D.Q3_VACANT} are vacant. "
          f"We renewed {D.Q3_RENEWALS} leases with an average rent change of {D.Q3_RENEWAL_RENT}, and signed {D.Q3_NEW_TENANTS} new tenants."),
    ("h", "2. Occupancy by zone"),
    ("table", (["Zone", "Units", "Let", "Occupancy"], [(f"{z} ({D.ZONE_NAME[z]})", D.ZONE_UNITS[z], D.Q3_OCCUPIED[z], f"{D.Q3_OCC[z]}%") for z in D.ZONES] +
               [("All zones", D.MALL_STORES, sum(D.Q3_OCCUPIED.values()), f"{D.Q3_OCC_ALL}%")])),
    ("p", "Zone C has the most vacant units. Two of them are large dining units on the upper floor."),
    ("h", "3. Renewals"),
    ("p", f"{D.Q3_RENEWALS} leases came up for renewal in Q3 and all {D.Q3_RENEWALS} renewed. The average rent change on renewal was {D.Q3_RENEWAL_RENT}. "
          "Fashion units in Zone A had the strongest increases."),
    ("h", "4. New tenants"),
    ("p", f"We signed {D.Q3_NEW_TENANTS} new tenants: three in Zone B (kids and home), two in Zone C (dining), one in Zone A (beauty). "
          "Bean & Dates Cafe opens in Zone C on 1 November 2026."),
    ("h", "5. Pipeline"),
    ("p", f"{D.Q3_PIPELINE} vacant units are in negotiation. We expect to sign four of them by the end of Q4."),
    ("h", "6. Outlook for Q4"),
    ("b", "Fill the two large dining units in Zone C before the National Day season."),
    ("b", "Review the service charge for 2027 with Finance."),
    ("b", "Start renewal talks for leases ending in Q1 2027, including Saffron & Sage (unit C-021)."),
])

# ------------------------------------------------------------------ 8 and 9 · the company template and the messy deck (Task 2.2)
TEAL = RGBColor(0x0E, 0x4D, 0x5C); SAND = RGBColor(0xD9, 0xB2, 0x6F); WHITE = RGBColor(0xFF, 0xFF, 0xFF); INK = RGBColor(0x1F, 0x2A, 0x30)

def bg(slide, color):
    f = slide.background.fill; f.solid(); f.fore_color.rgb = color

def tb(slide, x, y, w, h, text, size=18, color=INK, bold=False, font="Calibri"):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = box.text_frame; tf.word_wrap = True
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = line; r.font.size = PPt(size); r.font.color.rgb = color; r.font.bold = bold; r.font.name = font
    return box

def bar(slide, color, y=0, h=0.18):
    s = slide.shapes.add_shape(1, 0, Inches(y), Inches(13.333), Inches(h)); s.fill.solid(); s.fill.fore_color.rgb = color; s.line.fill.background()

def footer(slide, dark=False):
    tb(slide, 0.5, 7.0, 9, 0.35, "Qurtuba Gate Properties · fictional", 10, WHITE if dark else INK)

def props(p, title):
    cp = p.core_properties; cp.author = "CODED"; cp.title = title; cp.created = FIXED; cp.modified = FIXED; cp.last_modified_by = "CODED"

def template(path):
    """A real company template: the branding lives in the theme, the slide master and named layouts,
    so Copilot in PowerPoint (Create a presentation from file) inherits it."""
    import copy
    from lxml import etree
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    A = "http://schemas.openxmlformats.org/drawingml/2006/main"
    P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
    p = Presentation(); k = 13.333 / 10; p.slide_width = Inches(13.333); p.slide_height = Inches(7.5)
    master = p.slide_master
    # theme: colors and fonts, named "Qurtuba Gate"
    tpart = master.part.part_related_by(RT.THEME)
    th = etree.fromstring(tpart.blob); th.set("name", "Qurtuba Gate")
    cs = th.find(f".//{{{A}}}clrScheme"); cs.set("name", "Qurtuba Gate")
    cols = {"dk1": "0E4D5C", "lt1": "FFFFFF", "dk2": "0A3440", "lt2": "F4EBDD",
            "accent1": "D9B26F", "accent2": "5FA8A0", "accent3": "E8D5AE", "accent4": "9CC5BF", "accent5": "B8864A", "accent6": "C9D6D3",
            "hlink": "D9B26F", "folHlink": "E8D5AE"}
    for name, hexv in cols.items():
        el = cs.find(f"{{{A}}}{name}")
        for ch in list(el): el.remove(ch)
        etree.SubElement(el, f"{{{A}}}srgbClr", val=hexv)
    fs = th.find(f".//{{{A}}}fontScheme"); fs.set("name", "Qurtuba Gate")
    fs.find(f"{{{A}}}majorFont/{{{A}}}latin").set("typeface", "Segoe UI Semibold")
    fs.find(f"{{{A}}}minorFont/{{{A}}}latin").set("typeface", "Segoe UI")
    tpart._blob = etree.tostring(th, xml_declaration=True, encoding="UTF-8", standalone=True)
    # master: dark teal ground, light text (color map), sand titles, footer and a sand accent bar
    cm = master._element.find(f"{{{P_NS}}}clrMap")
    for a_, v in (("bg1", "dk1"), ("tx1", "lt1"), ("bg2", "dk2"), ("tx2", "lt2")): cm.set(a_, v)
    f = master.background.fill; f.solid(); f.fore_color.rgb = TEAL
    ts = master._element.find(f".//{{{P_NS}}}titleStyle/{{{A}}}lvl1pPr/{{{A}}}defRPr")
    for ch in list(ts):
        if ch.tag == f"{{{A}}}solidFill": ts.remove(ch)
    sf = etree.Element(f"{{{A}}}solidFill"); etree.SubElement(sf, f"{{{A}}}srgbClr", val="D9B26F"); ts.insert(0, sf); ts.set("b", "1")
    for shp in list(master.placeholders) + [ph for lay in master.slide_layouts for ph in lay.placeholders]:
        if shp.left is not None: shp.left = int(shp.left * k); shp.width = int(shp.width * k)
    tmp = p.slides.add_slide(master.slide_layouts[6])
    bar_ = tmp.shapes.add_shape(1, Inches(0.6), Inches(6.85), Inches(1.4), Inches(0.06)); bar_.fill.solid(); bar_.fill.fore_color.rgb = SAND; bar_.line.fill.background(); bar_.name = "Qurtuba accent bar"
    ft = tb(tmp, 0.6, 6.95, 9, 0.35, "Qurtuba Gate Properties · fictional", 10, SAND, False, "Segoe UI"); ft.name = "Qurtuba footer"
    sp = master.shapes._spTree; nid = 900
    for shp in (bar_, ft):
        el = copy.deepcopy(shp._element); el.find(f".//{{{P_NS}}}cNvPr").set("id", str(nid)); nid += 1; sp.append(el)
    rid = p.slides._sldIdLst[-1].rId; p.part.drop_rel(rid); p.slides._sldIdLst.remove(p.slides._sldIdLst[-1])
    # layouts: keep five with clear names; drop the rest
    L = master.slide_layouts
    keep = {0: "Title", 2: "Section Header", 1: "Title and Content", 5: "Title Only (chart)", 7: "Closing"}
    lays = list(L)
    for i, lay in enumerate(lays):
        if i in keep: lay.name = keep[i]
    clos = lays[7]
    for ph in list(clos.placeholders):
        if ph.placeholder_format.type is not None and ph.placeholder_format.idx == 1: ph._element.getparent().remove(ph._element)
    for i, lay in enumerate(lays):
        if i not in keep: L.remove(lay)
    byname = {lay.name: lay for lay in master.slide_layouts}
    # the five example slides, each on its layout's placeholders
    s = p.slides.add_slide(byname["Title"]); s.shapes.title.text = "Presentation title"
    s.placeholders[1].text = "Subtitle · department · date"
    s = p.slides.add_slide(byname["Section Header"]); s.shapes.title.text = "Section title"
    s.placeholders[1].text = "One short line about this section"
    s = p.slides.add_slide(byname["Title and Content"]); s.shapes.title.text = "Slide title: one message per slide"
    body = s.placeholders[1].text_frame; body.text = "First point, one line"
    for t in ("Second point, one line", "Third point, one line", "At most five bullets"): body.add_paragraph().text = t
    s = p.slides.add_slide(byname["Title Only (chart)"]); s.shapes.title.text = "Chart title: what the numbers show"
    cd = CategoryChartData(); cd.categories = ["Zone A", "Zone B", "Zone C"]; cd.add_series("Example", (1, 2, 3))
    s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.8), Inches(1.7), Inches(8.5), Inches(4.8), cd)
    tb(s, 9.6, 1.9, 3.3, 4.3, "Replace the example data. Add the source of the numbers under the chart.", 16, WHITE, False, "Segoe UI")
    s = p.slides.add_slide(byname["Closing"]); s.shapes.title.text = "Thank you"
    for ph in s.placeholders:
        if ph.placeholder_format.idx != 0: ph.text = "Contact name · department · extension"; break
    props(p, "Qurtuba Gate Properties company template"); p.save(path)
template(os.path.join(OUT, FILE_TPL))

def messy(path):
    p = Presentation(); blank = p.slide_layouts[6]
    slides = [
        ("Leasing!!!", "Q3 update\nleasing team", "Comic Sans MS", 40, RGBColor(0xC0, 0x00, 0x00)),
        ("Occupancy", f"{D.MESSY_WRONG}\nZone A good, Zone C not good", "Times New Roman", 28, INK),
        ("Renewals", f"{D.Q3_RENEWALS} renewals\nrent went up\nfashion strongest\nmore details in the report\nask Noura", "Arial", 18, INK),
        ("Occupancy", f"{D.MESSY_WRONG}\nZone A good, Zone C not good", "Times New Roman", 28, INK),   # repeated slide
        ("New tenants + pipeline + Q4 plans + service charge", f"{D.Q3_NEW_TENANTS} new tenants, {D.Q3_PIPELINE} in pipeline, service charge review, National Day, Bean & Dates opening 1 Nov, two big units in Zone C empty, renewals for Q1 2027 start soon",
         "Courier New", 12, INK),
        ("Some photos", "(photos to be added)", "Georgia", 24, RGBColor(0x00, 0x70, 0x30)),
        ("Zone C", "vacant units\nupper floor\nneed to fill before National Day", "Verdana", 22, INK),
        ("Questions?", "", "Impact", 54, RGBColor(0x70, 0x30, 0xA0)),
    ]
    for title, body, font, size, color in slides:
        s = p.slides.add_slide(blank)
        tb(s, 0.5, 0.4, 9, 1.2, title, size, color, True, font)
        if body: tb(s, 0.7, 1.8, 8.6, 5, body, max(12, size - 12), INK, False, font)
        tb(s, 0.5, 7.0, 9, 0.35, "Qurtuba Gate Properties · fictional", 9, INK)
    props(p, "Leasing Q3 (draft, messy)"); p.save(path)
messy(os.path.join(OUT, FILE_MESSY))

# ------------------------------------------------------------------ 10 · the hotel occupancy workbook (Task 2.3, scenario B)
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "November 2026"
ws.append(["Date", "Occupancy %", "ADR (KWD)", "Room Revenue (KWD)"]); head_row(ws)
for r in D.HOTEL_NOV: ws.append([dt.date(2026, 11, r["day"]), r["occ"], r["adr"], r["rev"]])
for row in ws.iter_rows(min_row=2):
    row[0].number_format = "dd/mm/yyyy"; row[1].number_format = "0"; row[2].number_format = "0.0"; row[3].number_format = "#,##0.0"
for col, w in zip("ABCD", (14, 14, 12, 20)): ws.column_dimensions[col].width = w
ws.freeze_panes = "A2"
ns = wb.create_sheet("Notes")
for line in [f"Daily figures for {D.HOTEL} ({D.HOTEL_ROOMS} rooms), November 2026, from the hotel system.",
             "Occupancy % = rooms sold / rooms available. ADR = average daily rate per room sold. Room Revenue = rooms sold × ADR.",
             "19 and 20 November: a medical congress filled the hotel. 24 November: a group booking was cancelled.", D.FICTION]:
    ns.append([line])
ns.column_dimensions["A"].width = 110
wb.properties.creator = "CODED"; wb.properties.created = FIXED; wb.properties.modified = FIXED; wb.properties.lastModifiedBy = "CODED"
wb.save(os.path.join(OUT, FILE_HOTEL))

# ------------------------------------------------------------------ 11 · the Mini Project pack (Task 2.4)
pack = [("p", "Choose ONE scenario. Work alone or in pairs. Use two or three Microsoft 365 apps and only the files named here."),
        ("p", "Your deliverable: one short business output, its supporting communication (an email), a Copilot skill (or an Agent Builder agent) that repeats the task, and a short list of the checks you made.")]
for code, name, what, files in D.SCENARIOS:
    pack += [("h", f"Scenario {code} · {name}"), ("p", what), ("p", f"Files: {files}")]
pack += [("h", "The National Day campaign brief (Scenario D)"),
         ("b", f"Dates: {D.ND_DATES}."), ("b", f"Budget: {D.kwd(D.ND_BUDGET)} for the two days."), ("b", f"Target: {D.ND_TARGET}."),
         ("b", f"Where: {D.ND_ZONES}."), ("b", "Audience: families and young people in Kuwait. Tone: proud, warm, respectful."),
         ("b", "Needed: a one-page brief for the marketing manager, three social posts (English), and an email to all tenants about decorations and opening hours."),
         ("h", "The quality checklist")] + [("b", f"{a}: {b}") for a, b in D.CHECKLIST] + [
         ("h", "The feedback rubric (for feedback only, not graded)"),
         ("table", (["Criterion", "What good looks like", "Score (1 to 4)"], [(a, b, "") for a, b in D.RUBRIC]))]
doc(FILE_PACK, "Mini Project pack · Qurtuba Gate Properties", pack)

for f in sorted(os.listdir(OUT)): print(f"{os.path.getsize(os.path.join(OUT, f)):>8}  {f}")
