# Challenge: Patient register (not checked)
# =========================================
#
# Only start this once exercises 1 to 9 pass, and you've checked whether
# anyone near you needs help. There's no check.py test for it, so there's
# no single right answer. Show it to your partner when it works!
#
# YOUR TASK
# ---------
# Build a small program that keeps a list of patients while it's running.
# It shows a menu again and again, until the user chooses to quit:
#
#     1. Add a patient
#     2. List patients
#     3. Show patients with a fever
#     4. Quit
#     Choose an option: 1
#     Name? Thoko
#     Temperature? 38.2
#     Added Thoko.
#
#     1. Add a patient
#     2. List patients
#     3. Show patients with a fever
#     4. Quit
#     Choose an option: 3
#     Thoko: 38.2
#
#     ...and so on, until they choose 4.
#
# IDEAS TO GET YOU STARTED
# ------------------------
# - A while loop that keeps going until the user picks 4 (exercise 8).
# - Two lists, names and temperatures. Use .append() to add to both, so
#   that names[0] goes with temperatures[0], names[1] with temperatures[1],
#   and so on (exercise 7).
# - if / elif / else to decide what to do for each menu option (exercise 5).
# - A for loop to show the patients. range(len(names)) gives you the
#   positions 0, 1, 2, ... so you can look in both lists at once.
#
# EVEN MORE IDEAS, if you get that far
# ------------------------------------
# - Show how many patients there are, and their average temperature.
# - Put the fever check in a function, like you did in exercise 9.
# - What happens if someone types "abc" as a temperature? The program
#   crashes. Search the web for "python try except" to find out how to stop
#   that from happening.

# Your code below
