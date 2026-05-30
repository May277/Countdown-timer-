import tkinter as tk
from tkinter import messagebox
import random


class NumberGuessingApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Number Guessing — My App')
        self.geometry('420x300')
        self.resizable(False, False)
        self.configure(bg='#1f2937')

        self.min_value = 1
        self.max_value = 100
        self.max_attempts = 7

        self._build_ui()
        self.reset_game()

    def _build_ui(self):
        header = tk.Label(self, text='Number Guessing Game', bg='#111827', fg='white',
                          font=('Segoe UI', 16, 'bold'), padx=10, pady=10)
        header.place(x=10, y=10, width=400)

        info_frame = tk.Frame(self, bg='#1f2937')
        info_frame.place(x=10, y=60, width=400, height=80)

        self.range_label = tk.Label(info_frame, text='', bg='#1f2937', fg='white',
                                    font=('Segoe UI', 10))
        self.range_label.pack(anchor='w', pady=(0, 6), padx=8)

        self.attempts_label = tk.Label(info_frame, text='', bg='#1f2937', fg='#9ca3af',
                                       font=('Segoe UI', 9))
        self.attempts_label.pack(anchor='w', padx=8)

        entry_frame = tk.Frame(self, bg='#111827')
        entry_frame.place(x=10, y=150, width=400, height=70)

        self.guess_var = tk.StringVar()
        self.guess_entry = tk.Entry(entry_frame, textvariable=self.guess_var,
                                    font=('Segoe UI', 14), justify='center')
        self.guess_entry.place(x=20, y=12, width=220, height=40)

        guess_btn = tk.Button(entry_frame, text='Guess', bg='#10b981', fg='white',
                              font=('Segoe UI', 10, 'bold'), command=self.on_guess)
        guess_btn.place(x=255, y=12, width=60, height=40)

        reset_btn = tk.Button(entry_frame, text='Reset', bg='#ef4444', fg='white',
                              font=('Segoe UI', 10, 'bold'), command=self.reset_game)
        reset_btn.place(x=325, y=12, width=60, height=40)

        self.feedback = tk.Label(self, text='', bg='#1f2937', fg='white', font=('Segoe UI', 11))
        self.feedback.place(x=10, y=230, width=400)

        # Bind Enter key
        self.bind('<Return>', lambda e: self.on_guess())

    def reset_game(self):
        self.target = random.randint(self.min_value, self.max_value)
        self.attempts_left = self.max_attempts
        self.guess_var.set('')
        self.feedback.config(text='Good luck! Make a guess.')
        self._update_labels()
        self.guess_entry.config(state='normal')

    def _update_labels(self):
        self.range_label.config(text=f'Guess a number between {self.min_value} and {self.max_value}')
        self.attempts_label.config(text=f'Attempts left: {self.attempts_left}  |  Max attempts: {self.max_attempts}')

    def on_guess(self):
        val = self.guess_var.get().strip()
        if not val:
            return
        try:
            guess = int(val)
        except ValueError:
            messagebox.showwarning('Invalid', 'Please enter a whole number.')
            return

        if guess < self.min_value or guess > self.max_value:
            messagebox.showinfo('Out of range', f'Please enter a number between {self.min_value} and {self.max_value}.')
            return

        self.attempts_left -= 1

        if guess == self.target:
            self.feedback.config(text=f'Correct! The number was {self.target}.')
            messagebox.showinfo('You Win!', f'Congratulations — you guessed the number {self.target}!')
            self.guess_entry.config(state='disabled')
        else:
            hint = 'higher' if guess < self.target else 'lower'
            self.feedback.config(text=f'Nope — try {hint}.')
            if self.attempts_left <= 0:
                messagebox.showinfo('Game Over', f'Out of attempts. The number was {self.target}.')
                self.feedback.config(text=f'Game over. The number was {self.target}.')
                self.guess_entry.config(state='disabled')

        self._update_labels()


if __name__ == '__main__':
    app = NumberGuessingApp()
    app.mainloop()
