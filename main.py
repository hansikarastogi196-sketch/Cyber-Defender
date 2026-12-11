
import tkinter as tk
from tkinter import messagebox

from password_checker import PasswordCheckerFrame
from cyber_quiz import CyberQuizFrame
from phishing_quiz import PhishingQuizFrame
from cyber_tips import TipsFrame
from score_manager import ScoreManager, ScoreManagerFrame


# ---------------- COLORS ----------------

BG = "#100B20"
SIDEBAR = "#18112B"
CARD = "#241839"
PURPLE = "#8B5CF6"
LIGHT_PURPLE = "#C4B5FD"
WHITE = "#FFFFFF"
MUTED = "#B8A9D9"


class CyberDefender:

    def __init__(self, root):

        self.root = root
        self.root.title("Cyber Defender")
        self.root.geometry("1100x720")
        self.root.minsize(850, 600)
        self.root.configure(bg=BG)

        self.score_manager = ScoreManager()

        self.create_layout()
        self.show_dashboard()

    # ---------------- MAIN LAYOUT ----------------

    def create_layout(self):

        self.sidebar = tk.Frame(
            self.root,
            bg=SIDEBAR,
            width=235
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="🛡 CYBER\nDEFENDER",
            font=("Arial", 22, "bold"),
            bg=SIDEBAR,
            fg=WHITE,
            justify="left"
        ).pack(pady=35, padx=20, anchor="w")

        tk.Label(
            self.sidebar,
            text="DIGITAL SAFETY SYSTEM",
            font=("Arial", 9, "bold"),
            bg=SIDEBAR,
            fg=LIGHT_PURPLE
        ).pack(anchor="w", padx=20, pady=(0, 25))

        self.add_nav_button("Dashboard", self.show_dashboard)
        self.add_nav_button(
            "Password Checker",
            lambda: self.show_module(PasswordCheckerFrame)
        )
        self.add_nav_button(
            "Cyber Quiz",
            lambda: self.show_module(CyberQuizFrame)
        )
        self.add_nav_button(
            "Phishing Awareness",
            lambda: self.show_module(PhishingQuizFrame)
        )
        self.add_nav_button(
            "Security Tips",
            lambda: self.show_module(TipsFrame)
        )
        self.add_nav_button(
            "My Scores",
            lambda: self.show_module(ScoreManagerFrame)
        )
        self.add_nav_button("About", self.show_about)

        tk.Button(
            self.sidebar,
            text="✕  Exit Application",
            command=self.exit_app,
            bg="#3B245B",
            fg=WHITE,
            activebackground=PURPLE,
            activeforeground=WHITE,
            relief="flat",
            font=("Arial", 10, "bold"),
            cursor="hand2"
        ).pack(fill="x", padx=15, pady=25)

        # Main content area

        self.content = tk.Frame(
            self.root,
            bg=BG
        )
        self.content.pack(
            side="right",
            fill="both",
            expand=True
        )

    # ---------------- NAVIGATION BUTTONS ----------------

    def add_nav_button(self, text, command):

        tk.Button(
            self.sidebar,
            text="   " + text,
            command=command,
            bg=SIDEBAR,
            fg=WHITE,
            activebackground=CARD,
            activeforeground=LIGHT_PURPLE,
            font=("Arial", 11),
            relief="flat",
            anchor="w",
            padx=12,
            pady=12,
            cursor="hand2"
        ).pack(fill="x", padx=10, pady=3)

    # ---------------- CLEAR CONTENT ----------------

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    # ---------------- MODULE NAVIGATION ----------------

    def show_module(self, module_class):

        self.clear_content()

        module = module_class(
            self.content,
            self
        )
        module.pack(fill="both", expand=True)

    # ---------------- DASHBOARD ----------------

    def show_dashboard(self):

        self.clear_content()

        container = tk.Frame(
            self.content,
            bg=BG
        )
        container.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        tk.Label(
            container,
            text="Welcome, Cyber Defender! 🛡",
            font=("Arial", 25, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w")

        tk.Label(
            container,
            text="Learn. Identify. Protect. Stay Safe Online.",
            font=("Arial", 12),
            bg=BG,
            fg=LIGHT_PURPLE
        ).pack(anchor="w", pady=8)

        # Welcome card

        welcome = tk.Frame(
            container,
            bg=CARD,
            padx=20,
            pady=20
        )
        welcome.pack(fill="x", pady=25)

        tk.Label(
            welcome,
            text="Your Digital Safety Journey Starts Here",
            font=("Arial", 17, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(anchor="w")

        tk.Label(
            welcome,
            text=(
                "Explore cybersecurity concepts, test your knowledge "
                "and learn how to stay protected online."
            ),
            font=("Arial", 11),
            bg=CARD,
            fg=MUTED,
            wraplength=650,
            justify="left"
        ).pack(anchor="w", pady=10)

        tk.Label(
            container,
            text="EXPLORE MODULES",
            font=("Arial", 15, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w", pady=10)

        modules = [
            ("🔐 Password Checker", "Check password strength",
             PasswordCheckerFrame),

            ("🧠 Cyber Quiz", "Test your knowledge",
             CyberQuizFrame),

            ("📩 Phishing Awareness", "Identify suspicious messages",
             PhishingQuizFrame),

            ("💡 Security Tips", "Learn online safety",
             TipsFrame),

            ("🏆 My Scores", "View your performance",
             ScoreManagerFrame)
        ]

        grid = tk.Frame(container, bg=BG)
        grid.pack(fill="both", expand=True)

        for index, (title, description, module) in enumerate(modules):

            card = tk.Frame(
                grid,
                bg=CARD,
                padx=15,
                pady=15,
                highlightbackground="#493366",
                highlightthickness=1
            )

            card.grid(
                row=index // 2,
                column=index % 2,
                padx=10,
                pady=10,
                sticky="nsew"
            )

            tk.Label(
                card,
                text=title,
                font=("Arial", 14, "bold"),
                bg=CARD,
                fg=WHITE
            ).pack(anchor="w")

            tk.Label(
                card,
                text=description,
                font=("Arial", 10),
                bg=CARD,
                fg=MUTED
            ).pack(anchor="w", pady=10)

            tk.Button(
                card,
                text="Open Module →",
                command=lambda m=module: self.show_module(m),
                bg=PURPLE,
                fg=WHITE,
                activebackground=LIGHT_PURPLE,
                relief="flat",
                font=("Arial", 10, "bold"),
                cursor="hand2",
                padx=10,
                pady=6
            ).pack(anchor="w")

        grid.grid_columnconfigure(0, weight=1)
        grid.grid_columnconfigure(1, weight=1)

    # ---------------- SCORE SAVING ----------------

    def save_score(self, quiz_name, score, total):

        self.score_manager.add_score(
            quiz_name,
            score,
            total
        )

        messagebox.showinfo(
            "Score Saved",
            "Your quiz result has been saved successfully!"
        )

    # ---------------- ABOUT ----------------

    def show_about(self):

        self.clear_content()

        frame = tk.Frame(
            self.content,
            bg=BG,
            padx=35,
            pady=40
        )
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text="About Cyber Defender 🛡",
            font=("Arial", 25, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w", pady=15)

        description = (
            "Cyber Defender is a Python-based educational application "
            "designed to improve cybersecurity awareness.\n\n"
            "It provides password strength checking, cybersecurity "
            "quizzes, phishing awareness activities, safety tips "
            "and quiz score tracking.\n\n"
            "Developed as a B.Tech CSE second-year mini project."
        )

        tk.Label(
            frame,
            text=description,
            font=("Arial", 13),
            bg=BG,
            fg=LIGHT_PURPLE,
            justify="left",
            wraplength=650
        ).pack(anchor="w", pady=20)

    # ---------------- EXIT ----------------

    def exit_app(self):

        answer = messagebox.askyesno(
            "Exit",
            "Are you sure you want to exit Cyber Defender?"
        )

        if answer:
            self.root.destroy()


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    root = tk.Tk()

    app = CyberDefender(root)

    root.mainloop()
