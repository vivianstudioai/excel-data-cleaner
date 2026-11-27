#!/usr/bin/env python3
"""Clean a messy customer CSV: trim, fix case, normalise phones/dates/amounts,
drop duplicates, flag missing emails, and write an Excel file plus a change report.
Usage: python clean_data.py messy_customers.csv cleaned.xlsx
"""
import sys, re
import pandas as pd

def phone(v):
    d = re.sub(r"\D", "", str(v))
    if d.startswith("20"): d = d[2:]
    if not d.startswith("0"): d = "0" + d
    return d if len(d) == 11 else None

def amount(v):
    s = re.sub(r"[^0-9.,]", "", str(v))
    if not s: return None
    if "," in s and "." not in s: s = s.replace(",", "")
    return float(s.replace(",", ""))

def date(v):
    s = str(v)
    for fmt in ("%d/%m/%Y", "%Y-%m-%d", "%d-%m-%y"):
        try: return pd.to_datetime(s, format=fmt).date()
        except ValueError: pass
    return None

def main(src, dst):
    df = pd.read_csv(src, dtype=str).fillna("")
    n0, log = len(df), {}
    df["name"] = df["name"].str.strip().str.title()
    df["email"] = df["email"].str.strip().str.lower()
    df["city"] = df["city"].str.strip().str.title().replace({"Alex": "Alexandria"})
    df["phone"] = df["phone"].map(phone)
    df["order_date"] = df["order_date"].map(date)
    df["amount"] = df["amount"].map(amount)
    log["rows in"] = n0
    df = df.drop_duplicates("id", keep="first")
    log["duplicate ids removed"] = n0 - len(df)
    log["missing email (flagged)"] = int((df["email"] == "").sum())
    log["missing amount (flagged)"] = int(df["amount"].isna().sum())
    log["invalid phone (flagged)"] = int(df["phone"].isna().sum())
    df["needs_review"] = (df["email"] == "") | df["amount"].isna() | df["phone"].isna()
    log["rows out"] = len(df)
    with pd.ExcelWriter(dst, engine="openpyxl") as xw:
        df.to_excel(xw, sheet_name="cleaned", index=False)
        pd.DataFrame(list(log.items()), columns=["check", "count"]).to_excel(xw, sheet_name="report", index=False)
        ws = xw.sheets["cleaned"]; ws.freeze_panes = "A2"
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = max(len(str(c.value or "")) for c in col) + 3
    for k, v in log.items(): print(f"{k:28} {v}")
    print("saved", dst)

if __name__ == "__main__":
    main(*sys.argv[1:3])
