import os
from datetime import datetime
import shutil

from . import storage          
from .diary import write_diary


def add_member(name):
    name = name.strip()
    if not name:
        print("Name cannot be empty.")
        return

    members = storage.load_members()
    if name in members:
        print(f"{name} is already a member.")
        return

    members.append(name)
    storage.save_members(members)
    write_diary(f"New member added: {name}")
    print(f"{name} has been added successfully.")

def record_payment(name, amount, month):
    name = name.strip()
    month = month.strip()

    members = storage.load_members()
    if name not in members:
        print(f"{name} is not a registered member.")
        return

    try:
        amount = float(amount)
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Amount must be a number.")
        return

    payments = storage.load_payments()
    payments.append({
        "name": name,
        "amount": str(amount),
        "month": month
    })
    storage.save_payments(payments)
    write_diary(f"Payment recorded: {name} paid {amount} for {month}")
    print("Payment recorded successfully.")

def show_paid_and_owing(month):
    month = month.strip()
    members = storage.load_members()
    payments = storage.load_payments()

    paid = set()
    for p in payments:
        if p["month"].lower() == month.lower():
            paid.add(p["name"])

    print(f"\n--- Status for {month} ---")
    print("PAID:")
    for name in members:
        if name in paid:
            print(f"  ✓ {name}")

    print("\nSTILL OWING:")
    anyone_owing = False
    for name in members:
        if name not in paid:
            print(f"  ✗ {name}")
            anyone_owing = True
    if not anyone_owing:
        print("  (nobody)")

def view_member_history(name):
    name = name.strip()
    members = storage.load_members()
    if name not in members:
        print(f"{name} is not a registered member.")
        return

    payments = storage.load_payments()
    found = False
    print(f"\n--- Payment history for {name} ---")
    for p in payments:
        if p["name"] == name:
            print(f"  {p['month']}: {p['amount']}")
            found = True
    if not found:
        print("  No payments yet.")

# ---------- Bonus features ----------
def make_backup():

    date_str = datetime.now().strftime("%Y-%m-%d_%H-%M")
    backup_folder = os.path.join("data", f"backup_{date_str}")
    os.makedirs(backup_folder, exist_ok=True)

    for filename in ["members.txt", "payments.txt", "diary.txt"]:
        src = os.path.join("data", filename)
        if os.path.exists(src):
            shutil.copy(src, os.path.join(backup_folder, filename))

    write_diary(f"Backup created in {backup_folder}")
    print(f"Backup saved in {backup_folder}")

def import_new_members(filename="new_members.txt"):
    if not os.path.exists(filename):
        print(f"File {filename} not found.")
        return

    members = storage.load_members()
    added = 0

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            name = line.strip()
            # Skip empty lines and obvious nonsense
            if not name or len(name) < 2:
                continue
            if name in members:
                continue
            members.append(name)
            write_diary(f"Member imported from file: {name}")
            added += 1

    storage.save_members(members)
    print(f"{added} new member(s) imported.")