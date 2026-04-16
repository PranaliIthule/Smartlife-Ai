import tkinter as tk
from tkinter import messagebox
import sqlite3
import random

# DATABASE
con = sqlite3.connect("smartlife.db")
cur = con.cursor()

# CREATE TABLE IF NOT EXISTS (SAFE)
cur.execute("""
CREATE TABLE IF NOT EXISTS data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    study REAL,
    sleep REAL,
    social REAL,
    exercise REAL,
    water REAL,
    fruits TEXT,
    protein TEXT
)
""")

# CHECK & ADD MISSING COLUMNS (IMPORTANT 🔥)
columns = [i[1] for i in cur.execute("PRAGMA table_info(data)")]

def add_column(name, dtype):
    if name not in columns:
        cur.execute(f"ALTER TABLE data ADD COLUMN {name} {dtype}")

add_column("study", "REAL")
add_column("sleep", "REAL")
add_column("social", "REAL")
add_column("exercise", "REAL")
add_column("water", "REAL")
add_column("fruits", "TEXT")
add_column("protein", "TEXT")

con.commit()

# SAFE FLOAT
def safe_float(value):
    try:
        return float(value.strip())
    except:
        return None

# SUBMIT
def submit():
    study = safe_float(entry1.get())
    sleep = safe_float(entry2.get())
    social = safe_float(entry3.get())
    exercise = safe_float(entry4.get())
    water = safe_float(entry5.get())

    if None in (study, sleep, social, exercise, water):
        messagebox.showerror("Error", "Enter valid numbers")
        return

    fruits = entry6.get().strip().lower()
    protein = entry7.get().strip().lower()

    # INSERT SAFE
    cur.execute("""
    INSERT INTO data (study, sleep, social, exercise, water, fruits, protein)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (study, sleep, social, exercise, water, fruits, protein))

    con.commit()

    result = "----- SmartLife AI Report -----\n\n"

    # PRODUCTIVITY
    result += "Productivity:\n"
    if study < 2:
        result += "- Increase study time\n"
    if social > study:
        result += "- Reduce social media\n"

    # WELLBEING
    result += "\nWellbeing:\n"
    if sleep < 6:
        result += "- Improve sleep\n"
    if exercise == 0:
        result += "- Do exercise\n"
    if water < 2:
        result += "- Drink more water\n"
    if fruits == "no":
        result += "- Eat fruits\n"
    if protein == "no":
        result += "- Add protein\n"

    # SCORE
    score = 0
    if study >= 2:
        score += 1
    if sleep >= 6:
        score += 1
    if exercise > 0:
        score += 1
    if water >= 2:
        score += 1

    result += f"\nScore: {score}/4\n"

    if score == 4:
        result += "Excellent 🌟"
    elif score >= 2:
        result += "Good 👍"
    else:
        result += "Needs improvement ⚠"

    # MOTIVATION
    quotes = [
        "✨ Start fresh and move forward",
        "🙏 Stay healthy and peaceful",
        "💪 Small efforts daily = big success",
        "🔥 Never give up"
    ]

    result += "\n\nMotivation:\n" + random.choice(quotes)

    output_label.config(text=result)

# CLEAR
def clear_fields():
    for e in entries:
        e.delete(0, tk.END)
    output_label.config(text="")

# HISTORY
def show_history():
    cur.execute("SELECT study, sleep, social, exercise, water FROM data")
    rows = cur.fetchall()

    if not rows:
        output_label.config(text="No data yet")
        return

    text = "----- Last Entries -----\n\n"
    for row in rows[-5:]:
        text += f"Study:{row[0]} Sleep:{row[1]} Water:{row[4]}\n"

    output_label.config(text=text)

# GUI
root = tk.Tk()
root.title("SmartLife AI")
root.geometry("350x520")

labels = [
    "Study Hours",
    "Sleep Hours",
    "Social Media",
    "Exercise",
    "Water (L)",
    "Fruits (yes/no)",
    "Protein (yes/no)"
]

entries = []

for text in labels:
    tk.Label(root, text=text).pack()
    e = tk.Entry(root)
    e.pack()
    entries.append(e)

entry1, entry2, entry3, entry4, entry5, entry6, entry7 = entries

tk.Button(root, text="Submit", command=submit).pack(pady=5)
tk.Button(root, text="Clear", command=clear_fields).pack(pady=5)
tk.Button(root, text="History", command=show_history).pack(pady=5)

output_label = tk.Label(root, text="", wraplength=300, justify="left")
output_label.pack(pady=10)

root.mainloop()