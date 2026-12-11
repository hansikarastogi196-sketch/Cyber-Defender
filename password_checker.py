
import tkinter as tk
import re


BG = "#100B20"
CARD = "#241839"
PURPLE = "#8B5CF6"
WHITE = "#FFFFFF"
LIGHT = "#C4B5FD"


class PasswordCheckerFrame(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent, bg=BG)

        self.password_visible = False

        self.create_interface()

    # ---------------- INTERFACE ----------------

    def create_interface(self):

        tk.Label(
            self,
            text="Password Strength Checker 🔐",
            font=("Arial", 23, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w", padx=30, pady=(30, 10))

        tk.Label(
            self,
            text="Check how strong your password is.",
            font=("Arial", 12),
            bg=BG,
            fg=LIGHT
        ).pack(anchor="w", padx=30, pady=5)

        card = tk.Frame(
            self,
            bg=CARD,
            padx=25,
            pady=25
        )
        card.pack(fill="x", padx=30, pady=25)

        tk.Label(
            card,
            text="Enter Your Password",
            font=("Arial", 13, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(anchor="w", pady=10)

        self.password_entry = tk.Entry(
            card,
            font=("Arial", 14),
            bg="#332448",
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            show="*"
        )
        self.password_entry.pack(
            fill="x",
            ipady=10,
            pady=8
        )

        tk.Button(
            card,
            text="Show / Hide Password",
            command=self.toggle_password,
            bg="#493366",
            fg=WHITE,
            relief="flat",
            cursor="hand2"
        ).pack(anchor="w", pady=8)

        tk.Button(
            card,
            text="CHECK STRENGTH",
            command=self.check_password,
            bg=PURPLE,
            fg=WHITE,
            activebackground="#A78BFA",
            relief="flat",
            font=("Arial", 11, "bold"),
            cursor="hand2",
            padx=15,
            pady=10
        ).pack(anchor="w", pady=15)

        self.result_label = tk.Label(
            card,
            text="Your result will appear here.",
            font=("Arial", 15, "bold"),
            bg=CARD,
            fg=LIGHT
        )
        self.result_label.pack(anchor="w", pady=10)

        # Progress bar

        self.progress = tk.Canvas(
            card,
            height=15,
            bg="#493366",
            highlightthickness=0
        )
        self.progress.pack(fill="x", pady=10)

        self.progress.create_rectangle(
            0, 0, 0, 15,
            fill=PURPLE,
            outline="",
            tags="bar"
        )

        self.suggestions = tk.Label(
            card,
            text="",
            font=("Arial", 11),
            bg=CARD,
            fg=LIGHT,
            justify="left",
            wraplength=650
        )
        self.suggestions.pack(anchor="w", pady=10)

        tk.Label(
            self,
            text=(
                "Privacy: Your password is checked locally and "
                "is never stored by this application."
            ),
            font=("Arial", 10),
            bg=BG,
            fg=LIGHT
        ).pack(anchor="w", padx=30)

    # ---------------- SHOW / HIDE ----------------

    def toggle_password(self):

        self.password_visible = not self.password_visible

        if self.password_visible:
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

    # ---------------- CHECK PASSWORD ----------------

    def check_password(self):

        password = self.password_entry.get()

        if not password:
            self.result_label.config(
                text="Please enter a password.",
                fg="#F87171"
            )
            self.suggestions.config(text="")
            return

        checks = {
            "At least 8 characters": len(password) >= 8,
            "At least one uppercase letter": bool(
                re.search(r"[A-Z]", password)
            ),
            "At least one lowercase letter": bool(
                re.search(r"[a-z]", password)
            ),
            "At least one number": bool(
                re.search(r"[0-9]", password)
            ),
            "At least one special character": bool(
                re.search(r"[^A-Za-z0-9]", password)
            )
        }

        score = sum(checks.values())

        # Determine strength

        if len(password) >= 12 and score == 5:
            strength = "Strong"
            color = "#4ADE80"

        elif len(password) >= 8 and score >= 3:
            strength = "Medium"
            color = "#FACC15"

        else:
            strength = "Weak"
            color = "#F87171"

        self.result_label.config(
            text=f"Password Strength: {strength}",
            fg=color
        )

        # Update progress bar

        self.progress.update_idletasks()

        width = self.progress.winfo_width()

        if width <= 1:
            width = 500

        percentage = score / 5

        self.progress.delete("bar")

        self.progress.create_rectangle(
            0,
            0,
            width * percentage,
            15,
            fill=color,
            outline="",
            tags="bar"
        )

        # Generate suggestions

        suggestions = []

        for condition, passed in checks.items():

            symbol = "✓" if passed else "✗"

            suggestions.append(
                f"{symbol} {condition}"
            )

        if strength != "Strong":
            suggestions.append(
                "\nSuggestion: Use a longer, unique password "
                "with a mix of letters, numbers and symbols."
            )
        else:
            suggestions.append(
                "\nGood work! Keep using unique passwords "
                "for different accounts."
            )

        self.suggestions.config(
            text="\n".join(suggestions)
        )
