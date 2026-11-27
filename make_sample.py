"""Creates a synthetic messy customer list (fake names, for demo only)."""
import random, csv
random.seed(7)
first = ["ahmed","SARA","Mona","omar ","Youssef","LAYLA","hany","Nour","khaled","Dina"]
last = ["hassan","Ali ","IBRAHIM","Mostafa","samir","Fathy","adel","Nasser"]
cities = ["cairo","CAIRO ","Giza","alexandria","Alex","giza","Cairo"]
rows = []
for i in range(1, 121):
    f, l = random.choice(first), random.choice(last)
    d, m = random.randint(1, 28), random.randint(1, 12)
    date = random.choice([f"{d:02d}/{m:02d}/2026", f"2026-{m:02d}-{d:02d}", f"{d}-{m}-26"])
    ph = "".join(random.choice("0123456789") for _ in range(8))
    phone = random.choice([f"010{ph}", f"+2010{ph}", f"010 {ph[:4]} {ph[4:]}", f"0111{ph[:7]}"])
    amt = random.choice([f"{random.randint(100,9000)}", f"EGP {random.randint(100,9000)}.50", f"{random.randint(1,9)},{random.randint(100,999)}", ""])
    rows.append([1000 + (i if i % 15 else i - 1), f" {f} {l} ", f"{f.strip().lower()}{i}@Example.com " if i % 9 else "", phone, random.choice(cities), date, amt])
with open("messy_customers.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["id","name","email","phone","city","order_date","amount"]); w.writerows(rows)
print("wrote messy_customers.csv", len(rows), "rows")
