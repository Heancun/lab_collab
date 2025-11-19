"""
COVID-19 Diagnosis Expert System
Using: tkinter (GUI) + clipspy (CLIPS Expert System)
Author: <your name>

Requirements:
    pip install clipspy
"""

import tkinter as tk
from tkinter import messagebox
from clipspy import Environment


# -------------------------------------------------------------
# Setup CLIPS Expert System Environment
# -------------------------------------------------------------
env = Environment()

# Define a template for symptoms
env.build("""
(deftemplate symptom
   (slot fever)
   (slot cough)
   (slot sore_throat)
)
""")

# Rule 1: High COVID-19 likelihood
env.build("""
(defrule covid-high-risk
   (symptom (fever yes) (cough yes) (sore_throat yes))
   =>
   (assert (diagnosis "High chance of COVID-19. Please consult a doctor immediately."))
)
""")

# Rule 2: Mild symptoms only
env.build("""
(defrule covid-low-risk
   (symptom (fever no) (cough yes))
   =>
   (assert (diagnosis "Mild symptoms detected. Monitor your condition."))
)
""")

# Fallback rule
env.build("""
(defrule no-covid
   (symptom (fever no) (cough no) (sore_throat no))
   =>
   (assert (diagnosis "No COVID-19 symptoms detected."))
)
""")


# -------------------------------------------------------------
# Diagnosis Logic
# -------------------------------------------------------------
def diagnose():
    env.reset()

    fever_val = "yes" if fever_var.get() == 1 else "no"
    cough_val = "yes" if cough_var.get() == 1 else "no"
    throat_val = "yes" if throat_var.get() == 1 else "no"

    # Assert the user's symptoms into CLIPS
    env.assert_string(
        f'(symptom (fever {fever_val}) (cough {cough_val}) (sore_throat {throat_val}))'
    )

    env.run()

    # Retrieve diagnosis
    diagnosis = "No diagnosis found."

    for fact in env.facts():
        if fact.template.name == "diagnosis":
            diagnosis = fact.slots["__data"][0]
            break

    messagebox.showinfo("Diagnosis Result", diagnosis)


# -------------------------------------------------------------
# GUI Setup
# -------------------------------------------------------------
root = tk.Tk()
root.title("COVID-19 Expert System")
root.geometry("350x260")

title = tk.Label(root, text="COVID-19 Diagnosis Expert System",
                 font=("Arial", 14, "bold"))
title.pack(pady=10)

fever_var = tk.IntVar()
cough_var = tk.IntVar()
throat_var = tk.IntVar()

tk.Checkbutton(root, text="Fever", variable=fever_var).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Cough", variable=cough_var).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Sore Throat", variable=throat_var).pack(anchor="w", padx=20)

tk.Button(root, text="Diagnose", command=diagnose,
          bg="lightblue", font=("Arial", 12)).pack(pady=20)

root.mainloop()
