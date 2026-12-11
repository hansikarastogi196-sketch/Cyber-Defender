
import tkinter as tk


BG = "#100B20"
CARD = "#241839"
WHITE = "#FFFFFF"
LIGHT = "#C4B5FD"


class TipsFrame(tk.Frame):

    def __init__(self, parent, app):

        super().__init__(parent, bg=BG)

        self.create_interface()

    def create_interface(self):

        tk.Label(
            self,
            text="Cybersecurity Tips 💡",
            font=("Arial", 24, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w", padx=30, pady=25)

        tk.Label(
            self,
            text="Follow these practices to stay safe online.",
            font=("Arial", 12),
            bg=BG,
            fg=LIGHT
        ).pack(anchor="w", padx=30)

        tips = [
            (
                "🔐 1. Strong Passwords",
                "Use long, unique passwords for different accounts. "
                "Consider using a trusted password manager."
            ),
            (
                "🛡 2. Multi-Factor Authentication",
                "Enable MFA wherever possible. It adds another "
                "verification step to protect your accounts."
            ),
            (
                "🌐 3. Safe Browsing",
                "Check website addresses carefully. Avoid unknown "
                "links and suspicious downloads."
            ),
            (
                "🔄 4. Software Updates",
                "Keep your operating system, browser and applications "
                "updated to receive important security fixes."
            ),
            (
                "🔒 5. Online Privacy",
                "Share only necessary personal information. Review "
                "the privacy settings of your online accounts."
            ),
            (
                "📩 6. Identify Phishing",
                "Be careful with unexpected messages, urgent requests, "
                "unknown attachments and requests for OTPs."
            ),
            (
                "📶 7. Public Wi-Fi Safety",
                "Avoid sensitive transactions on untrusted networks. "
                "Use secure connections and verify network names."
            ),
            (
                "💾 8. Backup Your Data",
                "Maintain regular backups of important files and "
                "keep a separate copy in a secure location."
            )
        ]

        # Scrollable area

        outer = tk.Frame(self, bg=BG)
        outer.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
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

        content = tk.Frame(
            canvas,
            bg=BG
        )

        content.bind(
            "<Configure>",
            lambda event: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        window_id = canvas.create_window(
            (0, 0),
            window=content,
            anchor="nw"
        )

        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(
                window_id,
                width=event.width
            )
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for title, description in tips:

            card = tk.Frame(
                content,
                bg=CARD,
                padx=20,
                pady=18
            )

            card.pack(
                fill="x",
                pady=8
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
                font=("Arial", 11),
                bg=CARD,
                fg=LIGHT,
                wraplength=650,
                justify="left"
            ).pack(anchor="w", pady=8)
