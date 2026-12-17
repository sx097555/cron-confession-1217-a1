import os

# Cron confession: monthly schedule, every-minute execution, zero remorse.
ENTRY = "In my defense, '0 0 1 * *' monthly and '* * * * *' every minute look identical squinting — I ran 43,200 times before anyone squinted back."

assert 1 <= len(ENTRY) <= 140, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(f"{len(ENTRY)} chars: {ENTRY}")
