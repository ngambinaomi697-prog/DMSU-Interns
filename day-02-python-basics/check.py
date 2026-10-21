"""Checks your Day 2 exercises and tells you what to fix.

Run it from inside the day-02-python-basics folder:

    python check.py       checks every exercise and shows a summary
    python check.py 4     checks exercise 4 only and explains any problems

You don't need to change anything in this file. You're welcome to read it,
but it uses lots of things we haven't covered yet, so don't worry if it
looks complicated.
"""

import difflib
import json
import os
import subprocess
import sys
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
TIME_LIMIT = 5  # seconds a program may run before we decide it's stuck
MAX_LINES_SHOWN = 30


# --- Building blocks for describing what each exercise should do -----------

def line(text, hint="", case=False):
    """The program must print this exact line. Capitals only matter if case=True."""
    return {"kind": "line", "text": text, "hint": hint, "case": case}


def starts(text, hint=""):
    """The program must print a line that starts with this text."""
    return {"kind": "starts", "text": text, "hint": hint, "case": False}


def never(text, hint=""):
    """The program must NOT print a line that starts with this text."""
    return {"kind": "never", "text": text, "hint": hint, "case": False}


def run(answers, expect):
    """Run the program, typing these answers each time it calls input()."""
    return {"answers": answers, "expect": expect}


def call(expression, expected, hint=""):
    """Call one of the program's functions and check what it returns."""
    return {"expression": expression, "expected": expected, "hint": hint}


SPACES_TIP = (
    "Look closely at the spaces and punctuation. print(\"a\", \"b\") puts a "
    "space between the parts, which is why an f-string is easier here."
)
ONE_RESULT_TIP = (
    "Only one result should be printed. Use if / elif / else so that only "
    "one of the branches runs."
)


def temperature(reading, result, hint=""):
    others = [r for r in ("Result: Fever", "Result: Normal", "Result: Too low") if r != result]
    return run([reading], [line(result, hint)] + [never(o, ONE_RESULT_TIP) for o in others])


EXERCISES = {
    1: {
        "file": "ex01_hello.py",
        "runs": [
            run([], [
                line("Hello, MLW!"),
                starts("My name is ", "Add a line that starts with: My name is"),
                line("I am learning Python.", "Check the spelling, and the full stop at the end."),
            ]),
        ],
    },
    2: {
        "file": "ex02_numbers.py",
        "runs": [
            run([], [
                line("Total patients: 162",
                     "Add all three days together: monday + tuesday + wednesday."),
                line("Average per day: 54.0",
                     "Divide the total by 3 using / (one slash). One slash always "
                     "gives a number with a decimal point, like 54.0."),
            ]),
        ],
    },
    3: {
        "file": "ex03_text.py",
        "runs": [
            run([], [
                line("Full name: Chikondi Banda",
                     "first_name.title() turns chikondi into Chikondi. The same "
                     "trick works on last_name.", case=True),
                line("Initials: C.B.",
                     "first_name[0] is the first letter. .upper() makes it a capital. "
                     "Don't forget the full stops.", case=True),
                line("Chikondi Banda lives in Blantyre.",
                     "An f-string makes this easy, for example "
                     "f\"{something} lives in {district}.\"", case=True),
                line("Letters in first name: 8",
                     "len(first_name) counts the letters.", case=True),
            ]),
        ],
    },
    4: {
        "file": "ex04_input.py",
        "runs": [
            run(["Thoko", "2001"], [line("Hello Thoko! You turn 25 this year.", SPACES_TIP)]),
            run(["Kondwani", "1990"], [line("Hello Kondwani! You turn 36 this year.", SPACES_TIP)]),
        ],
    },
    5: {
        "file": "ex05_if.py",
        "runs": [
            temperature("38.2", "Result: Fever"),
            temperature("36.6", "Result: Normal"),
            temperature("34.1", "Result: Too low"),
            temperature("37.5", "Result: Fever",
                        "37.5 counts as a fever. Are you using >= (greater than "
                        "or equal to) rather than > ?"),
            temperature("35.0", "Result: Normal",
                        "35.0 counts as Normal. Are you using >= in your elif?"),
        ],
    },
    6: {
        "file": "ex06_loops.py",
        "runs": [
            run(["7"], [
                line("7 x 1 = 7",
                     "Start the loop at 1, and use int() rather than float() so "
                     "you get 7, not 7.0."),
                line("7 x 5 = 35"),
                line("7 x 10 = 70",
                     "range(1, 10) stops at 9. What should the second number be "
                     "so that it reaches 10?"),
                never("7 x 0 =", "Start counting at 1, not 0: range(1, ...)."),
                never("7 x 11 =", "Stop at 10."),
                never("Total: 7",
                      "Print the total once, after the loop has finished. The "
                      "print() for the total shouldn't be indented."),
                line("Total: 385",
                     "Make total = 0 before the loop, add each answer to it "
                     "inside the loop, and print it after the loop."),
            ]),
            run(["12"], [line("12 x 10 = 120"), line("Total: 660")]),
        ],
    },
    7: {
        "file": "ex07_lists.py",
        "runs": [
            run([], [
                line("Readings: 9",
                     "There should be 9 readings after you add 36.4 with "
                     "temperatures.append(36.4)."),
                line("Highest: 39.0", "max(temperatures) gives the highest reading."),
                line("Lowest: 35.8", "min(temperatures) gives the lowest reading."),
                line("Average: 37.4",
                     "Average = sum(temperatures) / len(temperatures), then "
                     "round(average, 1). If you get 37.5, check that you "
                     "appended 36.4 first."),
                line("Fevers: 4",
                     "Start a counter at 0, loop over the list, and add 1 for "
                     "every reading of 37.5 or higher (>=)."),
            ]),
        ],
    },
    8: {
        "file": "ex08_while.py",
        "runs": [
            run(["hello", "1234", "mlw2026"], [
                line("Wrong password, try again."),
                line("Welcome! Tries: 3",
                     "Count every try, including the last one that was right."),
            ]),
            run(["mlw2026"], [
                line("Welcome! Tries: 1"),
                never("Wrong password",
                      "When the first try is right, there shouldn't be any "
                      "'Wrong password' message."),
            ]),
        ],
    },
    9: {
        "file": "ex09_functions.py",
        "calls": [
            call("bmi(70, 1.75)", 22.9),
            call("bmi(50, 1.70)", 17.3),
            call("bmi(95, 1.80)", 29.3),
            call("bmi_category(17.3)", "Underweight"),
            call("bmi_category(22.9)", "Healthy"),
            call("bmi_category(18.5)", "Healthy", "18.5 itself counts as Healthy."),
            call("bmi_category(25)", "Overweight", "25 itself counts as Overweight."),
            call("bmi_category(29.9)", "Overweight"),
            call("bmi_category(30)", "Obese", "30 itself counts as Obese."),
            call("report('Thoko', 70, 1.75)", "Thoko: BMI 22.9 (Healthy)",
                 "Call bmi() and bmi_category() inside report(), and build the "
                 "sentence with an f-string."),
            call("report('Kondwani', 95, 1.80)", "Kondwani: BMI 29.3 (Overweight)"),
        ],
    },
}

ERROR_TIPS = {
    "SyntaxError": (
        "Python couldn't understand one of your lines. Look for a missing "
        "quote, bracket or colon (:) on the line it shows, or on the line "
        "just above it."
    ),
    "IndentationError": (
        "The spaces at the start of a line are wrong. Lines inside an if, "
        "for, while or def need 4 spaces in front of them, and lines at the "
        "same level must line up exactly."
    ),
    "TabError": (
        "The file mixes tabs and spaces at the start of lines. Delete the "
        "space in front of the line it shows and indent it again with spaces."
    ),
    "NameError": (
        "Python doesn't recognise a name. Check the spelling and capitals, "
        "make sure you create a variable before you use it, and put quotes "
        "around text."
    ),
    "TypeError": (
        "Something is the wrong type. Often it's text mixed with a number, "
        "like \"Age: \" + 25. Use an f-string, or turn text into a number "
        "with int() or float()."
    ),
    "ValueError": (
        "Often this means int() was given something that isn't a whole "
        "number, like \"38.2\". Use float() for numbers with decimals."
    ),
    "ZeroDivisionError": "Your program divided by zero somewhere.",
    "IndexError": (
        "You asked for a position in a list or in some text that doesn't "
        "exist. Remember that counting starts at 0."
    ),
    "AttributeError": (
        "You used a .something that doesn't exist for that value. Check the "
        "spelling, for example .upper() rather than .uppercase()."
    ),
}


# --- Running the exercises -------------------------------------------------

# This small program runs an exercise for us. It answers input() by "typing"
# the answers, and stops a program that prints far too much.
RUNNER = r'''
import builtins, json, runpy, sys

path, answers = sys.argv[1], json.loads(sys.argv[2])
room_left = [50000]


class Limited:
    def __init__(self, stream):
        self.stream = stream

    def write(self, text):
        room_left[0] -= len(text)
        if room_left[0] < 0:
            raise SystemExit("CHECK: TOO MUCH OUTPUT")
        return self.stream.write(text)

    def flush(self):
        self.stream.flush()


def typed_input(prompt=""):
    if not answers:
        raise EOFError("CHECK: NO MORE ANSWERS")
    answer = answers.pop(0)
    print(f"{prompt}{answer}")
    return answer


sys.stdout = Limited(sys.stdout)
builtins.input = typed_input
sys.argv = [path]
runpy.run_path(path, run_name="__main__")
'''

# This one loads an exercise's functions and calls them one at a time.
CALLER = r'''
import contextlib, io, json, runpy, sys

path, expressions = sys.argv[1], json.loads(sys.argv[2])
with contextlib.redirect_stdout(io.StringIO()):
    names = runpy.run_path(path)
for expression in expressions:
    printed = io.StringIO()
    try:
        with contextlib.redirect_stdout(printed):
            value = eval(expression, names)
        outcome = ["returned", repr(value)]
    except Exception as error:
        outcome = ["error", f"{type(error).__name__}: {error}"]
    print(json.dumps(outcome + [printed.getvalue()]))
'''


def decode(data):
    return (data or b"").decode("utf-8", errors="replace").replace("\r\n", "\n")


def python(code, *args):
    """Run some Python in a separate process and say how it went."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    try:
        done = subprocess.run(
            [sys.executable, "-c", code, *args],
            cwd=HERE, env=env, stdin=subprocess.DEVNULL,
            capture_output=True, timeout=TIME_LIMIT,
        )
    except subprocess.TimeoutExpired as stuck:
        return "stuck", decode(stuck.stdout), ""
    out, err = decode(done.stdout), decode(done.stderr)
    if "CHECK: TOO MUCH OUTPUT" in err:
        return "flood", out, err
    if done.returncode != 0:
        return "crashed", out, err
    return "finished", out, err


# --- Comparing what was printed with what we expected ----------------------

def tidy(text, case):
    text = " ".join(text.split())
    return text if case else text.lower()


def problems_with(expect, printed):
    problems = []
    for want in expect:
        target = tidy(want["text"], want["case"])
        lines = [tidy(text, want["case"]) for text in printed]
        if want["kind"] == "line":
            ok = target in lines
        elif want["kind"] == "starts":
            ok = any(text.startswith(target) for text in lines)
        else:
            ok = not any(text.startswith(target) for text in lines)
        if not ok:
            problems.append(want)
    return problems


def closest(want, printed):
    """Find the printed line that looks most like the line we wanted."""
    lines = {tidy(text, want["case"]): " ".join(text.split()) for text in printed if text.strip()}
    match = difflib.get_close_matches(tidy(want["text"], want["case"]), list(lines), n=1, cutoff=0.65)
    return lines[match[0]] if match else None


def first_difference(a, b, case):
    a, b = tidy(a, case), tidy(b, case)
    for position, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return position
    return min(len(a), len(b))


# --- Printing the results --------------------------------------------------

def tip(text, indent):
    """Print a tip, wrapped so that long ones are easy to read."""
    print(textwrap.fill(text, width=76, initial_indent=f"{indent}Tip: ",
                        subsequent_indent=f"{indent}     "))


def show_output(printed, indent="    "):
    if not any(text.strip() for text in printed):
        print(f"{indent}(nothing)")
        return
    for text in printed[:MAX_LINES_SHOWN]:
        print(f"{indent}| {text}")
    if len(printed) > MAX_LINES_SHOWN:
        print(f"{indent}| ... and {len(printed) - MAX_LINES_SHOWN} more lines")


def show_error(err, path):
    lines = err.replace(str(path), path.name).strip().splitlines()
    # Skip check.py's own machinery and start at the first line about the exercise.
    start = next((i for i, text in enumerate(lines) if path.name in text), 0)
    lines = lines[start:]
    print("  Python stopped with an error:")
    print()
    for text in lines:
        print(f"    {text}")
    print()
    print("  Read the last line first: it says what went wrong. The lines above")
    print("  it show where (look for \"line\" and a number).")
    name = lines[-1].split(":")[0].strip() if lines else ""
    if name in ERROR_TIPS:
        print()
        tip(ERROR_TIPS[name], "  ")


def show_problem(want, printed):
    if want["kind"] == "never":
        print(f"  NOT WANTED: a line starting \"{want['text']}\"")
    elif want["kind"] == "starts":
        print(f"  MISSING: a line starting \"{want['text'].strip()} ...\"")
    else:
        print(f"  MISSING: {want['text']}")
        near = closest(want, printed)
        if near:
            gap = first_difference(want["text"], near, want["case"])
            print(f"      Expected:  {' '.join(want['text'].split())}")
            print(f"      You have:  {near}")
            print(f"                 {' ' * gap}^ first difference")
            if not want["case"] and tidy(near, True) != tidy(want["text"], True) \
                    and tidy(near, False) == tidy(want["text"], False):
                print("      (Only the capitals are different.)")
    if want["hint"]:
        tip(want["hint"], "      ")
    print()


def describe(test):
    if test["answers"]:
        return "typing " + ", then ".join(test["answers"])
    return "running your program"


def check_runs(exercise, path, verbose):
    for number, test in enumerate(exercise["runs"], start=1):
        status, out, err = python(RUNNER, str(path), json.dumps(test["answers"]))
        printed = out.splitlines()
        if verbose:
            print(f"Test {number}: {describe(test)}")

        if status == "stuck":
            if verbose:
                print("  Your program was still running after "
                      f"{TIME_LIMIT} seconds, so check.py stopped it.")
                print("  That usually means a while loop that never ends. Run it")
                print("  yourself and press Ctrl+C if it gets stuck.")
            return "STUCK"
        if status == "flood":
            if verbose:
                print("  Your program printed far too much, so check.py stopped it.")
                print("  That usually means a loop that never ends. The start of it was:")
                show_output(printed[:10])
            return "STUCK"
        if status == "crashed":
            if not verbose:
                return "ERROR"
            if "CHECK: NO MORE ANSWERS" in err:
                print("  Your program asked more questions (input) than expected.")
                print(f"  check.py typed: {', '.join(test['answers']) or 'nothing'}")
                print("  and then your program asked for more. What it printed:")
                show_output(printed)
                print()
                print("  Count how many times your program calls input(). If it's")
                print("  inside a loop, check that the loop stops at the right time.")
            else:
                if printed:
                    print("  Your program printed:")
                    show_output(printed)
                    print()
                show_error(err, path)
            return "ERROR"

        if number == 1 and not any(text.strip() for text in printed):
            if verbose:
                print("  Your program didn't print anything yet.")
            return "NOT STARTED"

        problems = problems_with(test["expect"], printed)
        if problems:
            if verbose:
                print("  Your program printed:")
                show_output(printed)
                print()
                for want in problems:
                    show_problem(want, printed)
            return "NOT YET"
        if verbose:
            print("  PASS")
            print()
    return "PASS"


def check_calls(exercise, path, verbose):
    calls = exercise["calls"]
    status, out, err = python(CALLER, str(path), json.dumps([c["expression"] for c in calls]))
    if status == "stuck":
        if verbose:
            print(f"Your file was still running after {TIME_LIMIT} seconds, so check.py stopped it.")
            print("Is there a loop that never ends?")
        return "STUCK"
    if status != "finished":
        if verbose:
            show_error(err, path)
        return "ERROR"

    outcomes = [json.loads(text) for text in out.splitlines() if text.startswith("[")]
    if all(kind == "returned" and value == "None" for kind, value, _ in outcomes):
        if verbose:
            print("Your functions don't return anything yet (they all returned None).")
            print("Replace each pass with your own code, and finish it with return.")
        return "NOT STARTED"

    result = "PASS"
    for test, (kind, value, printed) in zip(calls, outcomes):
        wanted = repr(test["expected"])
        if kind == "returned" and value == wanted:
            if verbose:
                print(f"  PASS   {test['expression']} returned {value}")
            continue
        result = "NOT YET"
        if not verbose:
            continue
        print(f"  WRONG  {test['expression']} should return {wanted}")
        indent = " " * 9
        if kind == "error":
            print(f"{indent}but it stopped with an error: {value}")
            name = value.split(":")[0]
            if name in ERROR_TIPS:
                tip(ERROR_TIPS[name], indent)
        else:
            print(f"{indent}but it returned {value}")
            if value == "None" and printed.strip():
                print(f"{indent}It printed {printed.strip()!r} instead of returning it.")
                tip("use return, not print(), to hand the answer back.", indent)
            elif value == "None":
                tip("use return to hand the answer back, and delete pass.", indent)
            elif test["hint"]:
                tip(test["hint"], indent)
            elif isinstance(test["expected"], float):
                tip("did you round to 1 decimal place with round(..., 1)?", indent)
            elif isinstance(test["expected"], str):
                tip("check the spelling, capitals, spaces and brackets.", indent)
    return result


def check(number, verbose=False):
    exercise = EXERCISES[number]
    path = HERE / exercise["file"]
    if not path.exists():
        if verbose:
            print(f"I can't find {exercise['file']} in {HERE}.")
            print("Has it been renamed or moved? It needs to be called exactly that.")
        return "MISSING"
    if "calls" in exercise:
        return check_calls(exercise, path, verbose)
    return check_runs(exercise, path, verbose)


# --- The two ways to use check.py ------------------------------------------

def current_branch():
    try:
        done = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"],
                              cwd=HERE, capture_output=True, text=True, timeout=5)
    except (OSError, subprocess.SubprocessError):
        return None
    return done.stdout.strip() if done.returncode == 0 else None


def warn_if_on_main():
    if current_branch() not in ("main", "master"):
        return
    print("WARNING: you're on the main branch!")
    print("Your work belongs on your own branch. Switch to it before you commit:")
    print()
    print("    git switch YOUR-NAME")
    print()
    print("(Type your own branch name. Step 4 of the guide explains it.)")
    print()


def check_one(number):
    warn_if_on_main()
    name = EXERCISES[number]["file"]
    title = f"Checking exercise {number} ({name})"
    print(title)
    print("=" * len(title))
    print()
    result = check(number, verbose=True)
    print()
    if result == "PASS":
        print(f"PASS! Exercise {number} is done. Now send it to GitHub:")
        print()
        print(f"    git add {name}")
        print(f"    git commit -m \"Finish exercise {number}\"")
        print("    git push")
    else:
        print(f"{result}. Fix the first problem above, save the file, then run")
        print(f"python check.py {number} again.")
        print("Still stuck after 20 minutes? Look at HINTS.md, then ask your partner.")


def check_all():
    warn_if_on_main()
    print("Day 2 exercises")
    print("===============")
    print()
    passed = 0
    for number, exercise in EXERCISES.items():
        result = check(number)
        if result == "PASS":
            passed += 1
            advice = ""
        else:
            advice = f"python check.py {number} shows why"
        print(f"  {number}  {exercise['file']:<20} {result:<12} {advice}".rstrip())
    print()
    total = len(EXERCISES)
    if passed == total:
        print(f"All {total} exercises pass. Brilliant work!")
        print("Run git status to make sure everything is committed and pushed.")
    else:
        print(f"{passed} of {total} exercises pass so far. Keep going!")


def main():
    try:
        sys.stdout.reconfigure(errors="replace")
    except AttributeError:
        pass

    if len(sys.argv) == 1:
        check_all()
        return
    digits = "".join(c for c in sys.argv[1] if c.isdigit())
    if digits and int(digits) in EXERCISES:
        check_one(int(digits))
    else:
        print("Use it like this:")
        print("    python check.py       check every exercise")
        print("    python check.py 4     check exercise 4 and explain any problems")
        print(f"Exercises go from 1 to {len(EXERCISES)}. The challenge isn't checked.")


if __name__ == "__main__":
    main()
