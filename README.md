# my-coding-assignments
Daily Python exercises and assignments from my AI/ML learning journey. Each folder contains the original problem instructions, my thought process, challenges faced, and the final code. Focused practice to build core programming fundamentals.
# Day 3 – Working with Dictionaries (Books)

## 📘 The Exercise Instructions
Create a dictionary of 3 books. Each book has a **title**, **author**, and **year**.  
Then:
- Print the author of the second book.
- Print the year of the third book.

## 🧠 My Approach
- I created a nested dictionary where the outer keys are `"book_1"`, `"book_2"`, `"book_3"`.
- Each book’s value is another dictionary with keys `"author"`, `"title"`, `"year"`.
- To access the author of the second book: `books["book_2"]["author"]`
- To access the year of the third book: `books["book_3"]["year"]`
- I used `print()` to display both results.

## 🚧 Challenges I Faced
- Remembering that dictionaries use **square brackets** `[]` and **quotes** for keys.
- Making sure the nesting was correct (no missing commas or braces).
- Understanding that `"year"` could be stored as a string or integer – I kept it as a string for simplicity.

## ✅ What I Learned
- How to create and access **nested dictionaries**.
- That dictionaries are **ordered** in modern Python (so `"book_1"` stays first).
- How to retrieve specific values by chaining keys.

## 🖥️ How to Run My Code
```bash
python main.py
