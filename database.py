import sqlite3

DB_NAME = "bank.db"

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()


def bank_database():

    cursor.execute("PRAGMA foreign_keys = ON")

    cursor.executescript(
        """
  CREATE TABLE  IF NOT EXISTS Customer (
    Customer_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT NOT NULL,
    Address TEXT NOT NULL,
    Phone_Number TEXT UNIQUE,
    Email_Id TEXT UNIQUE,
    Date_of_birth TEXT NOT NULL,
    Aadhar_Number TEXT NOT NULL UNIQUE,
    Pan_Card TEXT NOT NULL UNIQUE
    
  );

  CREATE TABLE IF NOT EXISTS Account (
    Account_ID TEXT PRIMARY KEY,
    Customer_ID INTEGER,
    Account_type TEXT NOT NULL DEFAULT "savings",
    Balance INTEGER DEFAULT 0,
    Pin TEXT NOT NULL,
    FOREIGN KEY (Customer_ID) REFERENCES Customer(Customer_ID)
  );

  CREATE TABLE  IF NOT EXISTS Transactions (
    Transaction_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Account_ID TEXT,
    Type TEXT NOT NULL,
    Amount INTEGER NOT NULL,
    Timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (Account_ID) REFERENCES Account(Account_ID)
);

  """
    )

    conn.commit()
    conn.close()


bank_database()
