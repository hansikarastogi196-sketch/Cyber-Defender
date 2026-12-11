
import tkinter as tk
import json
import os
from datetime import datetime


BG = "#100B20"
CARD = "#241839"
PURPLE = "#8B5CF6"
WHITE = "#FFFFFF"
LIGHT = "#C4B5FD"

SCORE_FILE = "scores.json"


class ScoreManager:

    def __init__(self):

        self.scores = self.load_scores()

    # ---------------- LOAD SCORES ----------------

    def load_scores(self):

        if not os.path.exists(SCORE_FILE):
            return []

        try:
            with open(
                SCORE_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

                if isinstance(data, list):
                    return data

                return []

        except (json.JSONDecodeError, OSError):
            return []

    # ---------------- SAVE SCORES ----------------

    def write_scores(self):

        try:
            with open(
                SCORE_FILE,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.scores,
                    file,
                    indent=4
                )

        except OSError:
            raise OSError("Unable to save quiz scores.")

    # ---------------- ADD SCORE ----------------

    def add_score(self, quiz_name, score, total):

        if total <= 0 or score < 0 or score > total:
            raise ValueError("Invalid quiz score.")

        percentage = round(
            (score / total) * 100,
            2
        )

        result = {
            "quiz": quiz_name,
            "score": score,
            "total": total,
            "percentage": percentage,
            "date": datetime.now().strftime(
                "%d-%m-%Y %H:%M"
            )
        }

        self.scores.append(result)

        self.write_scores()

    # ---------------- CALCULATE AVERAGE ----------------

    def get_average(self):

        if not self.scores:
            return 0

        total = sum(
            item["percentage"]
            for item in self.scores
        )

        return round(
            total / len(self.scores),
            2
        )


# ---------------- SCORE DISPLAY FRAME ----------------

class ScoreManagerFrame(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent, bg=BG)

        self.app = app

        self.create_interface()

    def create_interface(self):

        tk.Label(
            self,
            text="My Quiz Scores 🏆",
            font=("Arial", 24, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w", padx=30, pady=25)

        scores = self.app.score_manager.scores

        average = self.app.score_manager.get_average()

        summary = tk.Frame(
            self,
            bg=CARD,
            padx=20,
            pady=20
        )
        summary.pack(fill="x", padx=30)

        tk.Label(
            summary,
            text=f"Total Quizzes Completed: {len(scores)}",
            font=("Arial", 14, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(anchor="w", pady=5)

        tk.Label(
            summary,
            text=f"Average Percentage: {average}%",
            font=("Arial", 14, "bold"),
            bg=CARD,
            fg=LIGHT
        ).pack(anchor="w", pady=5)

        tk.Label(
            self,
            text="PREVIOUS RESULTS",
            font=("Arial", 14, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w", padx=30, pady=20)

        # Scrollable score area

        outer = tk.Frame(self, bg=BG)
        outer.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=5
        )

        canvas = tk.Canvas(
            outer,
            bg=BG,
            highlightthickness=0
        )

        scrollbar = tk.Scrollbar(
            outer,
            orient="vertical",
            command=canvas.yview
        )

        result_frame = tk.Frame(
            canvas,
            bg=BG
        )

        result_frame.bind(
            "<Configure>",
            lambda event: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window(
            (0, 0),
            window=result_frame,
            anchor="nw"
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        if not scores:

            tk.Label(
                result_frame,
                text="No quiz results available yet.",
                font=("Arial", 12),
                bg=BG,
                fg=LIGHT
            ).pack(pady=20)

        else:

            for item in reversed(scores):

                card = tk.Frame(
                    result_frame,
                    bg=CARD,
                    padx=15,
                    pady=15
                )

                card.pack(
                    fill="x",
                    pady=7
                )

                tk.Label(
                    card,
                    text=item.get("quiz", "Quiz"),
                    font=("Arial", 13, "bold"),
                    bg=CARD,
                    fg=WHITE
                ).pack(anchor="w")

                tk.Label(
                    card,
                    text=(
                        f"Score: {item.get('score', 0)}/"
                        f"{item.get('total', 0)}     "
                        f"Percentage: {item.get('percentage', 0)}%"
                    ),
                    font=("Arial", 11),
                    bg=CARD,
                    fg=LIGHT
                ).pack(anchor="w", pady=5)

                tk.Label(
                    card,
                    text=item.get("date", ""),
                    font=("Arial", 9),
                    bg=CARD,
                    fg=LIGHT
                ).pack(anchor="w")
