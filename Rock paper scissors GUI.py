
# ==========================================
# ROCK PAPER SCISSORS GAME
# ==========================================
# Topics:
# Random Module | Functions | Loops
# Conditional Statements | Tkinter GUI

from tkinter import *
from tkinter import messagebox
import random

# ==========================================
# PART 1 - CREATE MAIN WINDOW
# ==========================================

window = Tk()
window.title("Rock Paper Scissors Game")
window.geometry("650x550")
window.config(bg="#202A44")
window.resizable(False, False)

# ==========================================
# PART 2 - GAME VARIABLES
# ==========================================

choices = ["Rock", "Paper", "Scissors"]

player_score = 0
computer_score = 0

# ==========================================
# PART 3 - GAME FUNCTION
# ==========================================

def play_game(player_choice):

    global player_score, computer_score

    computer_choice = random.choice(choices)

    player_label.config(text="You: " + player_choice)
    computer_label.config(text="Computer: " + computer_choice)

    if player_choice == computer_choice:
        result_label.config(text="IT'S A DRAW!", fg="#FFD166")

    elif (
        (player_choice == "Rock" and computer_choice == "Scissors") or
        (player_choice == "Paper" and computer_choice == "Rock") or
        (player_choice == "Scissors" and computer_choice == "Paper")
    ):
        result_label.config(text="YOU WIN!", fg="#06D6A0")
        player_score += 1

    else:
        result_label.config(text="COMPUTER WINS!", fg="#EF476F")
        computer_score += 1

    score_label.config(
        text=f"Your Score: {player_score}     Computer Score: {computer_score}"
    )

# ==========================================
# PART 4 - RESET FUNCTION
# ==========================================

def reset_game():

    global player_score, computer_score

    player_score = 0
    computer_score = 0

    player_label.config(text="You: -")
    computer_label.config(text="Computer: -")
    result_label.config(text="Make Your Move!", fg="white")

    score_label.config(
        text="Your Score: 0     Computer Score: 0"
    )

# ==========================================
# PART 5 - TITLE
# ==========================================

title_label = Label(
    window,
    text="ROCK PAPER SCISSORS",
    font=("Arial", 23, "bold"),
    bg="#202A44",
    fg="#FFD166"
)
title_label.pack(pady=25)

# ==========================================
# PART 6 - INSTRUCTIONS
# ==========================================

instruction_label = Label(
    window,
    text="Choose your move and challenge the computer!",
    font=("Arial", 12),
    bg="#202A44",
    fg="white"
)
instruction_label.pack(pady=10)

# ==========================================
# PART 7 - PLAYER CHOICE BUTTONS
# ==========================================

button_frame = Frame(window, bg="#202A44")
button_frame.pack(pady=25)

rock_button = Button(
    button_frame,
    text="🪨 ROCK",
    font=("Arial", 13, "bold"),
    width=12,
    bg="#457B9D",
    fg="white",
    command=lambda: play_game("Rock")
)
rock_button.grid(row=0, column=0, padx=8)

paper_button = Button(
    button_frame,
    text="📄 PAPER",
    font=("Arial", 13, "bold"),
    width=12,
    bg="#457B9D",
    fg="white",
    command=lambda: play_game("Paper")
)
paper_button.grid(row=0, column=1, padx=8)

scissors_button = Button(
    button_frame,
    text="✂ SCISSORS",
    font=("Arial", 13, "bold"),
    width=12,
    bg="#457B9D",
    fg="white",
    command=lambda: play_game("Scissors")
)
scissors_button.grid(row=0, column=2, padx=8)

# ==========================================
# PART 8 - DISPLAY CHOICES SIDE BY SIDE
# ==========================================

choice_frame = Frame(window, bg="#202A44")
choice_frame.pack(pady=25)

player_label = Label(
    choice_frame,
    text="You: -",
    font=("Arial", 16, "bold"),
    bg="#202A44",
    fg="#06D6A0",
    width=18
)
player_label.grid(row=0, column=0, padx=10)

computer_label = Label(
    choice_frame,
    text="Computer: -",
    font=("Arial", 16, "bold"),
    bg="#202A44",
    fg="#EF476F",
    width=18
)
computer_label.grid(row=0, column=1, padx=10)

# ==========================================
# PART 9 - DISPLAY WINNER
# ==========================================

result_label = Label(
    window,
    text="Make Your Move!",
    font=("Arial", 20, "bold"),
    bg="#202A44",
    fg="white"
)
result_label.pack(pady=20)

# ==========================================
# PART 10 - DISPLAY SCORE
# ==========================================

score_label = Label(
    window,
    text="Your Score: 0     Computer Score: 0",
    font=("Arial", 14, "bold"),
    bg="#202A44",
    fg="#FFD166"
)
score_label.pack(pady=15)

# ==========================================
# PART 11 - RESET BUTTON
# ==========================================

reset_button = Button(
    window,
    text="🔄 RESET GAME",
    font=("Arial", 13, "bold"),
    width=18,
    bg="#E76F51",
    fg="white",
    command=reset_game
)
reset_button.pack(pady=20)

# ==========================================
# PART 12 - EXIT BUTTON
# ==========================================

exit_button = Button(
    window,
    text="EXIT",
    font=("Arial", 11, "bold"),
    width=12,
    bg="#6C757D",
    fg="white",
    command=window.destroy
)
exit_button.pack()

# ==========================================
# PART 13 - RUN THE GAME
# ==========================================

window.mainloop()
