from random import random
from datetime import datetime as dt
import sqlite3
import random


def create_bank_account():
    print(
        """
 ██████╗██████╗ ███████╗ █████╗ ████████╗███████╗
██╔════╝██╔══██╗██╔════╝██╔══██╗╚══██╔══╝██╔════╝
██║     ██████╔╝█████╗  ███████║   ██║   █████╗  
██║     ██╔══██╗██╔══╝  ██╔══██║   ██║   ██╔══╝  
╚██████╗██║  ██║███████╗██║  ██║   ██║   ███████╗
 ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝
                                                  
 █████╗  ██████╗ ██████╗  ██████╗ ██╗   ██╗███╗   ██╗████████╗
██╔══██╗██╔════╝██╔════╝ ██╔═══██╗██║   ██║████╗  ██║╚══██╔══╝
███████║██║     ██║  ███╗██║   ██║██║   ██║██╔██╗ ██║   ██║   
██╔══██║██║     ██║   ██║██║   ██║██║   ██║██║╚██╗██║   ██║   
██║  ██║╚██████╗╚██████╔╝╚██████╔╝╚██████╔╝██║ ╚████║   ██║   
╚═╝  ╚═╝ ╚═════╝ ╚═════╝  ╚═════╝  ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   
    """
    )
    print("Personal Details")
    while True:
        name_ = input("Enter Your Full Name:")
        if name_.replace(" ", "").isalpha() and len(name_) > 1:
            break
        else:
            print("Invalid Name")

    while True:
        Dob_input_ = input("Enter your Date of Birth (dd-mm-yy):")
        try:
            dob_ = dt.strptime(Dob_input_, "%d-%m-%Y")

            if dob_ > dt.now():
                print("Date cannot be in future")
                continue

            break
        except ValueError:
            print("Invalid Input")

    while True:
        Address_ = input("Enter your full address:").strip()

        if Address_:
            break

    while True:
        phno_ = input("Enter your phone number +91:").strip()

        if len(phno_) == 10 and phno_.isdigit():
            break

        print("Invalid Input")

    while True:
        email_ = input("Enter your Email-Id:").strip()

        if "@" in email_ and "." in email_:
            break

        print("Invalid Input")

    print("Identity Verification")

    while True:
        Aadhar_card = input("Enter your Aadhaar Number:")

        if len(Aadhar_card) == 12 and Aadhar_card.isdigit():
            break

        print("Invalid Input")

    while True:
        Pan_Card = input("Enter your Pan card Number:").upper()

        if (
            len(Pan_Card) == 10
            and Pan_Card[:5].isalpha()
            and Pan_Card[5:9].isdigit()
            and Pan_Card[9].isalpha()
        ):
            break
        print("Invalid Input")

    print("Account Details")

    while True:
        try:
            account_type = int(input("Select your account type 1.Savings\n2.Current:"))

            if account_type in (1, 2):
                break
        except ValueError:
            print("Invalid Input")
    while True:
        Pin_ = input("Create a 4 digit Pin:")
        if len(Pin_) == 4 and Pin_.isdigit():
            break
        print("Invalid Input")

    return (
        name_,
        dob_,
        Address_,
        phno_,
        email_,
        Aadhar_card,
        Pan_Card,
        account_type,
        Pin_,
    )


def save_to_database():
    (
        name_,
        dob_,
        address_,
        phone_,
        email_,
        aadhar_,
        pan_,
        acc_type,
        Pin_,
    ) = create_bank_account()

    DB_NAME = "bank.db"

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute("PRAGMA foreign_keys = ON")

        cursor.execute(
            """
            INSERT INTO Customer
            (Name, Address, Phone_Number, Email_Id, Date_of_birth, Aadhar_Number, Pan_Card)
            VALUES(?,?,?,?,?,?,?)
            """,
            (
                name_,
                address_,
                phone_,
                email_,
                dob_.strftime("%Y-%m-%d"),
                aadhar_,
                pan_,
            ),
        )

        customer_id = cursor.lastrowid
        account_id = "ACC" + str(random.randint(100000, 999999))
        account_type = "Savings" if acc_type == 1 else "Current"

        cursor.execute(
            """
            INSERT INTO Account
            (Account_ID, Customer_ID, Account_type, Balance, Pin)
            VALUES(?,?,?,?,?)
            """,
            (account_id, customer_id, account_type, 0, Pin_),
        )

        conn.commit()

        print("\nAccount Created Successfully!")
        print("Customer ID:", customer_id)
        print("Account ID:", account_id)

    except sqlite3.IntegrityError:
        print("Duplicate phone, email, Aadhaar or PAN")

    finally:
        conn.close()
