# Day 2 hints

Stuck on an exercise? Good. Being stuck is where the learning happens.
Try things for a while before you open a hint, and only open one hint at a time.

1. Run your program and read exactly what it prints.
2. Run `python check.py` with the exercise number and read what it says. The **Tip** lines are written for the most common mistakes.
3. Open **Hint 1** below. Try again.
4. Still stuck? Open **Hint 2**, then **Hint 3**. Hint 3 nearly gives you the answer, so save it for last.
5. Stuck for 20 minutes in total? Ask your partner, then the rest of the group.

Click a hint to open it.

---

## Exercise 1: Hello, MLW!

<details>
<summary>Hint 1</summary>

Every `print()` puts one line on the screen. You need three lines, so you need three `print()`s.

</details>

<details>
<summary>Hint 2</summary>

Copy the pattern of the line that's already there: `print(` then your text inside quotes, then `)`.
Each `print()` goes on its own line in the file.

</details>

<details>
<summary>Hint 3</summary>

```python
print("Hello, MLW!")
print("My name is ...")     # put your name here, and keep the full stop
print("...")                # and the last line here
```

</details>

---

## Exercise 2: Counting patients

<details>
<summary>Hint 1</summary>

Make `tuesday` and `wednesday` the same way `monday` was made: the name, then `=`, then the number.

</details>

<details>
<summary>Hint 2</summary>

`total` is the three variables added up with `+`. `average` is `total` divided by `3`.
To print text and a number together, put a comma between them: `print("Some text:", some_variable)`.

</details>

<details>
<summary>Hint 3</summary>

```python
monday = 48
tuesday = ...
wednesday = ...
total = monday + ... + ...
average = total / ...
print("Total patients:", total)
print("Average per day:", ...)
```

</details>

---

## Exercise 3: Tidying up a name

<details>
<summary>Hint 1</summary>

Try things out in a playground file or the REPL first. What do `first_name.title()`, `last_name.title()` and `first_name[0].upper()` give you?

</details>

<details>
<summary>Hint 2</summary>

It helps to make a new variable for the tidy full name, so that you can use it on two different lines:

```python
full_name = f"{first_name.title()} {last_name.title()}"
```

Then use `full_name` inside the f-strings for the first and third lines.

</details>

<details>
<summary>Hint 3</summary>

```python
full_name = f"{first_name.title()} {last_name.title()}"
print(f"Full name: {full_name}")
print(f"Initials: {first_name[0].upper()}.{...}.")
print(f"{full_name} lives in {...}.")
print(f"Letters in first name: {...}")
```

</details>

---

## Exercise 4: How old?

<details>
<summary>Hint 1</summary>

You need two `input()`s, one for each question. Put a space at the end of each question, inside the quotes, so the answer doesn't touch the question mark: `input("What is your name? ")`.

</details>

<details>
<summary>Hint 2</summary>

`input()` gives you text. Wrap it in `int()` to turn it into a number: `born = int(input("What year were you born? "))`.
Then the age is `current_year - born`.

</details>

<details>
<summary>Hint 3</summary>

```python
name = input("What is your name? ")
born = int(input("What year were you born? "))
age = ... - ...
print(f"Hello {name}! You turn {...} this year.")
```

</details>

---

## Exercise 5: Temperature check

<details>
<summary>Hint 1</summary>

Get the temperature with `float(input("Temperature? "))`. Use `float()` rather than `int()`, because temperatures have decimals.

</details>

<details>
<summary>Hint 2</summary>

Check from the top down: is it a fever? If not (`elif`), is it normal? If neither (`else`), it's too low.
"37.5 or higher" is `>= 37.5` in Python. `>` on its own would leave out 37.5 itself.

</details>

<details>
<summary>Hint 3</summary>

```python
temperature = float(input("Temperature? "))
if temperature >= ...:
    print("Result: Fever")
elif temperature >= ...:
    print("Result: ...")
else:
    print("Result: ...")
```

</details>

---

## Exercise 6: Times tables

<details>
<summary>Hint 1</summary>

Ask for the number with `int(input("Which times table? "))`. Then write a `for` loop that counts from 1 to 10.
Remember that `range()` stops just *before* its second number.

</details>

<details>
<summary>Hint 2</summary>

Inside the loop, work out the answer (`number * i`) and print one line with an f-string, like `f"{number} x {i} = {answer}"`.
For the total: `total = 0` goes **before** the loop, `total = total + answer` goes **inside** the loop (indented), and `print(...)` for the total goes **after** the loop (not indented).

</details>

<details>
<summary>Hint 3</summary>

```python
number = int(input("Which times table? "))
total = 0
for i in range(1, ...):
    answer = number * i
    print(f"{number} x {i} = {answer}")
    total = ...
print(f"Total: {total}")
```

</details>

---

## Exercise 7: A list of temperatures

<details>
<summary>Hint 1</summary>

Start with `temperatures.append(36.4)`. After that, `len(temperatures)` should be 9. Print it to make sure.

</details>

<details>
<summary>Hint 2</summary>

Highest, lowest and readings are one-liners with `max()`, `min()` and `len()`.
For the average: `sum(temperatures) / len(temperatures)`, then `round(..., 1)`.
For the fevers: `fevers = 0`, then loop over the list. Inside the loop, use an `if` to check each reading, and add 1 to `fevers` when it's 37.5 or more.

</details>

<details>
<summary>Hint 3</summary>

```python
temperatures.append(36.4)

fevers = 0
for reading in temperatures:
    if reading >= ...:
        fevers = ...

average = sum(temperatures) / len(temperatures)
print(f"Readings: {len(temperatures)}")
print(f"Highest: {...}")
print(f"Lowest: {...}")
print(f"Average: {round(average, 1)}")
print(f"Fevers: {fevers}")
```

</details>

---

## Exercise 8: Password

<details>
<summary>Hint 1</summary>

Ask once **before** the loop. The loop keeps going `while` the guess is wrong (`!=` means "is not equal to"). Inside the loop, say it's wrong and ask **again**.
If you forget to ask again inside the loop, the guess never changes, so the loop never stops.

</details>

<details>
<summary>Hint 2</summary>

For counting: start with `tries = 1` (they've had one go before the loop starts), and add 1 every time they try again inside the loop.
"Welcome!" goes **after** the loop, because you only reach it once the password is right.

</details>

<details>
<summary>Hint 3</summary>

```python
tries = 1
guess = input("Password: ")
while guess != password:
    print("Wrong password, try again.")
    guess = ...
    tries = ...
print(f"Welcome! Tries: {...}")
```

</details>

---

## Exercise 9: BMI calculator

<details>
<summary>Hint 1</summary>

Do one function at a time, and run `python check.py 9` after each one. The first three checks are about `bmi()`, so start there.
Don't forget to delete `pass` and to use `return`, not `print()`.

</details>

<details>
<summary>Hint 2</summary>

- `bmi()`: work out `weight_kg / (height_m * height_m)` and return it rounded with `round(..., 1)`.
- `bmi_category()`: an `if` / `elif` / `elif` / `else`, just like exercise 5, but with `return "Healthy"` (and so on) instead of `print()`.
- `report()`: call `bmi(weight_kg, height_m)` and keep the answer in a variable. Then pass that variable to `bmi_category()`, and build the sentence with an f-string.

</details>

<details>
<summary>Hint 3</summary>

```python
def bmi(weight_kg, height_m):
    return round(weight_kg / (... * ...), 1)


def bmi_category(bmi_value):
    if bmi_value < 18.5:
        return "Underweight"
    elif bmi_value < ...:
        return "Healthy"
    elif ...:
        return ...
    else:
        return ...


def report(name, weight_kg, height_m):
    value = bmi(weight_kg, height_m)
    category = bmi_category(...)
    return f"{name}: BMI {...} ({...})"
```

</details>
