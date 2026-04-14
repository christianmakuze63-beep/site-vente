import tkinter as tk
from tkinter import *

# Initialisation de la fenêtre
root = Tk()
root.title("La Calculatrice")
root.geometry("570x680")
root.resizable(False, False)
root.configure(bg="black")

# Zone d'affichage
entry_var = StringVar()
entry_display = Entry(root, textvariable=entry_var, font=("arial", 30), bd=10, relief=RIDGE, justify=RIGHT)
entry_display.place(x=1, y=35, width=568, height=80)

# Classe pour la logique de la calculatrice
class Calculator:
    def __init__(self):
        self.expression = ""

    def append(self, value):
        self.expression += str(value)
        entry_var.set(self.expression)

    def clear(self):
        self.expression = ""
        entry_var.set("")

    def backspace(self):
        self.expression = self.expression[:-1]
        entry_var.set(self.expression)

    def calculate(self):
        try:
            result = str(eval(self.expression))  # Évaluation sécurisée
            entry_var.set(result)
            self.expression = result
        except:
            entry_var.set("Erreur")
            self.expression = ""

calc = Calculator()

# Création des boutons avec leur action
buttons = [
    ("MC", 0, 180), ("MR", 120, 180), ("M+", 240, 180), ("M-", 360, 180), ("Mv", 480, 180),
    ("%", 0, 250), ("CE", 140, 250, calc.clear), ("C", 280, 250, calc.clear), ("⌫", 420, 250, calc.backspace),
    ("1/x", 0, 320), ("x²", 140, 320), ("√x", 280, 320), ("÷", 420, 320, lambda: calc.append("/")),
    ("7", 0, 390, lambda: calc.append(7)), ("8", 140, 390, lambda: calc.append(8)), 
    ("9", 280, 390, lambda: calc.append(9)), ("×", 420, 390, lambda: calc.append("*")),
    ("4", 0, 460, lambda: calc.append(4)), ("5", 140, 460, lambda: calc.append(5)), 
    ("6", 280, 460, lambda: calc.append(6)), ("-", 420, 460, lambda: calc.append("-")),
    ("1", 0, 530, lambda: calc.append(1)), ("2", 140, 530, lambda: calc.append(2)), 
    ("3", 280, 530, lambda: calc.append(3)), ("+", 420, 530, lambda: calc.append("+")),
    ("±", 0, 600), ("0", 140, 600, lambda: calc.append(0)), 
    (".", 280, 600, lambda: calc.append(".")), ("=", 420, 600, calc.calculate),
]

for text, x, y, *action in buttons:
    action = action[0] if action else lambda t=text: calc.append(t)
    Button(root, text=text, width=7, height=1, bg="white" if text != "=" else "blue",
           font=("arial", 20, "bold"), bd=1, fg="black" if text != "=" else "white",
           command=action).place(x=x, y=y)

root.mainloop()

