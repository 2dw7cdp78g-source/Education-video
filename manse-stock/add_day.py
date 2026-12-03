"""Put one day's sales and purchases into the MANSE shop workbook.

Usage: python3 add_day.py WORKBOOK.xlsx day.json

day.json:
{
  "date": "2026-12-02",
  "sales": {"Bulgogi(Chicken/Pork)": 2, "Kimbap": 1},        # dishes sold (others become 0)
  "buys":  [["Makro", 595, 1], ["Ice", 40, 1]],               # [description, price, qty]
  "replace_buys": true                                        # overwrite that day's buy rows (default true)
}

Layout of each month sheet (e.g. "Dec.2026"): blocks of 19 rows per day:
  label row (col A "1.12.2026(Tue)"), 16 item rows (B name, C price, D qty, E =C*D;
  F buy description, G price, H qty, I =G*H), a blank row, then the total row (E/I sums, K net).
The month total row at the bottom sums every block. Formulas are never touched.
"""
import datetime as dt
import json
import re
import shutil
import sys
from pathlib import Path

from openpyxl import load_workbook

MONTH = {1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun", 7: "Jul", 8: "Aug",
         9: "Sept", 10: "Oct", 11: "Nov", 12: "Dec"}
LABEL = re.compile(r"^\s*(\d{1,2})\.(\d{1,2})\.(\d{4})")


def label(d):
    return f"{d.day}.{d.month}.{d.year}({d.strftime('%a')})"


def norm(s):
    return re.sub(r"[^a-z0-9]", "", str(s).lower())


def blocks(ws):
    """[(label_row, first_item_row, last_item_row, total_row)] found from the =SUM(E..:E..) totals."""
    out = []
    for r in range(1, ws.max_row + 1):
        v = ws.cell(r, 5).value
        m = re.fullmatch(r"=SUM\(E(\d+):E(\d+)\)", str(v or ""))
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            out.append((a - 1, a, b, r))
    return out


def find_block(ws, d):
    bl = blocks(ws)
    for blk in bl:
        m = LABEL.match(str(ws.cell(blk[0], 1).value or ""))
        if m and (int(m.group(1)), int(m.group(2)), int(m.group(3))) == (d.day, d.month, d.year):
            return blk, False
    # first block that is still unused: label isn't a date of this month and has no sales yet
    for blk in bl:
        m = LABEL.match(str(ws.cell(blk[0], 1).value or ""))
        this_month = m and int(m.group(2)) == d.month and int(m.group(3)) == d.year
        sold = any(ws.cell(r, 4).value not in (None, 0) for r in range(blk[1], blk[2] + 1))
        bought = any(ws.cell(r, 7).value not in (None, 0) for r in range(blk[1], blk[2] + 1))
        if not this_month and not sold and not bought:
            return blk, True
    raise SystemExit(f"No free day block left in {ws.title}")


def main(path, day_json):
    day = json.loads(Path(day_json).read_text())
    d = dt.date.fromisoformat(day["date"])
    backup = Path(path).parent / "backups"
    backup.mkdir(exist_ok=True)
    shutil.copy(path, backup / f"before-{d.isoformat()}-{dt.datetime.now():%H%M%S}.xlsx")

    wb = load_workbook(path)
    name = f"{MONTH[d.month]}.{d.year}"
    if name not in wb.sheetnames:
        raise SystemExit(f"Sheet {name} not found; sheets: {wb.sheetnames}")
    ws = wb[name]
    (lab, a, b, tot), new = find_block(ws, d)
    ws.cell(lab, 1).value = label(d)

    if "sales" in day:
        names = {norm(ws.cell(r, 2).value): r for r in range(a, b + 1) if ws.cell(r, 2).value}
        rows = {}
        for item, qty in day["sales"].items():
            r = names.get(norm(item))
            if r is None:
                raise SystemExit(f"Unknown dish '{item}'. Dishes: {[ws.cell(x, 2).value for x in range(a, b + 1)]}")
            rows[r] = qty
        for r in range(a, b + 1):
            if ws.cell(r, 2).value:
                ws.cell(r, 4).value = rows.get(r, 0)

    if "buys" in day:
        buys = day["buys"]
        free = list(range(a, b + 1))
        if not day.get("replace_buys", True):
            free = [r for r in free if not ws.cell(r, 6).value and not ws.cell(r, 7).value]
        else:
            for r in free:
                ws.cell(r, 6).value = None
                ws.cell(r, 7).value = None
                ws.cell(r, 8).value = 1
        if len(buys) > len(free):
            raise SystemExit(f"{len(buys)} purchases but only {len(free)} rows free on {label(d)}")
        for r, (desc, price, qty) in zip(free, buys):
            ws.cell(r, 6).value = desc
            ws.cell(r, 7).value = price
            ws.cell(r, 8).value = qty
    wb.save(path)
    print(f"{label(d)} -> {name} rows {lab}-{tot}{' (new block)' if new else ''}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
