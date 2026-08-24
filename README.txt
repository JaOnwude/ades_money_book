Chairman Ade's Money Book
=========================

This is a simple program to keep records of estate members and their monthly dues.

HOW TO START
------------
1. Open a terminal in this folder.
2. Run:  python main.py

FILES INSIDE CONTRIBUTION_BOOK
------------------------------------
storage.py: This communicates or talks to the permanent files (members.txt, payments.txt)
operations.py: This does the real work (add member, record payment, and so on)
diary.py: This writes a permanent diary of every important action

DATA FILES (inside the data/ folder)
------------------------------------
members.txt: This is the list of all members
payments.txt: This is for every payment that has ever been recorded
diary.txt: This is the permanent diary that always grows and never shrinks

The program is designed in such a way that that:
- Closing it and opening it again keeps all data
- The first time it runs it starts with empty records
- If someone damages the data files it still runs and tells you politely