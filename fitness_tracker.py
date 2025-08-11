# -*- coding: utf-8 -*-
"""
Created on Fri Jul 18 09:42:26 2025
@author: saira
"""

import tkinter as tk
from tkinter import messagebox
import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt

# GUI Setup
window = tk.Tk()
window.title("Fitness Tracker")
window.geometry("400x500")

# Entries
tk.Label(window, text="Steps:").pack()
steps_entry = tk.Entry(window)
steps_entry.pack()

tk.Label(window, text="Workout Time (min):").pack()
workout_entry = tk.Entry(window)
workout_entry.pack()

tk.Label(window, text="Calories Burned:").pack()
calories_entry = tk.Entry(window)
calories_entry.pack()

# Save data
def save_data():
    date = datetime.now().strftime('%Y-%m-%d')
    steps = steps_entry.get()
    workout = workout_entry.get()
    calories = calories_entry.get()

    conn = sqlite3.connect('fitness.db')
    c = conn.cursor()
    c.execute("INSERT INTO fitness_log VALUES (?, ?, ?, ?)", (date, steps, workout, calories))
    conn.commit()
    conn.close()
    messagebox.showinfo("Saved", "Your fitness data has been saved!")

# Summary
def show_summary():
    conn = sqlite3.connect('fitness.db')
    c = conn.cursor()
    c.execute("SELECT * FROM fitness_log")
    rows = c.fetchall()
    conn.close()

    summary = ""
    for row in rows:
        summary += f"Date: {row[0]}, Steps: {row[1]}, Workout: {row[2]} min, Calories: {row[3]}\n"
    messagebox.showinfo("Summary", summary)

# Graph
def show_graph():
    conn = sqlite3.connect('fitness.db')
    c = conn.cursor()
    c.execute("SELECT date, steps FROM fitness_log")
    data = c.fetchall()
    conn.close()

    dates = [row[0] for row in data]
    steps = [int(row[1]) for row in data]

    plt.plot(dates, steps, marker='o')
    plt.title('Steps Over Time')
    plt.xlabel('Date')
    plt.ylabel('Steps')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Weekly average
def weekly_average():
    conn = sqlite3.connect('fitness.db')
    c = conn.cursor()
    c.execute("SELECT AVG(steps), AVG(workout_time), AVG(calories) FROM fitness_log")
    avg = c.fetchone()
    conn.close()

    messagebox.showinfo("Weekly Averages", f"Steps: {avg[0]:.2f}\nWorkout: {avg[1]:.2f} min\nCalories: {avg[2]:.2f}")

# Clear all
def clear_all():
    conn = sqlite3.connect('fitness.db')
    c = conn.cursor()
    c.execute("DELETE FROM fitness_log")
    conn.commit()
    conn.close()
    messagebox.showinfo("Cleared", "All data deleted!")

# Buttons
tk.Button(window, text="Submit", command=save_data).pack(pady=5)
tk.Button(window, text="View Summary", command=show_summary).pack(pady=5)
tk.Button(window, text="Show Steps Graph", command=show_graph).pack(pady=5)
tk.Button(window, text="Show Weekly Average", command=weekly_average).pack(pady=5)
tk.Button(window, text="Clear All Data", command=clear_all).pack(pady=5)

window.mainloop()