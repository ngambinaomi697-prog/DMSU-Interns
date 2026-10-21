# DMSU Interns

**MLW Software Development · Intern programme**

Welcome! This is our team repository. I put your tasks here, and you push your work back here, each of you on your own **branch**. Each day has its own folder, with a guide to follow, exercises to do, and a checker that tells you whether your answers work.

## Start here

**First time here?** Open the [Day 2 guide](day-02-python-basics/README.md) and start at Part 1. It shows you how to install Python, download this repository, and make your own branch.

## The days

| Day | Folder | What you'll learn |
|---|---|---|
| Day 1 | The PDF guide I sent you | VS Code, Git, GitHub and the terminal |
| Day 2 | [day-02-python-basics](day-02-python-basics/README.md) | Python crash course, part 1: installing Python, `print`, variables, text, `input`, `if`, `for` and `while` loops, lists and functions |

New days will appear here as I add them.

## How it works

```text
   DMSU-Interns on GitHub (one repository for the whole team)
     |
     +-- main        my tasks. Only I change this one.
     +-- chikondi    Chikondi's answers
     +-- thoko       Thoko's answers
     +-- your-name   your answers   <-- the only branch you ever work on
```

The `main` branch has the tasks. Your answers go on your own branch, named after you. I can see everyone's branch, but you only ever work on yours.

**At the start of each day,** bring my new work into your branch:

1. Make sure all your work from the day before is pushed: `git status` should say `nothing to commit`.
2. Make sure you're on your own branch: the brackets at the end of the line above the `$` should show your name. If they don't, type `git switch YOUR-NAME`.
3. Then type:

```bash
cd ~/code/DMSU-Interns
git fetch
git merge --no-edit origin/main
git push
```

4. Open the new day's folder and follow its `README.md`.

**For each exercise:**

1. Write your code in the exercise file.
2. Run it: `python ex01_hello.py`
3. Check it: `python check.py 1`
4. When it says PASS, commit and push it:

```bash
git add ex01_hello.py
git commit -m "Finish exercise 1"
git push
```

## A few rules

- **Always work on your own branch, never on `main`.** Check the brackets in the terminal before you commit.
- **Only change the files you're asked to change:** the exercise files, the challenge, and your own `playground.py`. If you change other files, like this README or `check.py`, Git may not be able to mix in my new work later.
- **Don't rename or move the exercise files.** `check.py` looks for them by name.
- **Stuck for 20 minutes?** Look at the day's `HINTS.md`, then ask your partner, then the group.
