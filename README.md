# Python crash course

**MLW Software Development · Intern programme**

Welcome! This repository is where your Python work lives. Each day has its own folder, with a guide to follow, exercises to do, and a checker that tells you whether your answers work.

## Start here

**First time here?** Open the [Day 2 guide](day-02-python-basics/README.md) and start at Part 1. It shows you how to install Python, make your own copy of this repository (a **fork**), and download it to your laptop.

## The days

| Day | Folder | What you'll learn |
|---|---|---|
| Day 2 | [day-02-python-basics](day-02-python-basics/README.md) | Installing Python, `print`, variables, text, `input`, `if`, `for` and `while` loops, lists and functions |

New days will appear here as I add them.

## How it works, every day

```text
   My repository on GitHub          (I put the tasks here)
             |
             |  Fork (once)
             v
   Your fork on GitHub  <----+      (your copy, with your work in it)
             |               |
             |  Clone (once) |  Push (after every exercise)
             v               |
   Your laptop  -------------+      (you write code here, and commit it)
```

**At the start of each day,** get the newest work:

1. Make sure all your work from the day before is pushed: `git status` should say `nothing to commit` and `up to date`.
2. On your fork's page on GitHub, click **Sync fork**, then **Update branch**.
3. In the terminal: `cd ~/code/python-crash-course`, then `git pull`.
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

- **Only change the files you're asked to change:** the exercise files, the challenge, and your own `playground.py`. If you change other files, like this README or `check.py`, GitHub may not be able to sync your fork when I add new work.
- **Don't rename or move the exercise files.** `check.py` looks for them by name.
- **Push your work before you click Sync fork.**
- **Stuck for 20 minutes?** Look at the day's `HINTS.md`, then ask your partner, then the group.
