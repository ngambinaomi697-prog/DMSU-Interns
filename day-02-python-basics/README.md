# Day 2: Python crash course

**MLW Software Development · Intern programme, week 1**

> **Hi everyone, welcome back!**
>
> On Monday you set up your tools and put your first file on GitHub. Today you'll start programming for real, in **Python**. Python is one of the most popular programming languages in the world, and it's a great first one, because it reads almost like English. People use it for everything from websites to analysing health research data.
>
> This guide is long, and that's on purpose: I want you to be able to do the whole day without me. Go through it in order, read every step, and don't skip the parts that look easy. Nothing today is a test. If something doesn't work, that's normal. It's part of programming, and there's a whole section at the end to help you fix it.
>
> There's something new about how you'll get your work, too. From today, I'll put your tasks on GitHub, and you'll hand your work in by pushing it, just like you did with your learning log on Monday. I'll be able to see every commit you make, so that's how I'll follow your progress.
>
> Have fun with it!
>
> *Your supervisor*

---

## Contents

- [Before you start](#before-you-start)
- [Part 1: Get set up](#part-1-get-set-up) (Steps 1 to 6)
- [Part 2: Your first programs](#part-2-your-first-programs) (Exercises 1 to 4)
- [Part 3: Decisions and loops](#part-3-decisions-and-loops) (Exercises 5 to 8)
- [Part 4: Functions](#part-4-functions) (Exercise 9)
- [Before you go home](#before-you-go-home)
- [Finished early?](#finished-early)
- [Tomorrow: getting new work](#tomorrow-getting-new-work)
- [Quick reference](#quick-reference)
- [If something goes wrong](#if-something-goes-wrong)

Wherever you see **YOUR-USERNAME** in this guide, type your own GitHub username instead. Wherever you see **YOUR-NAME**, type your branch name (Step 4 explains what that is).

---

## Before you start

### What you'll do today

By the end of the day you will have:

- installed Python on your laptop
- joined our team repository on GitHub, **DMSU-Interns**, and made your own **branch** in it
- written **nine small Python programs**, each one checked automatically
- pushed every one of them to GitHub, so I can see your work

### How you'll get your work, and how you'll hand it in

We all share one repository on GitHub, called **DMSU-Interns**. I've invited each of you to it as a **collaborator**, which means you're allowed to push to it. It's **private**, so only the people I've invited can see it.

Inside it, everybody's work is kept apart using **branches**. A branch is a separate line of work inside the same repository:

```text
   DMSU-Interns on GitHub (one repository for the whole team)
     |
     +-- main        my tasks. Only I change this one.
     +-- chikondi    Chikondi's answers
     +-- thoko       Thoko's answers
     +-- your-name   your answers   <-- the only branch you ever work on
```

Think of it like a shared exercise book. The `main` branch is the page with my questions on it. Each of you gets your own page, your branch, where you write your answers. Everybody's page is in the same book, so I can read all of them, but you only ever write on yours.

Here's how it works:

1. **Accept** my invitation to the repository (once).
2. **Clone** it, to download it to your laptop (once).
3. **Make your branch**, your own page, named after you (once).
4. **Commit and push** your work to your branch (after every exercise).

You already know cloning, committing and pushing from Monday. Branches are the only new thing, and Step 4 walks you through them.

### The rules from Monday still apply

- **Work in pairs.** Sit with your partner. You each do the work on your own laptop, but talk about it the whole time. If you finish something first, help your partner get there before you move on.
- **Type everything yourself.** Don't copy and paste code from this guide. Typing it is how it gets into your head (and into your fingers).
- **The 20-minute rule.** If you've been stuck for 20 minutes, ask for help: your partner first, then the rest of the group.

And three new ones for today:

- **Read the error message.** When Python goes wrong, it tells you what happened and on which line. Read it slowly before you do anything else. There's a section on how to read one in Part 2.
- **Run your code often.** Write a line or two, run it, look at what happens. Don't write 20 lines and then run it for the first time.
- **Check before you commit.** Run `check.py` before every commit. More on that soon.

### How the day might go

| When | What you'll do | Roughly |
|---|---|---|
| Start of the day | Quick catch-up as a group, and find your partner | 15 minutes |
| Part 1 | Install Python, join the team repository, meet Python (Steps 1 to 6) | 1 to 1½ hours |
| Part 2 | Your first programs: print, variables, text, input (Exercises 1 to 4) | About 1½ hours |
| Part 3 | Decisions and loops: if, for, lists, while (Exercises 5 to 8) | About 2 hours |
| Part 4 | Functions (Exercise 9) | About 45 minutes |
| End of the day | Learning log and final checks | 15 minutes |
| Finished early? | Help others, then try the challenge | The rest of the day |

Don't worry if you don't finish Part 4 today. Going slowly and understanding things is much better than rushing. Whatever you don't finish, you can finish tomorrow morning.

---

## Part 1: Get set up

### Step 1: Install Python

Python doesn't come with Windows, so the first job is to install it.

**Already have Python?** Open a terminal in VS Code (**Terminal → New Terminal**) and type `python --version`. If it prints `Python 3.10` or any higher number (3.11, 3.12, 3.13, 3.14, 3.15...), you already have it. Skip to [Step 2](#step-2-get-vs-code-ready-for-python). If it prints an error, or opens the Microsoft Store, carry on below.

We'll use the **Python Install Manager**. It's the official installer from the people who make Python, and it doesn't need administrator rights.

1. Click the **Start** button, type **Microsoft Store**, and open it.
2. In the search box at the top, type **Python Install Manager** and press Enter.
3. Click the app called **Python Install Manager**, made by the **Python Software Foundation**. Be careful here: there are lots of apps with "Python" in their name. You want exactly this one.
4. Click **Get** (or **Install**) and wait until it's finished.
5. **Close VS Code completely** (every window), then open it again. Just like with Git on Monday, VS Code only notices new programs when it starts.
6. Open a terminal: **Terminal → New Terminal**. Make sure the line where you type ends with a `$` sign, which means it's Git Bash.
7. Type this and press Enter:

```bash
python --version
```

The very first time you do this, the install manager sets itself up. It may print **"Welcome to the Python installation manager configuration helper"** and ask you some yes/no questions. Answer each one by typing a letter and pressing Enter:

| If it asks... | Type | Why |
|---|---|---|
| **Install CPython now?** | `y` | CPython is the official name of normal Python. This is the one you need! |
| **Add commands directory to your PATH now?** | `y` | It helps the terminal find Python. |
| **Open Settings now, so you can modify App execution aliases?** | `y` | Settings opens. Find every switch called **Python (default)** or **Python install manager** and turn it **On**. Close Settings. |
| **Update setting now?** (about long paths) | `n` | You don't need it for this course, and it needs administrator rights. |
| **Open Installed apps now?** (about the "legacy py command") | `n` | You can ignore this for now. |

It then downloads Python. That can take a few minutes on a slow connection. Wait until you see the `$` again.

8. Close VS Code completely again, open it again, open a new terminal, and run `python --version` one more time.

> ✓ **You'll know it worked when** `python --version` prints something like `Python 3.15.0`. The exact numbers don't matter, as long as it starts with `Python 3`.

> [!TIP]
> Didn't work? Don't panic. Look at [Installing Python](#installing-python) in the troubleshooting section. If you can't get Python onto your laptop at all, you can still do the whole day in your web browser with GitHub Codespaces. That's explained there too.

### Step 2: Get VS Code ready for Python

1. In VS Code, click the **Extensions** icon on the left (the four little squares), or press `Ctrl+Shift+X`.
2. Search for **Python**. Pick the one made by **Microsoft** (it has a blue tick and many millions of downloads) and click **Install**. It may install a couple of helpers with it, like **Pylance** and **Python Debugger**. That's normal.
3. Turn on **Auto Save**: click the **File** menu at the top and click **Auto Save**, so that it has a tick next to it. Now VS Code saves your files by itself, about a second after you stop typing.

Why Auto Save? The most common beginner mistake of all is changing the code, forgetting to save, running the program, and then wondering why nothing changed. Auto Save makes that impossible. (`Ctrl+S` still works too, if you like pressing it.)

If VS Code pops up a message asking you to **select an interpreter**, or to **create an environment**, you can close it by clicking the **X**. We'll run everything from the terminal today, so you don't need them.

> ✓ **You'll know it worked when** the **File** menu shows a tick next to **Auto Save**, and **Python** by Microsoft is listed under **Installed** in the Extensions panel.

### Step 3: Accept your invitation

I've invited you to the **DMSU-Interns** repository on GitHub. You need to accept the invitation before you can use it.

1. Look in the email inbox you used for GitHub. You should have an email from GitHub saying that **samiemphamba has invited you to collaborate** on **samiemphamba/DMSU-Interns**. Click **View invitation** in the email.
   - Can't find the email? Check your spam folder. Or, while you're signed in to GitHub, go straight to **github.com/samiemphamba/DMSU-Interns/invitations**
2. Click the green **Accept invitation** button.

> ✓ **You'll know it worked when** you can open **github.com/samiemphamba/DMSU-Interns** and see the files, including the `day-02-python-basics` folder. Bookmark this page, because you'll use it every day.

If GitHub says **404** or **This is not the web page you are looking for**, you're either not signed in, or you haven't accepted the invitation yet. Invitations run out after 7 days, so if yours has expired, ask me to send a new one.

### Step 4: Clone the repository and make your branch

First, pick your **branch name**. Use your first name, all in lowercase, with no spaces. For example, Chikondi would use `chikondi`. In the commands below, type your branch name wherever you see **YOUR-NAME**.

In the VS Code terminal, type these one at a time, pressing Enter after each one:

```bash
cd ~/code
git clone https://github.com/samiemphamba/DMSU-Interns.git
cd DMSU-Interns
git switch -c YOUR-NAME
git push -u origin YOUR-NAME
```

Here's what each one does:

| Command | What it does |
|---|---|
| `cd ~/code` | Goes into the `code` folder you made on Monday. If it says `No such file or directory`, make the folder first with `mkdir ~/code`, then try again. |
| `git clone ...` | Downloads the repository into a new folder called `DMSU-Interns`. This is just like Step 8 on Monday. If a window pops up asking you to sign in, choose **Sign in with your browser**. |
| `cd DMSU-Interns` | Goes into that new folder. |
| `git switch -c YOUR-NAME` | Makes your own branch, and switches to it. The `-c` means "create". |
| `git push -u origin YOUR-NAME` | Puts your new branch on GitHub. The `-u` tells Git to remember where your branch lives on GitHub, so from now on a plain `git push` is all you need. |

Now look at the line just above where you type. At the end of it, in brackets, Git Bash always shows which branch you're on. It should show **your name**, not `main`. For Chikondi, it would look like this:

```text
~/code/DMSU-Interns (chikondi)
$
```

VS Code shows your branch too, at the bottom left of the window.

> ✓ **You'll know it worked when** the brackets show your branch name, and the `git push -u` command finished with a line like `branch 'chikondi' set up to track 'origin/chikondi'`.

> [!WARNING]
> **Always check the brackets before you commit.** Your work must go on your branch, never on `main`. If the brackets ever say `(main)`, type `git switch YOUR-NAME` to get back onto your branch. (There's no `-c` this time, because your branch already exists.) `check.py` will also warn you if you're on `main`.

Now open the folder in VS Code:

```bash
code .
```

A new VS Code window opens. **Do the rest of the day in this new window.** You can close the old one.

In the new window, open a terminal (**Terminal → New Terminal**) and go into today's folder:

```bash
cd day-02-python-basics
ls
```

> ✓ **You'll know it worked when** `ls` lists the files for today: `check.py`, `challenge.py`, `ex01_hello.py` to `ex09_functions.py`, `HINTS.md` and `README.md` (this guide). You'll also see the same files on the left of VS Code, in the **Explorer**, inside the `day-02-python-basics` folder.

### Step 5: Meet Python

Python has an interactive mode, where you type one line at a time and Python answers straight away. It's called the **REPL** (people say "rep-ul"). It's perfect for trying things out.

In the terminal, type:

```bash
python
```

You'll see something like this:

```text
Python 3.15.0 (...) on win32
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

The `>>>` means Python is waiting for you. Type each of the lines below after the `>>>` and press Enter. **Don't type the `>>>` itself**, it's already there. Look at what Python answers each time:

| You type | Python answers | What happened |
|---|---|---|
| `2 + 3` | `5` | Addition |
| `10 - 4` | `6` | Subtraction |
| `7 * 6` | `42` | Multiplication uses `*` |
| `10 / 4` | `2.5` | Division uses `/` |
| `2 ** 10` | `1024` | `**` means "to the power of" (2 × 2 × 2... ten times) |
| `"Hello" + " MLW"` | `'Hello MLW'` | Joins two pieces of text together |
| `"ha" * 3` | `'hahaha'` | Repeats text |
| `print("Hello, world!")` | `Hello, world!` | Your first proper Python instruction! |
| `hello` | An error ending in `NameError: name 'hello' is not defined` | You made a mistake on purpose. Python didn't know what `hello` means, because it has no quotes around it. Errors don't break anything, so don't be afraid of them. |

When you've finished, leave the REPL by typing:

```python
exit()
```

> ✓ **You'll know it worked when** you're back at the normal `$` prompt.

The REPL is great for quick experiments, but it forgets everything when you close it. Real programs are saved in **files** that end in `.py`. That's what you'll write for the rest of the day.

### Step 6: Run the checker

Every exercise today comes with an automatic checker called `check.py`. It runs your program, looks at what it prints, and tells you whether it's right. If it isn't right, it tries to tell you why. Let's make sure it works.

Make sure you're still in the `day-02-python-basics` folder. The terminal shows where you are, just above the `$`. It should end in `DMSU-Interns/day-02-python-basics`, followed by your branch name in brackets. Then type:

```bash
python check.py
```

You should see this:

```text
Day 2 exercises
===============

  1  ex01_hello.py        NOT YET      python check.py 1 shows why
  2  ex02_numbers.py      NOT STARTED  python check.py 2 shows why
  3  ex03_text.py         NOT STARTED  python check.py 3 shows why
  4  ex04_input.py        NOT STARTED  python check.py 4 shows why
  5  ex05_if.py           NOT STARTED  python check.py 5 shows why
  6  ex06_loops.py        NOT STARTED  python check.py 6 shows why
  7  ex07_lists.py        NOT STARTED  python check.py 7 shows why
  8  ex08_while.py        NOT STARTED  python check.py 8 shows why
  9  ex09_functions.py    NOT STARTED  python check.py 9 shows why

0 of 9 exercises pass so far. Keep going!
```

That's exactly what it should say, because you haven't done anything yet! (Exercise 1 says NOT YET rather than NOT STARTED because I've written its first line for you.)

> ✓ **You'll know it worked when** you see that list. By the end of the day, the plan is for it to say **PASS** all the way down.

**Part 1 is done. Well done!** That was the fiddly part. Now the fun starts.

---

## Part 2: Your first programs

### How every exercise works

Every exercise is a file in the `day-02-python-basics` folder. Each one follows the same steps. Learn them now, because you'll do them nine times today:

1. **Read the "Learn" section** in this guide first, and try its examples in your playground (see below).
2. **Open the exercise file**: click it in the Explorer on the left.
3. **Read the instructions** at the top of the file. They're written as comments, the lines that start with `#`.
4. **Write your code** underneath the line that says `# Your code below`.
5. **Run it** in the terminal and look at what it prints. For example: `python ex01_hello.py`
6. **Check it**: `python check.py 1` (use the exercise's number).
7. **Not right yet?** Read what `check.py` says, fix your code, and go back to step 5. Repeat until it says **PASS**.
8. **Commit and push it.** When it says PASS, `check.py` shows you the exact commands. For exercise 1, they are:

```bash
git add ex01_hello.py
git commit -m "Finish exercise 1"
git push
```

Remember the parcel from Monday: `git add` puts your change in the box, `git commit` seals the box and writes a label on it, and `git push` posts it to GitHub.

> [!IMPORTANT]
> **Commit and push after every exercise**, not just at the end of the day. Every push is a safe copy of your work on GitHub, and it's how I see how you're getting on. Nine exercises means nine commits by the end of the day.

A few handy things:

- **Stay in the right folder.** All of today's commands must be typed while you're in the `day-02-python-basics` folder. If you open a new terminal, it starts in `DMSU-Interns`, so type `cd day-02-python-basics` again.
- **Stay on your branch.** The brackets at the end of the line above the `$` should always show your name, not `main`.
- **The Up arrow** brings back the last command you typed. Press it a few times to go further back. That saves a lot of typing when you run the same program again and again.
- **Ctrl+C** stops a program that's stuck. Click in the terminal first.

### Your playground

Each "Learn" section has examples for you to try. Type them into a scratch file called `playground.py`:

1. In the Explorer on the left, right-click the `day-02-python-basics` folder and choose **New File...**
2. Call it `playground.py` and press Enter.
3. Type in an example, then run it in the terminal:

```bash
python playground.py
```

When you move on to the next example, delete the old one from the playground (`Ctrl+A` selects everything, then press `Delete`) and type the new one.

Your playground is your scratch paper. Try things in it, break things in it, and don't worry about it being messy. I've told Git to ignore any file called `playground.py`, so it won't show up in `git status` and it won't be pushed.

### Reading error messages

Before you start, here's the most useful skill in programming: **reading error messages**. You'll see lots of them today. Everybody does, all the time. That's completely normal.

Put this in your playground. There's a deliberate spelling mistake on the second line:

```python
patients = 48
print("Patients today:", patiens)
```

Run it with `python playground.py`, and Python says:

```text
Traceback (most recent call last):
  File "C:\Users\...\day-02-python-basics\playground.py", line 2, in <module>
    print("Patients today:", patiens)
                             ^^^^^^^
NameError: name 'patiens' is not defined. Did you mean: 'patients'?
```

Read an error message **from the bottom up**:

1. **The last line says what went wrong.** `NameError` means Python found a name it doesn't recognise, and it even suggests what you probably meant: `patients`.
2. **The lines above it say where.** It happened in `playground.py`, on **line 2**. The `^^^^^^^` points at the exact spot.
3. **Ignore the word "Traceback"** at the top. It just means "here's what happened".

Fix the spelling, run it again, and it works. The [Python error messages](#python-error-messages) section at the end lists the most common errors and what to do about each one. `check.py` gives you tips about errors too.

---

### 2.1 Showing things on the screen: `print()`

**Learn.** `print()` shows whatever you put inside the brackets. Text has to go inside quotes, and numbers don't. You can print several things at once by separating them with commas, and Python puts a space between them.

Lines that start with `#` are **comments**. Python skips them completely. They're notes for the people reading the code (including you, next week).

Type this into your playground and run it:

```python
# This is a comment. Python skips it.
print("Hello!")
print("Python can do maths:", 2 + 3)
print()
print("The line above is empty.")
```

You should see:

```text
Hello!
Python can do maths: 5

The line above is empty.
```

Notice that `2 + 3` was worked out before it was printed, and that `print()` with nothing inside prints an empty line.

**Try this:**
- What happens if you remove one of the quotes from `"Hello!"`? (You'll get a `SyntaxError`. Read it, then put the quote back.)
- What's the difference between `print("2 + 3")` and `print(2 + 3)`?

**Common mistakes:**
- Forgetting a closing quote or bracket: `print("Hello)` or `print("Hello"`
- Capital letters: Python is fussy about capitals, so `Print("Hello")` won't work. It has to be `print`.
- Curly "smart" quotes like `“Hello”`, copied from a Word document or a chat app. Python only understands straight quotes: `"Hello"`

> **Now do Exercise 1.** Open `ex01_hello.py`, follow the instructions, run it with `python ex01_hello.py`, and check it with `python check.py 1`. When it says PASS, commit and push it.

---

### 2.2 Remembering things: variables and numbers

**Learn.** A **variable** is a name for a value, like a labelled box you can put something in. You make one with `=`:

```python
patients = 48
```

In Python, `=` doesn't mean "equals" like in maths. It means **"put the value on the right into the box on the left"**. That's why this works, even though it would be nonsense in maths:

```python
patients = patients + 2
```

It means: take what's in `patients` (48), add 2, and put the result (50) back into `patients`.

Type this into your playground and run it:

```python
patients = 48
print(patients)

patients = patients + 2
print(patients)

price = 1500.50
print(price * 2)
print(10 / 4)
print(10 // 4)
print(10 % 4)
print(2 ** 3)
print(6 / 2)
```

You should see:

```text
48
50
3001.0
2.5
2
2
8
3.0
```

Here are all the maths operators:

| Operator | Meaning | Example | Answer |
|---|---|---|---|
| `+` | add | `7 + 2` | `9` |
| `-` | subtract | `7 - 2` | `5` |
| `*` | multiply | `7 * 2` | `14` |
| `/` | divide | `7 / 2` | `3.5` |
| `//` | divide, and throw away the remainder | `7 // 2` | `3` |
| `%` | just the remainder | `7 % 2` | `1` |
| `**` | to the power of | `7 ** 2` | `49` |

Python has two kinds of number:
- **Whole numbers** like `48` and `-3`. These are called **integers**, or `int` for short.
- **Numbers with a decimal point** like `1500.50` and `3.0`. These are called **floats**.

Notice that `/` **always** gives you a float, even when the answer is a whole number: `6 / 2` is `3.0`, not `3`.

**Rules for variable names:**
- Use lowercase letters, numbers and underscores: `total`, `patients_today`, `day2`
- They can't start with a number, and can't have spaces: `2day` and `patients today` won't work
- Pick names that say what's inside. `average` is much better than `a` or `x`.

**Try this:**
- Make variables `width = 4` and `height = 3`, then print the area of the rectangle.
- What happens if you print a variable before you've created it?

> **Now do Exercise 2** (`ex02_numbers.py`). Check it with `python check.py 2`, then commit and push.

---

### 2.3 Working with text

**Learn.** Text in Python is called a **string** (as in "a string of letters"). Strings go inside quotes. You can use `"double"` or `'single'` quotes, but both ends must match.

Strings come with handy tools built in. You use them by putting a dot after the string, then the tool's name and brackets. Type this into your playground:

```python
name = "thoko phiri"
print(name.upper())
print(name.title())
print(len(name))
print(name[0])
print(name[1])
print("Hello " + name)
print(f"Hello {name.title()}, welcome to MLW!")
```

You should see:

```text
THOKO PHIRI
Thoko Phiri
11
t
h
Hello thoko phiri
Hello Thoko Phiri, welcome to MLW!
```

Line by line:

| Code | What it does |
|---|---|
| `name.upper()` | A copy with every letter in capitals |
| `name.title()` | A copy with the first letter of each word in capitals |
| `name.lower()` | A copy with every letter in lowercase (not in the example, but try it!) |
| `len(name)` | How many characters there are, counting the space. `thoko phiri` has 11. |
| `name[0]` | The **first** character. Python starts counting at **0**, not 1! |
| `name[1]` | The **second** character |
| `"Hello " + name` | Joins two strings together. Notice the space inside `"Hello "`. |

**f-strings** are the most useful thing in this section. Put the letter `f` just before the opening quote, and then anything inside `{curly brackets}` gets worked out and put into the text:

```python
age = 25
print(f"Next year I will be {age + 1}.")
```

This prints `Next year I will be 26.` You can put variables, maths, and even `.title()` inside the curly brackets. f-strings give you complete control over spaces and punctuation, which `print()` with commas doesn't.

**Try this:**
- Print just the last letter of `name`. (Hint: try `name[-1]`.)
- What does `"abc" + 5` do? Read the error. How could you fix it with an f-string?

**Common mistakes:**
- Forgetting the `f` before the quote. You'll see the curly brackets printed, like `Hello {name}`, instead of the name.
- Forgetting the brackets after a tool: `name.upper` instead of `name.upper()`

> **Now do Exercise 3** (`ex03_text.py`). In this one, capitals matter! Check it with `python check.py 3`, then commit and push.

---

### 2.4 Asking the user: `input()`

**Learn.** `input()` shows a question, waits for the user to type something and press Enter, and gives you back what they typed. Type this into your playground:

```python
name = input("What is your name? ")
print(f"Nice to meet you, {name}!")

number = input("Type a number: ")
print(number + number)
print(int(number) + int(number))
```

Run it. Type your name and press Enter, then type `5` and press Enter. You should see:

```text
What is your name? Thoko
Nice to meet you, Thoko!
Type a number: 5
55
10
```

Why did `number + number` give `55`? Because **`input()` always gives you text**, even if someone types a number. And adding two pieces of text sticks them together: `"5" + "5"` is `"55"`.

To do maths with what someone typed, you have to turn it into a number first:

| Code | Turns text into | Example |
|---|---|---|
| `int(...)` | a whole number | `int("2001")` gives `2001` |
| `float(...)` | a number with decimals | `float("38.2")` gives `38.2` |

You'll often see both on one line, like this:

```python
year = int(input("What year is it? "))
```

That means: ask the question, take the text they typed, and turn it into a whole number.

Notice the space at the end of `"What is your name? "`. Without it, the answer would be squashed against the question mark.

**Try this:**
- Type `abc` when the playground asks for a number. Read the error. Which line caused it?

> **Now do Exercise 4** (`ex04_input.py`). When you run it yourself, you type the answers. When you run `check.py`, it types the answers for you, and shows you what it typed. Then commit and push.

### Halfway check: look at your work on GitHub

Go to **github.com/samiemphamba/DMSU-Interns**. At first, GitHub shows you the `main` branch, which only has my original files, without your answers. That's normal!

To see your work, click the button just above the list of files that says **main** (it has a little branch icon next to it), and choose **your branch name** from the list. Then click the `day-02-python-basics` folder. Next to each exercise you've finished, you'll see your commit message, like "Finish exercise 3". Click **Commits** (near the top right, with a clock icon) to see the list of everything you've pushed.

You can also see your commits in the terminal:

```bash
git log --oneline
```

Each line is one commit: a short code, then your message. If the list is longer than the screen, press `q` to get out of it.

**Part 2 is done. Have a break! You've earned it.**

---

## Part 3: Decisions and loops

So far your programs run from the top to the bottom, doing every line once. Now you'll learn how to make a program **choose** what to do, and how to make it **repeat** things.

### 3.1 Making decisions: `if`, `elif`, `else`

**Learn.** An `if` runs some code **only when** something is true. Type this into your playground:

```python
temperature = 38.2

if temperature >= 37.5:
    print("Fever")
    print("Please see a clinician.")
elif temperature >= 35.0:
    print("Normal")
else:
    print("Too low")

print("Check finished.")
```

You should see:

```text
Fever
Please see a clinician.
Check finished.
```

Now change `38.2` to `36.6` and run it again. Then try `34.0`.

Here's how it works:

- `if` checks its condition. If it's true, Python runs the indented lines underneath, and **skips the rest** of the `elif`s and `else`.
- `elif` means "else if". It's only checked when everything above it was false. You can have as many `elif`s as you like, or none at all.
- `else` runs when nothing above it was true. It doesn't have a condition. It's optional.
- `print("Check finished.")` isn't indented, so it isn't part of the `if`. It always runs.

**Indentation matters in Python.** The lines that belong to an `if` must be indented (moved to the right) by **4 spaces**. That's how Python knows which lines are inside the `if` and which aren't. VS Code adds the 4 spaces for you when you press Enter after a line ending in `:`. To indent a line yourself, press `Tab`. To un-indent it, press `Shift+Tab`.

Don't forget the **colon** `:` at the end of every `if`, `elif` and `else` line.

These are the ways to compare things:

| Python | Means |
|---|---|
| `a == b` | a is equal to b (**two** equals signs!) |
| `a != b` | a is not equal to b |
| `a > b` | a is greater than b |
| `a < b` | a is less than b |
| `a >= b` | a is greater than **or equal to** b |
| `a <= b` | a is less than **or equal to** b |

Remember: one `=` puts a value in a variable, and two `==` asks "are these the same?".

**Try this:**
- Add another `elif` that prints `High fever` for 39.0 or above. Where does it need to go, so that it works? (Hint: the order of the checks matters.)

**Common mistakes:**
- Forgetting the colon: `if temperature >= 37.5` (with no `:`) is a `SyntaxError`
- Writing `=` instead of `==` in a condition
- Using several separate `if`s where you need `elif`. Then more than one of them can run.

> **Now do Exercise 5** (`ex05_if.py`). `check.py` tries five different temperatures, including the tricky edges. Then commit and push.

---

### 3.2 Repeating things: `for` loops

**Learn.** A `for` loop runs the same lines again and again, once for each item in a sequence. `range()` makes a sequence of numbers. Type this into your playground:

```python
for number in range(1, 6):
    print(number)
print("Done!")
```

You should see:

```text
1
2
3
4
5
Done!
```

The indented line runs five times. The first time round, `number` is 1. The second time, it's 2, and so on.

> [!IMPORTANT]
> `range(1, 6)` gives you 1, 2, 3, 4 and 5. It stops **just before** the second number. This catches everybody out at first, including experienced programmers! To count from 1 to 10, you need `range(1, 11)`.

`print("Done!")` isn't indented, so it isn't part of the loop. It runs once, after the loop has finished.

**Adding things up in a loop** is something you'll do all the time. Make a variable that starts at 0 **before** the loop, and add to it **inside** the loop. Add this to your playground underneath the first example:

```python
total = 0
for number in range(1, 6):
    total = total + number
    print(f"Added {number}, total is now {total}")
print(f"Final total: {total}")
```

You should see:

```text
Added 1, total is now 1
Added 2, total is now 3
Added 3, total is now 6
Added 4, total is now 10
Added 5, total is now 15
Final total: 15
```

Follow it through in your head. It starts at 0, then adds 1, then 2, then 3, then 4, then 5. The last `print()` isn't indented, so it only runs once, at the end.

**Try this:**
- Print the numbers from 10 down to 1. (Hint: `range(10, 0, -1)`. The third number is the step size.)
- What happens if you indent the last `print()` so it's inside the loop?

> **Now do Exercise 6** (`ex06_loops.py`). Then commit and push.

---

### 3.3 Lots of things at once: lists

**Learn.** A **list** holds lots of values in one variable, in order. You write it with square brackets, with commas between the items. Type this into your playground:

```python
districts = ["Blantyre", "Lilongwe", "Zomba"]
print(districts)
print(districts[0])
print(len(districts))

districts.append("Mzuzu")
print(districts)

for district in districts:
    print(f"Hello from {district}!")

ages = [23, 31, 19, 45]
print(max(ages), min(ages), sum(ages))
print(round(10 / 3, 1))
```

You should see:

```text
['Blantyre', 'Lilongwe', 'Zomba']
Blantyre
3
['Blantyre', 'Lilongwe', 'Zomba', 'Mzuzu']
Hello from Blantyre!
Hello from Lilongwe!
Hello from Zomba!
Hello from Mzuzu!
45 19 118
3.3
```

| Code | What it does |
|---|---|
| `districts[0]` | The first item. Counting starts at 0 again, just like with strings. |
| `len(districts)` | How many items there are |
| `districts.append("Mzuzu")` | Adds an item to the end of the list |
| `for district in districts:` | Goes through the list one item at a time. Each time round, `district` is the next item. |
| `max(ages)` / `min(ages)` | The biggest / smallest item |
| `sum(ages)` | All the items added together |
| `round(number, 1)` | Rounds a number to 1 decimal place. `round(10 / 3, 1)` is `3.3`. |

**Looping over a list with an `if` inside** is a really common pattern. For example, this counts how many people are 30 or older:

```python
ages = [23, 31, 19, 45]
older = 0
for age in ages:
    if age >= 30:
        older = older + 1
print(f"30 or older: {older}")
```

Look at the indentation. The `if` is inside the loop (4 spaces), and the line inside the `if` is indented again (8 spaces). The final `print()` isn't indented at all, so it runs once, after the loop. Try it, and you should get `30 or older: 2`.

> **Now do Exercise 7** (`ex07_lists.py`). Then commit and push.

---

### 3.4 Repeating until something happens: `while` loops

**Learn.** A `for` loop is for when you know how many times to repeat something. A `while` loop keeps going **as long as** a condition is true, which is useful when you don't know in advance how many times it will take. Type this into your playground:

```python
count = 3
while count > 0:
    print(count)
    count = count - 1
print("Go!")
```

You should see:

```text
3
2
1
Go!
```

Each time round, Python checks `count > 0`. If it's true, it runs the indented lines. If it's false, the loop ends and the program carries on after it. The line `count = count - 1` is very important: without it, `count` would stay at 3 forever, and the loop would never end.

> [!WARNING]
> If the condition never becomes false, the loop runs **forever**, and your terminal fills up or seems to freeze. Don't worry, this happens to everyone! Click in the terminal and press **Ctrl+C** to stop it. Then look at your loop: what's supposed to change inside it, so that it can end?

A `while` loop with `input()` inside it keeps asking until it gets the answer it wants. Try this in your playground:

```python
answer = input("Type yes to continue: ")
while answer != "yes":
    answer = input("Please type yes: ")
print("Thank you!")
```

Run it and type a few wrong things before you type `yes`. Notice that the question is asked **once before** the loop, and **again inside** the loop.

> **Now do Exercise 8** (`ex08_while.py`). Then commit and push.

**Part 3 is done. That was the biggest part of the day!** If you've made it here, you already know the building blocks that nearly every program is made of.

---

## Part 4: Functions

### 4.1 Making your own tools: functions

**Learn.** You've already used lots of functions: `print()`, `input()`, `len()`, `round()`. A **function** is a named piece of code that does one job. Now you'll make your own. Type this into your playground:

```python
def greet(name):
    return f"Hello, {name}!"

message = greet("Thoko")
print(message)
print(greet("Kondwani"))

def area(width, height):
    return width * height

print(area(3, 4))
```

You should see:

```text
Hello, Thoko!
Hello, Kondwani!
12
```

Here's how it works:

- `def` means "define a new function". After it comes the name of the function, then brackets, then a colon.
- Inside the brackets are the **parameters**: names for the values the function is given. When you call `greet("Thoko")`, `name` is `"Thoko"` inside the function.
- The indented lines are the **body** of the function. They don't run when Python reads the `def`. They only run when you **call** the function, like `greet("Thoko")`.
- `return` hands an answer back to whoever called the function. The function stops as soon as it reaches a `return`.

Once a function works, you can use it as many times as you like, and you never have to think about how it works inside again. That's why programmers love functions.

**`print` and `return` are different.** This catches everybody out, so try it carefully in your playground:

```python
def double(number):
    return number * 2

def show_double(number):
    print(number * 2)

a = double(5)
b = show_double(5)
print("a is", a)
print("b is", b)
```

You should see:

```text
10
a is 10
b is None
```

The first `10` was printed **inside** `show_double`. But `show_double` didn't **return** anything, so `b` got `None`, which is Python's word for "nothing". `double` returned its answer, so `a` really does hold `10`, and you can use it for more maths.

- `print()` shows something on the screen, for a human to read.
- `return` hands a value back to the code, so the program can keep using it.

In Exercise 9, the functions must **return** their answers, because `check.py` calls them and looks at what they give back.

> **Now do Exercise 9** (`ex09_functions.py`). This one's different: `check.py` calls your functions with lots of different values, so do one function at a time and check after each one. Then commit and push.

**Part 4 is done. Congratulations! You've finished the Python crash course, part 1.**

---

## Before you go home

### 1. Fill in your learning log

Your learning log lives in your website repository from Monday, not in the course. That's a different repository, in a different folder. In the terminal:

```bash
cd ~/code/YOUR-USERNAME.github.io
code .
```

In the VS Code window that opens, click `LEARNING-LOG.md` and add this underneath your Monday section:

```markdown
## Day 2
- What I did today:
- What I learned:
- What confused me:
- One question for my supervisor:
```

Fill it in honestly, especially the part about what confused you. I'll read it. Then, in a terminal in **that** window:

```bash
git add LEARNING-LOG.md
git commit -m "Add Day 2 to learning log"
git push
```

> ✓ **You'll know it worked when** you can see your Day 2 section in `LEARNING-LOG.md` on GitHub, at **github.com/YOUR-USERNAME/YOUR-USERNAME.github.io**.

Git always works on the repository of the folder you're in. That's why you had to `cd` into the website folder before committing your log.

### 2. Make sure all your work is pushed

Go back to the course folder and run two last checks:

```bash
cd ~/code/DMSU-Interns/day-02-python-basics
python check.py
git status
```

`git status` should look like this, with your own branch name:

```text
On branch chikondi
Your branch is up to date with 'origin/chikondi'.

nothing to commit, working tree clean
```

If it doesn't:

| `git status` says | It means | Do this |
|---|---|---|
| `On branch main` | You're on the wrong branch | Look up "The brackets in the terminal show (main)" in [Git and GitHub](#git-and-github) |
| `Changes not staged for commit` or `Untracked files`, with file names in red | You changed files but didn't commit them | `git add` each file, then `git commit -m "..."` and `git push` |
| `Your branch is ahead of 'origin/chikondi' by 2 commits` | You committed, but didn't push | `git push` |

### 3. Go through the checklist

If you can tick everything here, you've had a great day:

- [ ] `python --version` prints a version number starting with `Python 3`
- [ ] I accepted the invitation, cloned **DMSU-Interns**, and made my own branch
- [ ] The brackets in the terminal show **my branch name**, not `main`
- [ ] `python check.py` shows **PASS** for exercises 1 to 8 (and 9, if you got that far)
- [ ] When I choose my branch on GitHub, I can see my commits, one for each exercise
- [ ] `git status` says `nothing to commit, working tree clean`
- [ ] I added Day 2 to my learning log and pushed it

---

## Finished early?

1. **Help first.** Check whether anyone near you is stuck, and help them. Don't give them the answer. Ask questions like "What does the error say?" or "What do you think this line does?". Explaining something to someone else is one of the best ways to learn it properly yourself.
2. **Try the challenge.** Open `challenge.py`. It's a mini project that uses everything you learned today. It isn't checked by `check.py`, so there's no single right answer. Commit and push it as you go:

```bash
git add challenge.py
git commit -m "Work on the challenge"
git push
```

3. **Play with your exercises.** Copy one into your playground and change it. Could the times table go up to 20? Could the password program give up after 3 wrong tries? (Do this in the playground, so that your real exercises keep passing.)
4. **More Git practice.** Go back to **learngitbranching.js.org**, and try the next levels after the Introduction Sequence.

---

## Tomorrow: getting new work

When I add new work, I put it on the `main` branch. Your branch doesn't get it automatically, so you bring it in yourself. You'll do this at the start of every day:

1. **Make sure all your work is pushed.** Run `git status` and check that it says `nothing to commit`.
2. **Make sure you're on your branch.** The brackets should show your name. If they don't, type `git switch YOUR-NAME`.
3. Download the newest work, mix it into your branch, and push the result:

```bash
cd ~/code/DMSU-Interns
git fetch
git merge --no-edit origin/main
git push
```

| Command | What it does |
|---|---|
| `git fetch` | Downloads the latest news from GitHub, including my new commits on `main`. It doesn't change any of your files yet. |
| `git merge --no-edit origin/main` | Mixes the new work from `main` into your branch. `--no-edit` stops Git from opening an editor to ask you for a message. |
| `git push` | Sends the result up to your branch on GitHub. |

> ✓ **You'll know it worked when** a folder for the new day appears in VS Code, and all your own work is still there.

> [!NOTE]
> Please don't edit files that you weren't asked to change, like this README or `check.py`. If I update one of them later and you've changed it too, Git can't mix the two changes together by itself. That's called a **merge conflict**. If `git merge` ever says `CONFLICT`, type `git merge --abort` to undo it, and tell me.

---

## Quick reference

### Python

| Code | What it does |
|---|---|
| `print("Hi", name)` | Shows things on the screen, with spaces between them |
| `# comment` | A note for humans. Python skips it. |
| `name = "Thoko"` | Puts a value into a variable |
| `+  -  *  /` | Add, subtract, multiply, divide |
| `//  %  **` | Whole-number divide, remainder, power |
| `f"Hello {name}"` | An f-string: puts values inside text |
| `text.upper()` `text.lower()` `text.title()` | Capitals, lowercase, Title Case |
| `len(x)` | How long a string or list is |
| `x[0]` | The first item or letter (counting starts at 0) |
| `input("Question? ")` | Asks the user something. **Always gives you text.** |
| `int("25")` / `float("38.2")` | Turns text into a whole number / a decimal number |
| `round(3.14159, 1)` | Rounds to 1 decimal place: `3.1` |
| `if ...:` `elif ...:` `else:` | Makes decisions. Don't forget the colons. |
| `==  !=  <  >  <=  >=` | Equal, not equal, less, greater, less or equal, greater or equal |
| `for i in range(1, 11):` | Repeats with `i` going 1, 2, ... 10 (stops before 11) |
| `for item in my_list:` | Goes through a list one item at a time |
| `while condition:` | Repeats as long as the condition is true |
| `[1, 2, 3]` | A list |
| `my_list.append(4)` | Adds to the end of a list |
| `max()` `min()` `sum()` | Biggest, smallest, total of a list |
| `def name(parameters):` | Defines a function |
| `return value` | Hands an answer back from a function |

### Terminal and Git

| Command | What it does |
|---|---|
| `python --version` | Shows which version of Python you have |
| `python` | Starts the Python REPL. Leave it with `exit()`. |
| `python file.py` | Runs a Python program |
| `python check.py` | Checks all of today's exercises |
| `python check.py 4` | Checks exercise 4 and explains any problems |
| `cd day-02-python-basics` | Goes into today's folder |
| `git clone URL` | Downloads a repository from GitHub |
| `git switch -c YOUR-NAME` | Makes a new branch and switches to it (only once) |
| `git switch YOUR-NAME` | Switches to a branch that already exists |
| `git branch` | Lists your branches. The one with a `*` is the one you're on. |
| `git status` | Shows which branch you're on and what has changed. Use it often! |
| `git add file.py` | Puts a change in the box, ready to commit |
| `git commit -m "message"` | Saves a snapshot with a message |
| `git push -u origin YOUR-NAME` | Puts a new branch on GitHub (only once) |
| `git push` | Sends your commits to GitHub |
| `git fetch` | Downloads the latest news from GitHub, without changing your files |
| `git merge --no-edit origin/main` | Mixes my new work from `main` into your branch |
| `git log --oneline` | Lists your commits. Press `q` to leave it. |

Keyboard shortcuts: **Up arrow** brings back the last command, **Tab** finishes a file or folder name for you, **Ctrl+C** stops a program that's running, and **Ctrl+Shift+X** opens Extensions in VS Code.

---

## If something goes wrong

Something will go wrong today. That's completely normal. Before anything else, **read the error message slowly**, because it often tells you exactly what the problem is. If that doesn't help, find your problem below. Still stuck after 20 minutes? Ask your partner, then the group.

### Installing Python

| What's happening | What to try |
|---|---|
| `python --version` says `command not found`, or `Python was not found`, or the Microsoft Store opens | Close VS Code completely and open it again, then try again. Still not working? Click **Start**, search for **Manage app execution aliases** and open it. Turn **On** every item called **Python (default)** or **Python install manager**. If you see other items called `python.exe` or `python3.exe` (for example, from **App Installer**), turn those **Off**. Close VS Code completely, open it again and try again. |
| It still doesn't work after that | Try typing `py --version` instead. If that works, just type `py` instead of `python` for the rest of the day (for example, `py check.py`). |
| The Microsoft Store won't open, or isn't allowed on your laptop | Go to **python.org/downloads** and click the big yellow download button. Open the file it downloads and click **Install**. Then carry on from part 5 of Step 1. |
| You're not allowed to install anything at all | Ask IT for help. While you wait, use GitHub Codespaces. See [Working in your browser instead](#working-in-your-browser-instead) below. |
| It asks for an administrator password | Click **No** or **Cancel**. You don't need administrator rights for anything today. |
| You typed `python` and nothing happens, with no `>>>` | Press `Ctrl+C`, then try `python -i`. If that doesn't help either, try `winpty python`. |
| You get a `>>>` when you didn't want one | You typed `python` on its own, without a file name. Type `exit()` to leave, then type the full command, like `python ex01_hello.py`. |

### Working in your browser instead

If you can't get Python onto your laptop, you can do the whole day in your web browser with **GitHub Codespaces**. It gives you VS Code, a terminal, Git and Python, all ready to go.

1. Do Step 3 (accept the invitation) as normal.
2. On **github.com/samiemphamba/DMSU-Interns**, click the green **Code** button, click the **Codespaces** tab, then **Create codespace on main**.
3. Wait a minute or two. A version of VS Code opens in your browser, with a terminal at the bottom, already inside the repository. You don't need to clone anything.
4. In the terminal, make your branch and put it on GitHub, just like in Step 4: type `git switch -c YOUR-NAME`, then `git push -u origin YOUR-NAME`. (If you already made your branch on a laptop, type `git fetch` and then `git switch YOUR-NAME` instead.)
5. Type `cd day-02-python-basics`, and carry on from Step 5. Everything works the same, including `git push`.
6. For your learning log, open `LEARNING-LOG.md` on GitHub, click the **pencil** icon to edit it, and click **Commit changes** when you've finished.
7. **At the end of the day, stop your codespace.** Go to **github.com/codespaces**, click the **...** next to your codespace and choose **Stop codespace**. It's free up to a monthly limit, so don't leave it running.

### Git and GitHub

| What's happening | What to try |
|---|---|
| `git clone` says `Repository not found` | You haven't accepted the invitation yet (Step 3), or you signed in with a different GitHub account. Accept the invitation and try again. Also check that the link is exactly `https://github.com/samiemphamba/DMSU-Interns.git` |
| `git push` says `Permission denied` or `403` | Same as the row above: check that you accepted the invitation, with the GitHub account I invited. |
| The brackets in the terminal show `(main)` | You're on my branch, not yours. Type `git switch YOUR-NAME` |
| You made commits while you were on `main` | **Don't push.** Type `git switch YOUR-NAME`, then `git merge main`. That copies those commits onto your branch. Then `git push`, and tell me, so I can tidy up. |
| You pushed to `main` by mistake | Tell me straight away, and don't do anything else on `main`. I'll fix it. |
| `git switch` says `invalid reference` or `did not match any file(s) known to git` | The branch name is spelt differently. Type `git branch -a` to see every branch, and copy the spelling exactly. |
| `git switch -c` says `a branch named '...' already exists` | You've already made your branch. Type `git switch YOUR-NAME`, without the `-c` |
| `git push` says `has no upstream branch` | Type `git push -u origin YOUR-NAME` instead. You only need the `-u` once. |
| `git push` says `rejected` and `fetch first` | GitHub has commits on your branch that your laptop doesn't have, for example because you also worked in Codespaces. Type `git pull --no-rebase --no-edit`, then `git push` again. |
| `git merge` or `git pull` says `CONFLICT` | Type `git merge --abort` to undo it, and tell me. |
| An editor opens with a message about a merge | That's fine. Git is asking you to confirm. If it's a VS Code tab, close the tab. If the screen is full of `~` signs, press `Esc`, type `:wq` and press Enter. |
| `fatal: not a git repository` | You're in the wrong folder. Type `cd ~/code/DMSU-Interns/day-02-python-basics` and try again. |
| `nothing to commit` when you were expecting changes | Make sure Auto Save is on, or press `Ctrl+S`. Then run `git status` again. |
| `git commit` opened a strange editor | You forgot the `-m "message"` part. If it opened as a VS Code tab, type a message on the first line, save and close the tab. If the screen is full of `~` signs, press `Esc`, type `:wq` and press Enter. |
| It asks for a password, or says `Authentication failed` | Choose **Sign in with your browser** when the window pops up. If no window appears, run `git config --global credential.helper manager` and push again. |
| `git log` filled the screen and won't go away | Press `q`. |

### Running programs

| What's happening | What to try |
|---|---|
| `can't open file '...ex01_hello.py': [Errno 2] No such file or directory` | You're in the wrong folder. Type `cd ~/code/DMSU-Interns/day-02-python-basics`, then `ls` to check that you can see the exercise files. |
| The program runs, but it does the old thing, not what you just changed | You didn't save. Turn on **File → Auto Save**, or press `Ctrl+S`. A white dot on a file's tab at the top means it isn't saved. |
| The program is waiting and nothing happens | It's probably waiting for you to type something, because of an `input()`. Type an answer and press Enter. Or it's stuck in a loop, so press `Ctrl+C`. |
| The terminal fills up with the same line over and over | A loop that never ends. Press `Ctrl+C` to stop it. Check what is supposed to change inside the loop, so that it can end. |
| The terminal looks a mess | Type `clear` and press Enter. |

### Python error messages

Remember: read the **last line** first. It tells you what went wrong. The lines above it tell you where.

| Error | What it usually means | What to try |
|---|---|---|
| `SyntaxError` | Python can't understand a line, because it isn't written in proper Python | Look for a missing quote `"`, bracket `)`, or colon `:`. Check the line it points to, **and the line above it**. |
| `SyntaxError: unterminated string literal` | A string is missing its closing quote | Add the missing `"` |
| `SyntaxError: '(' was never closed` | A bracket is missing | Count the brackets. Every `(` needs a `)`. |
| `SyntaxError: expected ':'` | Missing colon | Add `:` to the end of the `if`, `elif`, `else`, `for`, `while` or `def` line |
| `SyntaxError: invalid character '“'` | Curly "smart" quotes, usually copied from Word or WhatsApp | Delete them and type normal straight quotes `"` in VS Code |
| `IndentationError: expected an indented block` | The line after an `if`, `for`, `while` or `def` isn't indented | Press `Tab` at the start of that line to indent it 4 spaces |
| `IndentationError: unexpected indent` | A line is indented when it shouldn't be | Press `Shift+Tab` to un-indent it, so it lines up with the lines around it |
| `NameError: name 'x' is not defined` | Python doesn't know that name | Check the spelling and the capitals. Make sure you created the variable before you used it. If it's text, put quotes around it. |
| `TypeError: can only concatenate str (not "int") to str` | You tried to `+` text and a number together | Use an f-string: `f"Age: {age}"`. Or turn the text into a number with `int()`. |
| `TypeError: '>=' not supported between instances of 'str' and 'float'` | You compared text with a number | You probably forgot `float()` or `int()` around `input()` |
| `ValueError: invalid literal for int() with base 10: '38.2'` | `int()` was given something that isn't a whole number | Use `float()` for numbers with decimals |
| `ZeroDivisionError: division by zero` | You divided by zero | Check the number you're dividing by |
| `IndexError: list index out of range` | You asked for a position in a list that doesn't exist | Remember that a list of 3 items has positions 0, 1 and 2, but not 3 |
| `AttributeError: 'str' object has no attribute 'uppercase'` | That tool doesn't exist (or is spelt differently) | Check the spelling: it's `.upper()` |

### check.py

| What's happening | What to try |
|---|---|
| It starts with **WARNING: you're on the main branch!** | Type `git switch YOUR-NAME` before you commit anything. If you've already made commits on `main`, see [Git and GitHub](#git-and-github). |
| It says **NOT YET**, but your output looks right to you | Look really carefully at the `Expected:` and `You have:` lines. The `^` points at the first character that's different. It's usually a space, a full stop, a capital letter, or a `!`. Computers are very fussy! |
| It says **NOT STARTED** | Your program doesn't print anything yet. Did you write your code in the right file? Is it saved? |
| It says **ERROR** | Your program crashed. Run `python check.py` with the exercise number to see the error message and a tip about it. |
| It says **STUCK** | Your program didn't finish within 5 seconds. Usually that's a `while` loop that never ends. Run the program yourself, and press `Ctrl+C` if it gets stuck. |
| It says **MISSING** | It can't find the exercise file. Has it been renamed or moved? It must stay in `day-02-python-basics`, with exactly the same name. |
| Exercise 9 says `returned None` | Your function doesn't `return` anything. Did you use `print()` instead of `return`? Did you delete `pass`? |
| It says it typed some answers, then your program asked for more | Your program calls `input()` more times than the exercise asks for. Count them. |

*You've got this. See you soon!*
