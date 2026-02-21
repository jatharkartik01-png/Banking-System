import sqlite3
import sqlite3


def user_panel():
    print(
        """
██╗    ██╗███████╗██╗      ██████╗ ██████╗ ███╗   ███╗███████╗
██║    ██║██╔════╝██║     ██╔════╝██╔═══██╗████╗ ████║██╔════╝
██║ █╗ ██║█████╗  ██║     ██║     ██║   ██║██╔████╔██║█████╗  
██║███╗██║██╔══╝  ██║     ██║     ██║   ██║██║╚██╔╝██║██╔══╝  
╚███╔███╔╝███████╗███████╗╚██████╗╚██████╔╝██║ ╚═╝ ██║███████╗
 ╚══╝╚══╝ ╚══════╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝     ╚═╝╚══════╝

██╗   ██╗███████╗███████╗██████╗ 
██║   ██║██╔════╝██╔════╝██╔══██╗
██║   ██║███████╗█████╗  ██████╔╝
██║   ██║╚════██║██╔══╝  ██╔══██╗
╚██████╔╝███████║███████╗██║  ██║
 ╚═════╝ ╚══════╝╚══════╝╚═╝  ╚═╝╝"""
    )
    print(
        """
1. Deposit
2. Withdraw
3. Transfer
4. View Balance
5. View Transactions
6. Exit"""
    )


DB_NAME = "bank.db"
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()


from database import conn, cursor


def user_panel():
    print(
        """
1. Deposit
2. Withdraw
3. Transfer
4. View Balance
5. View Transactions
6. Exit
"""
    )


from database import conn, cursor


def user_menu(current_user_id):

    while True:
        print(
            """
1. Deposit
2. Withdraw
3. Transfer
4. View Balance
5. View Transactions
6. Exit
"""
        )

        choice = input("Enter your Choice: ")

        if choice == "1":
            deposit(current_user_id)

        elif choice == "2":
            withdraw(current_user_id)

        elif choice == "3":
            transfer(current_user_id)

        elif choice == "4":
            view_balance(current_user_id)

        elif choice == "5":
            view_transactions(current_user_id)

        elif choice == "6":
            print("Logging out...")
            break

        else:
            print("Invalid choice")


def deposit(account_id):
    try:
        amount = int(input("Enter amount: "))

        if amount <= 0:
            print("Invalid amount")
            return

        cursor.execute(
            "UPDATE Account SET Balance = Balance + ? WHERE Account_ID = ?",
            (amount, account_id),
        )

        cursor.execute(
            "INSERT INTO Transactions (Account_ID, Type, Amount) VALUES (?, ?, ?)",
            (account_id, "DEPOSIT", amount),
        )

        conn.commit()
        print("Deposit successful")

    except ValueError:
        print("Invalid input")


def withdraw(account_id):
    try:
        amount = int(input("Enter amount: "))

        cursor.execute(
            "SELECT Balance FROM Account WHERE Account_ID = ?", (account_id,)
        )

        result = cursor.fetchone()

        if result is None:
            print("Account not found")
            return

        if result[0] < amount:
            print("Insufficient Balance")
            return

        cursor.execute(
            "UPDATE Account SET Balance = Balance - ? WHERE Account_ID = ?",
            (amount, account_id),
        )

        cursor.execute(
            "INSERT INTO Transactions (Account_ID, Type, Amount) VALUES (?, ?, ?)",
            (account_id, "WITHDRAW", amount),
        )

        conn.commit()
        print("Withdraw successful")

    except ValueError:
        print("Invalid input")


def transfer(account_id):
    try:
        receiver_id = input("Enter receiver Account ID: ")
        amount = int(input("Enter amount: "))

        if amount <= 0:
            print("Invalid amount")
            return

        conn.execute("BEGIN")

        cursor.execute(
            "SELECT Balance FROM Account WHERE Account_ID = ?", (account_id,)
        )
        sender = cursor.fetchone()

        if sender is None or sender[0] < amount:
            print("Transfer failed")
            conn.execute("ROLLBACK")
            return

        cursor.execute(
            "SELECT Account_ID FROM Account WHERE Account_ID = ?", (receiver_id,)
        )
        receiver = cursor.fetchone()

        if receiver is None:
            print("Receiver not found")
            conn.execute("ROLLBACK")
            return

        cursor.execute(
            "UPDATE Account SET Balance = Balance - ? WHERE Account_ID = ?",
            (amount, account_id),
        )

        cursor.execute(
            "UPDATE Account SET Balance = Balance + ? WHERE Account_ID = ?",
            (amount, receiver_id),
        )

        cursor.execute(
            "INSERT INTO Transactions (Account_ID, Type, Amount) VALUES (?, ?, ?)",
            (account_id, "TRANSFER_OUT", amount),
        )

        cursor.execute(
            "INSERT INTO Transactions (Account_ID, Type, Amount) VALUES (?, ?, ?)",
            (receiver_id, "TRANSFER_IN", amount),
        )

        conn.commit()
        print("Transfer successful")

    except ValueError:
        conn.execute("ROLLBACK")
        print("Invalid input")


def view_balance(account_id):
    cursor.execute("SELECT Balance FROM Account WHERE Account_ID = ?", (account_id,))

    result = cursor.fetchone()

    if result:
        print(f"Current Balance: {result[0]}")
    else:
        print("Account not found")


def view_transactions(account_id):
    cursor.execute(
        "SELECT Type, Amount, Timestamp FROM Transactions WHERE Account_ID = ?",
        (account_id,),
    )

    records = cursor.fetchall()

    if not records:
        print("No transactions found")
        return

    print("\nTransaction History:")
    for record in records:
        print(f"{record[2]} | {record[0]} | {record[1]}")
