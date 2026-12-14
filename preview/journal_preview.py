"""2027 bullet journal - unified design system preview (cell-centred version).

Every page is built from the same parts: grid, header, body, guidelines.
Type and colour follow Atelier: Libre Caslon Display for titles, Lexend for
everything else, both read from preview/fonts/. A missing font stops the build.

Usage: python3 preview/journal_preview.py preview/bujo-2027-design-preview.pdf
"""
import datetime as dt
import os
import sys

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

# ---------------------------------------------------------------- system
W, H = 1620, 2160
CELL = 63                         # 7 mm
OX = (W - 25 * CELL) / 2          # grid centred: 22.5
OY = (H - 34 * CELL) / 2          # 9
LEFT, RIGHT = 2, 23               # content columns (dot columns)
BODY_TOP = 5                      # first body cell row
GUIDE_LAST = 32                   # last guideline cell row (cell 33 = margin)

FONT_FILES = {                     # name used in STYLE -> file in preview/fonts/
    "Display":  "LibreCaslonDisplay-Regular.ttf",
    "Regular":  "Lexend-Regular.ttf",
    "Medium":   "Lexend-Medium.ttf",
    "SemiBold": "Lexend-SemiBold.ttf",
}
CAP = {}                           # cap height / size, read from each font


def load_fonts():
    """Register the Atelier fonts. A stand-in would hide a wrong build, so a missing file stops it."""
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
    missing = [f for f in FONT_FILES.values() if not os.path.isfile(os.path.join(here, f))]
    if missing:
        sys.exit("Missing from preview/fonts/: " + ", ".join(missing) + ". No journal was written.")
    for name, f in FONT_FILES.items():
        pdfmetrics.registerFont(TTFont(name, os.path.join(here, f)))
        CAP[name] = pdfmetrics.getFont(name).face.capHeight / 1000


load_fonts()


def rgb(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


INK = rgb("#2B2620")               # Atelier ink
GREY = rgb("#6F665A")              # Atelier muted
WARM = rgb("#9C9488")              # dots and rules: today's contrast, Grey's hue
ACCENT = rgb("#CC5E3C")            # Atelier terracotta: the header rule, one accent per page
DOTC = WARM
RULE = WARM

STYLE = {                          # font, size, colour
    "title":   ("Display", 96, INK),
    "heading": ("SemiBold", 40, INK),
    "label":   ("Medium", 34, INK),
    "meta":    ("Regular", 34, GREY),
    "note":    ("Regular", 26, GREY),
}
NOTE_MARGIN = 0.09                 # a note leaves this share of the content width free

WEEK1 = dt.date(2026, 12, 28)
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
RENDERED = set()                   # destinations present in this preview


def X(col):
    return OX + col * CELL


def Y(row):
    """Top-down y of a dot row, converted to PDF space."""
    return H - (OY + row * CELL)


def width(style, s):
    f, size, _ = STYLE[style]
    return pdfmetrics.stringWidth(s, f, size)


def text(c, style, x, row, s, align="left", rows=1, dest=None):
    """Place text optically centred in a band of `rows` cells starting at cell `row`."""
    f, size, col = STYLE[style]
    c.setFillColorRGB(*col)
    c.setFont(f, size)
    base = Y(row) - rows * CELL / 2 - size * CAP[f] / 2
    w = pdfmetrics.stringWidth(s, f, size)
    x0 = {"left": x, "right": x - w, "center": x - w / 2}[align]
    c.drawString(x0, base, s)
    if dest:
        tap(c, x0, x0 + w, row, rows, dest)
    return x0 + w


def tap(c, x0, x1, row, rows, dest):
    """Tap area: full cell height, at least two cells wide."""
    pad = max(16, (2 * CELL - (x1 - x0)) / 2)
    if dest in RENDERED:
        c.linkAbsolute("", dest, (x0 - pad, Y(row + rows), x1 + pad, Y(row)), thickness=0)


def rule(c, col0, row0, col1, row1, w=2, colour=RULE):
    c.setStrokeColorRGB(*colour)
    c.setLineWidth(w)
    c.line(X(col0), Y(row0), X(col1), Y(row1))


_GRID_DEFINED = set()


def grid(c):
    """The dot grid, drawn once per document as a reusable form and placed on each page."""
    if id(c) not in _GRID_DEFINED:
        c.beginForm("dotgrid")
        c.setFillColorRGB(*DOTC)
        p = c.beginPath()
        for i in range(26):
            for j in range(35):
                p.circle(X(i), Y(j), 2.2)
        c.drawPath(p, stroke=0, fill=1)
        c.endForm()
        _GRID_DEFINED.add(id(c))
    c.doForm("dotgrid")


def header(c, title, sub, current=None, extra=None):
    """Title band (cells 1-2), global nav on the title baseline, subtitle (cell 3), rule (dot row 4)."""
    text(c, "title", X(LEFT), 1, title, rows=2)
    x = X(RIGHT)
    for name, dest in reversed([("Index", "index"), ("Days", "days1"), ("Projects", "projects")]):
        cur = name == current
        f, size, colour = STYLE["meta" if cur else "label"]   # the current section is information
        c.setFillColorRGB(*colour)
        c.setFont(f, size)
        base = Y(1) - CELL - STYLE["title"][1] * CAP[STYLE["title"][0]] / 2
        w = pdfmetrics.stringWidth(name, f, size)
        c.drawString(x - w, base, name)
        if not cur:
            tap(c, x - w, x, 1, 2, dest)
        x -= w + CELL
    # subtitle: grey parts are information, ink parts are links
    x = X(LEFT)
    for i, (s, dest) in enumerate(sub):
        if i:
            x = text(c, "meta", x, 3, "  ·  ")
        x = text(c, "label" if dest else "meta", x, 3, s, dest=dest)
    if extra:
        extra(c, x)
    rule(c, LEFT, 4, RIGHT, 4, w=3, colour=ACCENT)


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from notes import NOTES
except ImportError:
    NOTES = {}


def note(key, default):
    """Page notes from notes.py, falling back to the plain default."""
    v = NOTES.get(key, default)
    return [v] if isinstance(v, str) else v


TOO_WIDE = []


def guidelines(c, lines):
    for s in lines:
        if width("note", s) > (X(RIGHT) - X(LEFT)) * (1 - NOTE_MARGIN):
            TOO_WIDE.append(s)
    for i, s in enumerate(lines):
        text(c, "note", X(LEFT), GUIDE_LAST - len(lines) + 1 + i, s)


def week_seq(d):
    """Internal week sequence: 1 = Dec 28 - Jan 3, 53 = Dec 27 - Jan 2."""
    return (d - WEEK1).days // 7 + 1


def wlabel(n):
    """The ISO week number shown on the page, matching phone and work calendars."""
    return week_start(n).isocalendar()[1]


def week_start(n):
    return WEEK1 + dt.timedelta(days=7 * (n - 1))


def rng(s):
    e = s + dt.timedelta(days=6)
    if s.month == e.month:
        return f"{s:%b} {s.day} – {e.day}"
    return f"{s:%b} {s.day} – {e:%b} {e.day}"


def ordinal(d):
    return f"{d}" + ("th" if 11 <= d % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(d % 10, "th"))


def month_of_week(n):
    return max(week_start(n), dt.date(2027, 1, 1)).month


# ---------------------------------------------------------------- pages
def page_index(c):
    c.bookmarkPage("index"); grid(c)
    header(c, "Months & Weeks", [("2027", None), ("Future Log", "fl1")], current="Index")
    cols = [LEFT + 7 * k for k in range(3)]       # Jan-Apr, May-Aug, Sep-Dec
    text(c, "heading", X(LEFT), BODY_TOP, "Months")
    for m in range(12):
        col, r = cols[m // 4], BODY_TOP + 1 + m % 4
        text(c, "label", X(col), r, MONTHS[m], dest=f"m{m + 1}")
    text(c, "heading", X(LEFT), BODY_TOP + 6, "Weeks")
    rows = [BODY_TOP + 7] * 3
    for n in range(1, 54):
        q = (month_of_week(n) - 1) // 4
        r = rows[q]; rows[q] += 1
        text(c, "meta", X(cols[q]), r, str(wlabel(n)))
        end = text(c, "label", X(cols[q] + 1), r, rng(week_start(n)))
        tap(c, X(cols[q]), end, r, 1, f"w{n}p")
    c.showPage()


def page_days(c, half):
    c.bookmarkPage(f"days{half}"); grid(c)
    a, b = ("January – June", "days1"), ("July – December", "days2")
    sub = [(a[0], None), b] if half == 1 else [a, (b[0], None)]
    header(c, "Days", sub, current="Days")
    for k in range(6):
        m = (half - 1) * 6 + k + 1
        col = LEFT if k < 3 else LEFT + 13
        r0 = BODY_TOP + (k % 3) * 9
        text(c, "heading", X(col), r0, MONTHS[m - 1])
        for i, d in enumerate("MTWTFSS"):
            text(c, "note", X(col + 1 + i) + CELL / 2, r0 + 1, d, "center")
        day = dt.date(2027, m, 1)
        r = r0 + 2
        while day.month == m:
            if day.weekday() == 0 or day.day == 1:
                wn = week_seq(day)
                text(c, "note", X(col) + CELL / 2, r, str(wlabel(wn)), "center", dest=f"w{wn}p")
            text(c, "label", X(col + 1 + day.weekday()) + CELL / 2, r, str(day.day), "center",
                 dest="d" + day.isoformat())
            if day.weekday() == 6:
                r += 1
            day += dt.timedelta(days=1)
    c.showPage()


FUTURE_PARTS = [("January – June", "fl1"), ("July – December", "fl2"), ("2028 and later", "fl3")]


def page_future(c, part):
    """Future Log: a place for plans that belong to a later month or a later year."""
    c.bookmarkPage(f"fl{part}"); grid(c)
    sub = [(name, None if k + 1 == part else dest) for k, (name, dest) in enumerate(FUTURE_PARTS)]
    header(c, "Future Log", sub)
    if part < 3:
        for k in range(6):
            m = (part - 1) * 6 + k + 1
            col = LEFT if k < 3 else LEFT + 11
            text(c, "heading", X(col), BODY_TOP + (k % 3) * 9, MONTHS[m - 1])
    else:
        text(c, "heading", X(LEFT), BODY_TOP, "2028")
        text(c, "heading", X(LEFT), BODY_TOP + 13, "Someday")
    guidelines(c, note(("future", part), []))
    c.showPage()


def page_month(c, m):
    """Monthly Log: the month as a calendar, with three goals below it."""
    c.bookmarkPage(f"m{m}"); grid(c)
    weeks = [n for n in range(1, 54)
             if any((week_start(n) + dt.timedelta(days=k)).month == m and
                    (week_start(n) + dt.timedelta(days=k)).year == 2027 for k in range(7))]
    header(c, MONTHS[m - 1], [("2027", None), ("Weeks", None)])
    x = X(LEFT) + width("meta", "2027  ·  Weeks") + CELL / 2
    for n in weeks:
        e = text(c, "label", x, 3, str(wlabel(n)), dest=f"w{n}p")
        x = e + CELL * 0.75
    x = text(c, "meta", x - CELL * 0.75, 3, "  ·  ")
    text(c, "label", x, 3, "Future Log", dest="fl1" if m <= 6 else "fl2")
    # A calendar: seven day columns of three cells, Monday to Sunday, and one row of boxes per week.
    for d, initial in enumerate("MTWTFSS"):
        text(c, "note", X(LEFT + 3 * d) + CELL / 2, BODY_TOP, initial, "center")
    for k, n in enumerate(weeks):                 # the rows are the weeks of the subtitle, in order
        r = BODY_TOP + 1 + 3 * k
        rule(c, LEFT, r, RIGHT, r)
        for d in range(7):
            date = week_start(n) + dt.timedelta(days=d)
            if date.month == m and date.year == 2027:   # boxes outside the month stay empty
                text(c, "label", X(LEFT + 3 * d) + CELL / 2, r, str(date.day), "center",
                     dest="d" + date.isoformat())
    rule(c, LEFT, BODY_TOP + 1 + 3 * len(weeks), RIGHT, BODY_TOP + 1 + 3 * len(weeks))
    g = 26                                         # Goals sits on the same row in every month
    text(c, "heading", X(LEFT), g, "Goals")
    for i in range(3):                             # three goals side by side, seven cells each
        text(c, "meta", X(LEFT + 7 * i) + CELL / 2, g + 1, str(i + 1), "center")
    guidelines(c, note(("month", m), ["Log events and deadlines under their date. Keep each entry short.",
                   "Write up to three goals for the month. Check them in each weekly reflection."]))
    c.showPage()


def page_week(c, n, kind):
    c.bookmarkPage(f"w{n}{kind}"); grid(c)
    m = month_of_week(n)
    other = ("Reflection", f"w{n}r") if kind == "p" else ("Action Plan", f"w{n}p")
    header(c, f"Week {wlabel(n)} {'Action Plan' if kind == 'p' else 'Reflection'}",
           [(rng(week_start(n)), None), (MONTHS[m - 1], f"m{m}"), other])
    guidelines(c, note(("plan" if kind == "p" else "refl", n),
                       ["Write the work you can do this week. Mark up to three priorities."]
                       if kind == "p" else
                       ["What helped this week? What got in the way?",
                        "Carry the unfinished tasks still worth doing into next week's plan."]))
    c.showPage()


def page_day(c, date):
    c.bookmarkPage("d" + date.isoformat()); grid(c)
    wn, m = week_seq(date), date.month
    header(c, f"{MONTHS[m - 1]} {ordinal(date.day)}",
           [(f"{date:%A}", None), (f"Week {wlabel(wn)}", f"w{wn}p"), (MONTHS[m - 1], f"m{m}")])
    c.setStrokeColorRGB(*INK); c.setLineWidth(2.5)
    for start in (RIGHT - 9, RIGHT - 4):
        for k in range(4):
            c.circle(X(start + k) + CELL / 2, Y(3) - CELL / 2, CELL * 0.33, stroke=1, fill=0)
    guidelines(c, note(("day", date.isoformat()), []))
    c.showPage()


def page_projects(c, n):
    c.bookmarkPage("projects"); grid(c)
    header(c, "Projects", [(f"{n} boards", None)], current="Projects")
    for i in range(n):
        r = BODY_TOP + 2 * i
        text(c, "label", X(LEFT) + CELL / 2, r + 1, str(i + 1), "center", dest=f"p{i + 1}b")
        rule(c, LEFT + 1, r + 2, RIGHT, r + 2)
    guidelines(c, note(("projects",), ["Write a project name on a line. Tap its number to open the board."]))
    c.showPage()


NOTES_PAGES = 3
BOARD = [("Backlog", 5), ("Next", 5), ("Doing", 5), ("Done", 5)]   # name, width in cells


def page_board(c, p):
    c.bookmarkPage(f"p{p}b"); grid(c)
    header(c, f"Project {p}", [("Board", None), ("Notes", f"p{p}n1")])
    col = LEFT
    for k, (name, w) in enumerate(BOARD):
        text(c, "heading", X(col) + w * CELL / 2, BODY_TOP, name, "center")
        if k:
            rule(c, col, BODY_TOP, col, GUIDE_LAST - 2)
        col += w
    rule(c, LEFT, BODY_TOP + 1, col, BODY_TOP + 1)
    guidelines(c, note(("board", p), ["Collect tasks in Backlog. Pull the ones to do soon into Next.",
                                       "Move tasks right with the lasso tool. Keep three tasks or fewer in Doing."]))
    c.showPage()


def page_notes(c, p, i):
    c.bookmarkPage(f"p{p}n{i}"); grid(c)
    header(c, f"Project {p}", [(f"Notes {i} of {NOTES_PAGES}", None), ("Board", f"p{p}b")])
    c.showPage()


def main(out):
    """The whole 2027 journal, every page linked."""
    seqs = range(1, 54)
    days = [dt.date(2027, 1, 1) + dt.timedelta(days=i) for i in range(365)]
    RENDERED.update(["index", "days1", "days2", "fl1", "fl2", "fl3", "projects"])
    RENDERED.update(f"m{m}" for m in range(1, 13))
    RENDERED.update(f"w{n}{k}" for n in seqs for k in "pr")
    RENDERED.update("d" + d.isoformat() for d in days)
    RENDERED.update(f"p{p}b" for p in range(1, 13))
    RENDERED.update(f"p{p}n{i}" for p in range(1, 13) for i in range(1, NOTES_PAGES + 1))
    c = canvas.Canvas(out, pagesize=(W, H), initialFontName="Regular")
    c.setTitle("2027 bullet journal")
    page_index(c)
    page_days(c, 1); page_days(c, 2)
    for part in (1, 2, 3):
        page_future(c, part)
    for m in range(1, 13):
        page_month(c, m)
    for n in seqs:
        page_week(c, n, "p"); page_week(c, n, "r")
    for d in days:
        page_day(c, d)
    page_projects(c, 12)
    for p in range(1, 13):
        page_board(c, p)
        for i in range(1, NOTES_PAGES + 1):
            page_notes(c, p, i)
    c.save()


def sample(out):
    """A spread of pages for reviewing the page notes."""
    RENDERED.update(["projects", "m3", "m10", "m11", "m12", "w13p", "w44r", "w52p", "w52r",
                     "d2027-03-27", "d2027-08-13", "d2027-10-14", "d2027-12-25", "p2b"])
    c = canvas.Canvas(out, pagesize=(W, H), initialFontName="Regular")
    c.setTitle("2027 bullet journal - page notes sample")
    page_month(c, 3); page_month(c, 10); page_month(c, 11); page_month(c, 12)
    page_week(c, 13, "p"); page_week(c, 44, "r"); page_week(c, 52, "p"); page_week(c, 52, "r")
    for d in ("2027-03-27", "2027-08-13", "2027-10-14", "2027-12-25"):
        page_day(c, dt.date.fromisoformat(d))
    page_projects(c, 12); page_board(c, 2)
    c.save()


if __name__ == "__main__":
    (sample if "--notes-sample" in sys.argv else main)(sys.argv[1])
    if TOO_WIDE:
        print("Notes wider than the content area less its margin:", *TOO_WIDE, sep="\n  ", file=sys.stderr)
