import tkinter
import tkinter as tk
from tkinter import messagebox



root = tk.Tk()
root.title("ATM GUI Project")
root.geometry("600x600")
root.resizable(False, False)
root.configure(bg="darkblue")

BG = "darkblue"
WHITE = "white"
BLUE = "blue"

# Demo ATM PIN and balance
correct_pin = "2007"
balance = 10000.0




pin_frame = tk.Frame(root, bg=BG)
home_frame = tk.Frame(root, bg=BG)
deposit_frame = tk.Frame(root, bg=BG)
withdraw_frame = tk.Frame(root, bg=BG)




def show_page(page):
    pin_frame.place_forget()
    home_frame.place_forget()
    deposit_frame.place_forget()
    withdraw_frame.place_forget()

    page.place(x=0, y=0, width=600, height=600)




tk.Label(
    pin_frame,
    text="BANK OF INDIA",
    font=("Arial", 22, "bold"),
    fg=WHITE,
    bg=BG
).place(x=180, y=70)

tk.Label(
    pin_frame,
    text="Welcome to ATM",
    font=("Arial", 16),
    fg=WHITE,
    bg=BG
).place(x=205, y=140)

tk.Label(
    pin_frame,
    text="Enter your PIN",
    font=("Arial", 14),
    fg=WHITE,
    bg=BG
).place(x=220, y=210)

pin_entry = tk.Entry(
    pin_frame,
    font=("Arial", 18),
    show="*",
    justify="center"
)
pin_entry.place(x=170, y=250, width=260, height=40)


def check_pin():
    pin = pin_entry.get()

    if pin == correct_pin:
        pin_entry.delete(0, tk.END)
        show_page(home_frame)
    else:
        messagebox.showerror(
            "Invalid PIN",
            "Wrong PIN! Please try again."
        )
        pin_entry.delete(0, tk.END)
        pin_entry.focus_set()


tk.Button(
    pin_frame,
    text="Login",
    font=("Arial", 12, "bold"),
    command=check_pin
).place(x=240, y=320, width=120, height=40)

pin_entry.bind("<Return>", lambda event: check_pin())


tk.Label(
    home_frame,
    text="BANK OF INDIA",
    font=("Arial", 22, "bold"),
    fg=WHITE,
    bg=BG
).place(x=160, y=40)

tk.Label(
    home_frame,
    text="Welcome, REYA SRI",
    font=("Arial", 16),
    fg=WHITE,
    bg=BG
).place(x=175, y=100)


def open_balance():
    messagebox.showinfo(
        "Account Balance",
        f"Your balance is Rs. {balance:.2f}"
    )


tk.Button(
    home_frame,
    text="Deposit",
    font=("Arial", 14, "bold"),
    command=lambda: show_page(deposit_frame)
).place(x=60, y=180, width=210, height=70)

tk.Button(
    home_frame,
    text="Withdraw",
    font=("Arial", 14, "bold"),
    command=lambda: show_page(withdraw_frame)
).place(x=330, y=180, width=210, height=70)

tk.Button(
    home_frame,
    text="Check Balance",
    font=("Arial", 12),
    command=open_balance
).place(x=60, y=280, width=210, height=60)

tk.Button(
    home_frame,
    text="Logout",
    font=("Arial", 12),
    command=lambda: show_page(pin_frame)
).place(x=330, y=280, width=210, height=60)




tk.Label(
    deposit_frame,
    text="BANK OF INDIA",
    font=("Arial", 20, "bold"),
    fg=WHITE,
    bg=BG
).place(x=165, y=45)

tk.Label(
    deposit_frame,
    text="DEPOSIT AMOUNT",
    font=("Arial", 18, "bold"),
    fg=WHITE,
    bg=BG
).place(x=175, y=130)

deposit_entry = tk.Entry(
    deposit_frame,
    font=("Arial", 18),
    justify="center"
)
deposit_entry.place(x=155, y=190, width=290, height=45)


def confirm_deposit():
    global balance

    amount_text = deposit_entry.get().strip()

    try:
        amount = float(amount_text)

        if not amount.is_integer() or amount <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Amount",
            "Enter a valid positive whole number."
        )
        return

    balance += amount

    messagebox.showinfo(
        "Deposit Successful",
        f"Deposited Rs. {amount:.2f}\n"
        f"New balance: Rs. {balance:.2f}"
    )

    deposit_entry.delete(0, tk.END)
    show_page(home_frame)


tk.Button(
    deposit_frame,
    text="Confirm",
    font=("Arial", 12, "bold"),
    command=confirm_deposit
).place(x=310, y=270, width=130, height=45)

tk.Button(
    deposit_frame,
    text="Cancel / Back",
    font=("Arial", 12),
    command=lambda: show_page(home_frame)
).place(x=155, y=270, width=130, height=45)


def reya():
    messagebox.showinfo(
        "Reya SRI",
       f"Reya Balance: Rs. {balance:.2f}"
)

tk.Button(
    deposit_frame,
    text="Reya Balance",
    font=("Arial", 12),
    command=lambda: reya()
).place(x=225, y=330, width=130, height=45)




deposit_entry.delete(0, tk.END)
show_page(home_frame)




tk.Label(
    withdraw_frame,
    text="BANK OF INDIA",
    font=("Arial", 20, "bold"),
    fg=WHITE,
    bg=BG
).place(x=165, y=35)

tk.Label(
    withdraw_frame,
    text="REYA SRI",
    font=("Arial", 12),
    fg=WHITE,
    bg=BG
).place(x=35, y=90)

tk.Label(
    withdraw_frame,
    text="Enter amount you wish to withdraw",
    font=("Arial", 15, "bold"),
    fg=WHITE,
    bg=BG
).place(x=55, y=140)

withdraw_entry = tk.Entry(
    withdraw_frame,
    font=("Arial", 18),
    justify="center"
)
withdraw_entry.place(x=155, y=200, width=290, height=45)


def confirm_withdraw():
    global balance

    amount_text = withdraw_entry.get().strip()

    try:
        amount = float(amount_text)

        if not amount.is_integer() or amount <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Amount",
            "Enter a valid positive whole number."
        )
        return

    if amount > balance:
        messagebox.showerror(
            "Insufficient Balance",
            "You do not have enough balance."
        )
        return

    balance -= amount

    messagebox.showinfo(
        "Withdrawal Successful",
        f"Withdrawn Rs. {amount:.2f}\n"
        f"Remaining balance: Rs. {balance:.2f}"
    )

    withdraw_entry.delete(0, tk.END)
    show_page(home_frame)


tk.Button(
    withdraw_frame,
    text="Cancel",
    font=("Arial", 12),
    command=lambda: show_page(home_frame)
).place(x=155, y=280, width=130, height=45)

tk.Button(
    withdraw_frame,
    text="Confirm",
    font=("Arial", 12, "bold"),
    command=confirm_withdraw
).place(x=310, y=280, width=130, height=45)

tk.Label(
    withdraw_frame,
    text="Available denominations: Rs. 500, Rs. 200\n"
         "Demo project only",
    font=("Arial", 10),
    fg=WHITE,
    bg=BG,
    justify="center"
).place(x=100, y=370, width=400)




show_page(pin_frame)

root.mainloop()
