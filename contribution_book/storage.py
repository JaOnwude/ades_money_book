import os

MEMBERS_FILE = os.path.join("data", "members.txt")
PAYMENTS_FILE = os.path.join("data", "payments.txt")

def _ensure_data_folder():
    os.makedirs("data", exist_ok=True)

def load_members():
    """
    Load all members.
    If the file does not exist, start with empty list (first-day test).
    If the file contains rubbish, skip bad lines and tell the user politely.
    """
    _ensure_data_folder()
    members = []

    if not os.path.exists(MEMBERS_FILE):
        # For the first time ever, create empty file
        with open(MEMBERS_FILE, "w", encoding="utf-8") as f:
            pass
        return members

    try:
        with open(MEMBERS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                name = line.strip()
                if name:                     # ignore empty lines if found
                    members.append(name)
    except Exception:
        print("Something is wrong with the members file. Starting with an empty list.")
        members = []

    return members

def save_members(members):
    """Write the whole list of members back to the file."""
    _ensure_data_folder()
    with open(MEMBERS_FILE, "w", encoding="utf-8") as f:
        for name in members:
            f.write(name + "\n")

def load_payments():
    """
    Load all payments.
    Each payment is stored as: name|amount|month
    Example line: James|7000|January 2026
    """
    _ensure_data_folder()
    payments = []

    if not os.path.exists(PAYMENTS_FILE):
        with open(PAYMENTS_FILE, "w", encoding="utf-8") as f:
            pass
        return payments

    try:
        with open(PAYMENTS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) == 3:
                    name, amount, month = parts
                    payments.append({
                        "name": name,
                        "amount": amount,
                        "month": month
                    })
                # if a line is rubbish, I simply skip it here
    except Exception:
        print("Something is wrong with the payments file. Starting with an empty list.")
        payments = []

    return payments

def save_payments(payments):
    """Write all payments back to the file."""
    _ensure_data_folder()
    with open(PAYMENTS_FILE, "w", encoding="utf-8") as f:
        for p in payments:
            line = f"{p['name']}|{p['amount']}|{p['month']}\n"
            f.write(line)