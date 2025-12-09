import tkinter as tk
import random
import string

root = tk.Tk()
root.title("Password Tool")
root.geometry("400x500")
root.configure(bg="#130670")

TEXT_COLOR = "white"
BTN_COLOR = "#090808"
BG_COLOR = "#130670"


user_label = tk.Label(root, text="Enter your password:", fg=TEXT_COLOR, bg=BG_COLOR)
user_label.pack(pady=10)

user_entry = tk.Entry(root, width=40, font=("Arial", 12))
user_entry.pack(pady=10)

strength_label = tk.Label(root, text="", fg="white", bg=BG_COLOR, font=("Arial", 12))

suggestion_label = tk.Label(root, text="", fg="yellow", bg=BG_COLOR, font=("Arial", 10))

password_entry = tk.Entry(root, width=40, font=("Arial", 12))


def check_strength(password):
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)
    score = sum([has_upper, has_lower, has_digit, has_symbol])

    if length >= 8 and score >= 4:
        return "Strong", "green"
    elif length >= 6 and score >= 2:
        return "Medium", "orange"
    else:
        return "Weak", "red"


def generate_strong_password():
    characters = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choice(characters) for _ in range(14))


def check_user_password():
    pwd = user_entry.get().strip()
    if not pwd:
        return

    strength, color = check_strength(pwd)
    strength_label.config(text=f"Strength: {strength}", fg=color)
    strength_label.pack(pady=5)

    if strength == "Strong":
        suggestion_label.config(text="")
        password_entry.pack_forget()
    else:
        strong_pwd = generate_strong_password()
        suggestion_label.config(text=f"Suggested Strong Password:")
        suggestion_label.pack(pady=5)

        password_entry.delete(0, tk.END)
        password_entry.insert(0, strong_pwd)
        password_entry.pack(pady=10)


check_button = tk.Button(root, text="Check Strength", bg=BTN_COLOR, fg=TEXT_COLOR, command=check_user_password)
check_button.pack(pady=10)

root.mainloop()
