# MADE BY KAIF TARASAGAR
import tkinter as tk
from tkinter import ttk
import random, time, threading
# MADE BY KAIF TARASAGAR
class RPSGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Rock Paper Scissors Pro")
        self.root.geometry("500x650")
        self.root.resizable(True, True)


        self.style = ttk.Style()
        self.current_theme = "light"
        self.set_theme("light")

        self.wins, self.losses, self.draws = 0, 0, 0

        self.theme_btn = tk.Button(root, text="🌙 Dark Mode", command=self.toggle_theme,
                                   font=("Arial", 10), bg="white", fg="black")
        self.theme_btn.place(relx=0.95, rely=0.02, anchor="ne")
# MADE BY KAIF TARASAGAR
        self.title_label = tk.Label(root, text="✊ ✋ ✌ Rock Paper Scissors",
                                    font=("Arial", 22, "bold"), bg=self.bg_color, fg=self.fg_color)
        self.title_label.pack(pady=20)

        self.diff_label = tk.Label(root, text="🎯 Select Difficulty:",# MADE BY KAIF TARASAGAR
                                   font=("Arial", 12, "bold"), bg=self.bg_color, fg=self.fg_color)
        self.diff_label.pack()
        self.difficulty = tk.StringVar(value="Medium")
        self.diff_menu = ttk.Combobox(root, textvariable=self.difficulty,
                                      values=["Easy", "Medium", "Hard"],
                                      state="readonly", font=("Arial", 11), width=12)
        self.diff_menu.pack(pady=5)# MADE BY KAIF TARASAGAR

        frame = tk.Frame(root, bg=self.bg_color)
        frame.pack(pady=20)
        self.create_button(frame, "✊ Rock", "#0d6efd", "white", 0, "Rock")
        self.create_button(frame, "✋ Paper", "#198754", "white", 1, "Paper")
        self.create_button(frame, "✌ Scissors", "#ffc107", "black", 2, "Scissors")# MADE BY KAIF TARASAGAR
        self.progress = ttk.Progressbar(root, length=320, mode="determinate")
        self.progress.pack(pady=15)
        self.emoji_label = tk.Label(root, text="", font=("Arial", 50), bg=self.bg_color)
        self.emoji_label.pack(pady=5)
# MADE BY KAIF TARASAGAR
        self.result_label = tk.Label(root, text="Make your move!",
                                     font=("Arial", 16, "bold"), bg=self.bg_color, fg="blue")
        self.result_label.pack(pady=15)
# MADE BY KAIF TARASAGAR
        self.score_frame = tk.Frame(root, bg=self.card_bg, relief="ridge", bd=2)
        self.score_frame.pack(pady=15, ipadx=10, ipady=10)
        self.score_label = tk.Label(self.score_frame, text=self.get_score_text(),
                                    font=("Arial", 14, "bold"), bg=self.card_bg, fg=self.fg_color, justify="left")
        self.score_label.pack()
# MADE BY KAIF TARASAGAR
        self.reset_btn = tk.Button(root, text="♻ Reset", font=("Arial", 14, "bold"),
                                   bg="#dc3545", fg="white", relief="raised", command=self.reset)
        self.reset_btn.pack(pady=20)
# MADE BY KAIF TARASAGAR
        self.animate_progress_bar()

    def set_theme(self, mode):
        if mode == "dark":
            self.bg_color = "#212529"
            self.fg_color = "white"
            self.card_bg = "#343a40"
            self.style.theme_use("clam")
            self.style.configure("TProgressbar", thickness=20,
                                 troughcolor="#495057", background="#17a2b8")
        else:
            self.bg_color = "#f8f9fa"
            self.fg_color = "#212529"
            self.card_bg = "#e9ecef"
            self.style.theme_use("clam")
            self.style.configure("TProgressbar", thickness=20,
                                 troughcolor="#dee2e6", background="#0d6efd")
# MADE BY KAIF TARASAGAR
        self.root.config(bg=self.bg_color)

    def toggle_theme(self):
        if self.current_theme == "light":
            self.current_theme = "dark"
            self.theme_btn.config(text="☀ Light Mode", bg="#343a40", fg="white")
            self.set_theme("dark")
        else:
            self.current_theme = "light"
            self.theme_btn.config(text="🌙 Dark Mode", bg="white", fg="black")
            self.set_theme("light")
# MADE BY KAIF TARASAGAR
        self.title_label.config(bg=self.bg_color, fg=self.fg_color)
        self.diff_label.config(bg=self.bg_color, fg=self.fg_color)
        self.result_label.config(bg=self.bg_color)
        self.emoji_label.config(bg=self.bg_color)
        self.score_frame.config(bg=self.card_bg)
        self.score_label.config(bg=self.card_bg, fg=self.fg_color)

    def create_button(self, parent, text, bg, fg, col, choice):
        btn = tk.Button(parent, text=text, font=("Arial", 16, "bold"),
                        width=10, bg=bg, fg=fg, relief="ridge",# MADE BY KAIF TARASAGAR
                        command=lambda: self.start_game(choice))
        btn.grid(row=0, column=col, padx=6)
        btn.bind("<Enter>", lambda e: btn.config(bg="black", fg="white"))
        btn.bind("<Leave>", lambda e: btn.config(bg=bg, fg=fg))
# MADE BY KAIF TARASAGAR
    def start_game(self, user_choice):
        threading.Thread(target=self.play_with_progress, args=(user_choice,), daemon=True).start()

    def play_with_progress(self, user_choice):# MADE BY KAIF TARASAGAR
        self.progress["value"] = 0
        for _ in range(20):
            time.sleep(0.05)
            self.progress["value"] += 5
            self.root.update_idletasks()# MADE BY KAIF TARASAGAR
        self.play(user_choice)

    def play(self, user_choice):
        comp_choice = self.get_computer_choice(user_choice)
        if user_choice == comp_choice:# MADE BY KAIF TARASAGAR
            result, color, emoji = f"🤝 Draw! Both chose {user_choice}", "orange", "🤝"
            self.draws += 1
        elif (user_choice == "Rock" and comp_choice == "Scissors") or \
             (user_choice == "Paper" and comp_choice == "Rock") or \
             (user_choice == "Scissors" and comp_choice == "Paper"):
            result, color, emoji = f"🎉 You Win! {user_choice} beats {comp_choice}", "green", "🎉"
            self.wins += 1# MADE BY KAIF TARASAGAR
        else:
            result, color, emoji = f"💀 You Lose! {comp_choice} beats {user_choice}", "red", "💀"
            self.losses += 1

        self.result_label.config(text=result, fg=color)
        self.score_label.config(text=self.get_score_text())
        self.animate_emoji(emoji)
# MADE BY KAIF TARASAGAR
    def animate_emoji(self, emoji):
        self.emoji_label.config(text=emoji)
        self.root.after(2000, lambda: self.emoji_label.config(text=""))

    def get_computer_choice(self, user_choice):
        mode = self.difficulty.get()# MADE BY KAIF TARASAGAR
        if mode == "Easy":
            return random.choice(["Rock", "Paper", "Scissors"])
        elif mode == "Medium":
            return random.choice(["Rock", "Paper", "Scissors"])
        else:  # MADE BY KAIF TARASAGAR
            return {"Rock": "Paper", "Paper": "Scissors", "Scissors": "Rock"}[user_choice]

    def get_score_text(self):
        return f"🏆 Scoreboard\n✔ Wins: {self.wins}\n❌ Losses: {self.losses}\n➖ Draws: {self.draws}"# MADE BY KAIF TARASAGAR

    def reset(self):# MADE BY KAIF TARASAGAR
        self.wins = self.losses = self.draws = 0
        self.result_label.config(text="Game reset! Make your move.", fg="blue")
        self.score_label.config(text=self.get_score_text())
        self.progress["value"] = 0
        self.emoji_label.config(text="")

    def animate_progress_bar(self):
        colors = ["#0d6efd", "#6610f2", "#20c997", "#ffc107", "#dc3545"]
        def loop():
            while True:
                for c in colors:# MADE BY KAIF TARASAGAR
                    self.style.configure("TProgressbar", background=c)
                    time.sleep(0.5)# MADE BY KAIF TARASAGAR
        threading.Thread(target=loop, daemon=True).start()


# MADE BY KAIF TARASAGAR
root = tk.Tk()
app = RPSGame(root)
root.mainloop()# MADE BY KAIF TARASAGAR


                                        #-- MADE BY KAIF TARASAGAR 
                                               
                                         # https://www.linkedin.com/in/kaif-tarasgar-0b5425326/
                                              
                                         # https://x.com/Kaif_T_200