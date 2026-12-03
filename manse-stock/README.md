# MANSE shop daily sales & purchases

The workbook itself is **not** stored in git: this repository is public, so the shop's finances must stay off GitHub. The owner keeps the latest copy, which is sent back after every update. If a new session starts, ask them to upload it again.

Daily routine:
1. Turn the owner's message into a `day.json` (see `add_day.py` for the format). Dish names must match column B of the month sheet.
2. Run `python3 add_day.py MANSE-shop.xlsx day.json`. It backs up the file first, fills that day's block (or the next unused block, relabelled with the date), sets unsold dishes to 0, and writes purchases into F/G/H. Formulas are never changed.
3. Recalculate with the xlsx skill's `recalc.py`, read the day's total, purchases and net back, and send the file to the owner.
