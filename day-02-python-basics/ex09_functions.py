# Exercise 9: BMI calculator
# ==========================
#
# Body Mass Index (BMI) is a number health workers use to check whether
# someone's weight is healthy for their height:
#
#     BMI = weight in kilograms / (height in metres * height in metres)
#
# YOUR TASK
# ---------
# Finish the three functions below. Each one must RETURN its answer, not
# print it. Replace the word pass with your own code.
#
# HOW TO RUN AND CHECK IT
# -----------------------
#     python ex09_functions.py   runs the "try it out" lines at the bottom
#     python check.py 9          calls your functions with lots of values
#
# Stuck? Look at HINTS.md, then ask your partner.


def bmi(weight_kg, height_m):
    # Work out the BMI and return it, rounded to 1 decimal place.
    # For example, bmi(70, 1.75) should return 22.9
    pass


def bmi_category(bmi_value):
    # Return one of these four words, depending on bmi_value:
    #
    #     below 18.5                   ->  "Underweight"
    #     18.5 or more, but below 25   ->  "Healthy"
    #     25 or more, but below 30     ->  "Overweight"
    #     30 or more                   ->  "Obese"
    #
    # For example, bmi_category(22.9) should return "Healthy"
    pass


def report(name, weight_kg, height_m):
    # Use your two functions above to build a sentence, and return it.
    # For example, report("Thoko", 70, 1.75) should return
    #     "Thoko: BMI 22.9 (Healthy)"
    pass


# Try your functions out here. You can change or add lines below as much
# as you like. check.py doesn't look at them.
print(bmi(70, 1.75))
print(bmi_category(22.9))
print(report("Thoko", 70, 1.75))
