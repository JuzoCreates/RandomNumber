import tkinter as tk
from tkinter import ttk, messagebox
import random
import time

class NumberGuesserApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔮 Magic Number Guesser")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        self.setup_ui()
        
        # Game variables
        self.low = 0
        self.high = 100
        self.attempts = 0
        self.guess_history = []
        
    def setup_ui(self):
        # Styles
        style = ttk.Style()
        style.configure("TFrame", background="#f0f0f0")
        style.configure("TLabel", background="#f0f0f0", font=("Arial", 11))
        style.configure("TButton", font=("Arial", 10), padding=5)
        
        # Main frame
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header = ttk.Label(
            main_frame, 
            text="🔮 Magic Number Guesser (0-100)", 
            font=("Arial", 14, "bold"),
            justify=tk.CENTER
        )
        header.pack(pady=10)
        
        # Output area
        self.output_text = tk.Text(
            main_frame, 
            height=10, 
            width=50,
            font=("Consolas", 10),
            bg="#fff",
            relief=tk.FLAT,
            padx=10,
            pady=10
        )
        self.output_text.pack(pady=10)
        self.output_text.insert(tk.END, "Think of a number from 0 to 100, and I will guess it!\n\n")
        self.output_text.config(state=tk.DISABLED)
        
        # Buttons
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(pady=10)
        
        self.high_btn = ttk.Button(
            btn_frame, 
            text="↑ Too high (H)", 
            command=lambda: self.process_guess('h'),
            state=tk.DISABLED
        )
        self.high_btn.grid(row=0, column=0, padx=5)
        
        self.low_btn = ttk.Button(
            btn_frame, 
            text="↓ Too low (L)", 
            command=lambda: self.process_guess('l'),
            state=tk.DISABLED
        )
        self.low_btn.grid(row=0, column=1, padx=5)
        
        self.correct_btn = ttk.Button(
            btn_frame, 
            text="✓ Correct! (C)", 
            command=lambda: self.process_guess('c'),
            state=tk.DISABLED
        )
        self.correct_btn.grid(row=0, column=2, padx=5)
        
        # Start button
        self.start_btn = ttk.Button(
            main_frame, 
            text="Start Game", 
            command=self.start_game
        )
        self.start_btn.pack(pady=10)
        
        # Key bindings
        self.root.bind('<h>', lambda e: self.process_guess('h'))
        self.root.bind('<l>', lambda e: self.process_guess('l'))
        self.root.bind('<c>', lambda e: self.process_guess('c'))
        
    def start_game(self):
        """Starts a new game"""
        self.low = 0
        self.high = 100
        self.attempts = 0
        self.guess_history = []
        
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, "Think of a number from 0 to 100...\n")
        self.output_text.insert(tk.END, "I will try to guess it!\n\n")
        self.output_text.config(state=tk.DISABLED)
        
        self.start_btn.config(state=tk.DISABLED)
        self.high_btn.config(state=tk.NORMAL)
        self.low_btn.config(state=tk.NORMAL)
        self.correct_btn.config(state=tk.NORMAL)
        
        self.make_guess()
    
    def make_guess(self):
        """Makes the next guess"""
        self.attempts += 1
        guess = (self.low + self.high) // 2
        self.guess_history.append(guess)
        
        self.output_text.config(state=tk.NORMAL)
        self.output_text.insert(tk.END, f"Attempt #{self.attempts}: I think it's... ")
        self.output_text.insert(tk.END, f"{guess}\n", "guess")
        self.output_text.insert(tk.END, "Is that correct? (H/L/C)\n\n")
        self.output_text.see(tk.END)
        self.output_text.config(state=tk.DISABLED)
        
        self.current_guess = guess
    
    def process_guess(self, response):
        """Processes the user's feedback"""
        if response == 'c':
            self.output_text.config(state=tk.NORMAL)
            self.output_text.insert(tk.END, "🎉 Yay! I guessed it!\n")
            self.output_text.insert(tk.END, f"Attempts needed: {self.attempts}\n")
            self.output_text.insert(tk.END, f"My guesses: {' → '.join(map(str, self.guess_history))}\n\n")
            self.output_text.config(state=tk.DISABLED)
            
            self.high_btn.config(state=tk.DISABLED)
            self.low_btn.config(state=tk.DISABLED)
            self.correct_btn.config(state=tk.DISABLED)
            self.start_btn.config(state=tk.NORMAL)
            
        elif response == 'h':
            self.high = self.current_guess - 1
            self.output_text.config(state=tk.NORMAL)
            self.output_text.insert(tk.END, "→ Too high, got it...\n\n")
            self.output_text.config(state=tk.DISABLED)
            self.make_guess()
            
        elif response == 'l':
            self.low = self.current_guess + 1
            self.output_text.config(state=tk.NORMAL)
            self.output_text.insert(tk.END, "→ Too low, got it...\n\n")
            self.output_text.config(state=tk.DISABLED)
            self.make_guess()
        
        if self.low > self.high:
            self.output_text.config(state=tk.NORMAL)
            self.output_text.insert(tk.END, "🤔 Hmm... You confused me!\n")
            self.output_text.insert(tk.END, f"My guesses: {' → '.join(map(str, self.guess_history))}\n\n")
            self.output_text.config(state=tk.DISABLED)
            
            self.high_btn.config(state=tk.DISABLED)
            self.low_btn.config(state=tk.DISABLED)
            self.correct_btn.config(state=tk.DISABLED)
            self.start_btn.config(state=tk.NORMAL)

if __name__ == "__main__":
    root = tk.Tk()
    app = NumberGuesserApp(root)
    
    # Configure text tags
    app.output_text.tag_config("guess", foreground="blue", font=("Consolas", 10, "bold"))
    
    root.mainloop()
