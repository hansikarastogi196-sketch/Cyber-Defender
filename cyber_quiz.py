
import tkinter as tk
import json
import random
from tkinter import messagebox


BG = "#100B20"
CARD = "#241839"
PURPLE = "#8B5CF6"
WHITE = "#FFFFFF"
LIGHT = "#C4B5FD"


class CyberQuizFrame(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent, bg=BG)

        self.app = app
        self.questions = []
        self.current = 0
        self.score = 0
        self.answered = False
        self.selected = tk.IntVar(value=-1)

        self.load_questions()
        self.create_interface()

    # ---------------- LOAD QUESTIONS ----------------

    def load_questions(self):

        try:
            with open(
                "questions.json",
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)
                self.questions = data["cyber_quiz"]

            random.shuffle(self.questions)

        except (OSError, json.JSONDecodeError, KeyError, TypeError):
            messagebox.showerror(
                "Error",
                "Unable to load cybersecurity questions."
            )

    # ---------------- INTERFACE ----------------

    def create_interface(self):

        tk.Label(
            self,
            text="Cybersecurity Quiz 🧠",
            font=("Arial", 23, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w", padx=30, pady=25)

        self.progress_label = tk.Label(
            self,
            text="",
            font=("Arial", 12, "bold"),
            bg=BG,
            fg=LIGHT
        )
        self.progress_label.pack(anchor="w", padx=30)

        self.card = tk.Frame(
            self,
            bg=CARD,
            padx=25,
            pady=25
        )
        self.card.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        self.question_label = tk.Label(
            self.card,
            text="",
            font=("Arial", 15, "bold"),
            bg=CARD,
            fg=WHITE,
            wraplength=650,
            justify="left"
        )
        self.question_label.pack(anchor="w", pady=15)

        self.options_frame = tk.Frame(
            self.card,
            bg=CARD
        )
        self.options_frame.pack(fill="x")

        self.feedback = tk.Label(
            self.card,
            text="",
            font=("Arial", 11),
            bg=CARD,
            fg=LIGHT,
            wraplength=650,
            justify="left"
        )
        self.feedback.pack(anchor="w", pady=15)

        self.next_button = tk.Button(
            self.card,
            text="SUBMIT ANSWER",
            command=self.check_answer,
            bg=PURPLE,
            fg=WHITE,
            relief="flat",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=10,
            cursor="hand2"
        )
        self.next_button.pack(anchor="w", pady=10)

        if self.questions:
            self.show_question()
        else:
            self.question_label.config(
                text="No questions available."
            )
            self.next_button.config(state="disabled")

    # ---------------- SHOW QUESTION ----------------

    def show_question(self):

        if self.current >= len(self.questions):
            self.show_result()
            return

        self.answered = False
        self.selected.set(-1)

        question = self.questions[self.current]

        self.progress_label.config(
            text=f"Question {self.current + 1} of {len(self.questions)}"
        )

        self.question_label.config(
            text=question["question"]
        )

        for widget in self.options_frame.winfo_children():
            widget.destroy()

        for index, option in enumerate(question["options"]):

            tk.Radiobutton(
                self.options_frame,
                text=option,
                variable=self.selected,
                value=index,
                font=("Arial", 11),
                bg=CARD,
                fg=WHITE,
                selectcolor="#493366",
                activebackground=CARD,
                activeforeground=LIGHT,
                wraplength=600,
                justify="left"
            ).pack(anchor="w", pady=8)

        self.feedback.config(text="")

        self.next_button.config(
            text="SUBMIT ANSWER",
            command=self.check_answer,
            state="normal"
        )

    # ---------------- CHECK ANSWER ----------------

    def check_answer(self):

        if self.answered:

            self.current += 1
            self.show_question()
            return

        if self.selected.get() == -1:

            messagebox.showwarning(
                "Select Answer",
                "Please select an option first."
            )
            return

        question = self.questions[self.current]

        if self.selected.get() == question["answer"]:

            self.score += 1

            feedback = "✓ Correct Answer!"

            color = "#4ADE80"

        else:

            correct = question["options"][question["answer"]]

            feedback = f"✗ Incorrect. Correct answer: {correct}"

            color = "#F87171"

        self.feedback.config(
            text=feedback + "\n\n" + question["explanation"],
            fg=color
        )

        self.answered = True

        self.next_button.config(
            text="NEXT QUESTION →"
        )

    # ---------------- RESULT ----------------

    def show_result(self):

        self.card.destroy()

        total = len(self.questions)

        percentage = round(
            (self.score / total) * 100,
            2
        )

        tk.Label(
            self,
            text="Quiz Completed! 🏆",
            font=("Arial", 25, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(pady=40)

        tk.Label(
            self,
            text=f"Your Score: {self.score}/{total}",
            font=("Arial", 22, "bold"),
            bg=BG,
            fg=LIGHT
        ).pack(pady=10)

        tk.Label(
            self,
            text=f"Percentage: {percentage}%",
            font=("Arial", 17),
            bg=BG,
            fg=WHITE
        ).pack(pady=10)

        if percentage >= 80:
            performance = "Excellent cybersecurity knowledge!"
        elif percentage >= 50:
            performance = "Good effort! Keep learning."
        else:
            performance = "Keep practising and improve your knowledge."

        tk.Label(
            self,
            text=performance,
            font=("Arial", 13),
            bg=BG,
            fg=LIGHT
        ).pack(pady=15)

        try:
            self.app.save_score(
                "Cybersecurity Quiz",
                self.score,
                total
            )
        except (OSError, ValueError):
            messagebox.showerror(
                "Save Error",
                "Your score could not be saved."
            )

        tk.Button(
            self,
            text="BACK TO DASHBOARD",
            command=self.app.show_dashboard,
            bg=PURPLE,
            fg=WHITE,
            relief="flat",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=10
        ).pack(pady=20)
