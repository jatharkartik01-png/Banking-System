import sqlite3
import re
from database import conn, cursor


def account_login():
    print(
        """
██╗      ██████╗  ██████╗ ██╗███╗   ██╗
██║     ██╔═══██╗██╔════╝ ██║████╗  ██║
██║     ██║   ██║██║  ███╗██║██╔██╗ ██║
██║     ██║   ██║██║   ██║██║██║╚██╗██║
███████╗╚██████╔╝╚██████╔╝██║██║ ╚████║
╚══════╝ ╚═════╝  ╚═════╝ ╚═╝╚═╝  ╚═══╝
"""
    )
    DB_NAME = "bank.db"

    while True:
        account_number = input("Enter your Account Number:").strip()
        if re.fullmatch(r"ACC[0-9]{6}", account_number):
            break

        print("Invalid Account Number Format")

    while True:
        password_credential = input("Enter your Pin:")
        if len(password_credential) == 4 and password_credential.isdigit():
            break
        print("Invalid Input")

    cursor.execute(
        """
    SELECT * FROM Account WHERE Account_ID = ? AND pin = ?
    """,
        (account_number, password_credential),
    )

    user = cursor.fetchone()

    if user:
        print("Login Successful!")
        return user[0]
    else:
        print("Invalid Account Number or PIN")
        return None
