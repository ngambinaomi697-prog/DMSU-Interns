# Exercise 3: Tidying up a name
# =============================
#
# Someone typed a patient's details into the system a bit carelessly.
# Don't change these three lines:

first_name = "chikondi"
last_name = "BANDA"
district = "Blantyre"

# YOUR TASK
# ---------
# Using the three variables above, make the program print exactly this.
# Capitals matter in this exercise!
#
#     Full name: Chikondi Banda
#     Initials: C.B.
#     Chikondi Banda lives in Blantyre.
#     Letters in first name: 8
#
# Don't type "Chikondi Banda" or "C.B." yourself. Let Python fix the
# capitals for you. These will help (they're all explained in the guide):
#
#     .title()     "banda".title()  gives  "Banda"
#     .upper()     "c".upper()      gives  "C"
#     [0]          "chikondi"[0]    gives  "c"   (the first letter)
#     len()        len("chikondi")  gives  8
#     f-strings    f"Hello {first_name}"  gives  "Hello chikondi"
#
# TEST YOURSELF (not checked): when it works, change first_name to "thoko"
# and run it again. Did every line update by itself? Then change it back
# to "chikondi" before you run check.py.
#
# HOW TO RUN AND CHECK IT
# -----------------------
#     python ex03_text.py
#     python check.py 3
#
# Stuck? Look at HINTS.md, then ask your partner.

# Your code below
