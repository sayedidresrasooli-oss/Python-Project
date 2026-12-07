import sqlite3

# 1. Create database
con = sqlite3.connect("bank.db")
cur = con.cursor()

# 2. Create accounts table
cur.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY,
    name TEXT,
    balance REAL
)
""")

# 3. Insert two accounts
cur.execute("DELETE FROM accounts")

cur.execute("INSERT INTO accounts VALUES (1, 'Ali', 1000)")
cur.execute("INSERT INTO accounts VALUES (2, 'Ahmad', 500)")

con.commit()

# Display balances before transfer
print("Before Transfer:")
cur.execute("SELECT * FROM accounts")
print(cur.fetchall())

# 4. Transfer function
def transfer(from_id, to_id, amount):
    try:
        cur.execute("BEGIN")

        cur.execute("SELECT balance FROM accounts WHERE id = ?", (from_id,))
        result = cur.fetchone()

        if result is None or amount <= 0 or result[0] < amount:
            raise ValueError("Invalid transfer or insufficient balance")

        cur.execute(
            "UPDATE accounts SET balance = balance - ? WHERE id = ?",
            (amount, from_id)
        )

        cur.execute(
            "UPDATE accounts SET balance = balance + ? WHERE id = ?",
            (amount, to_id)
        )

        con.commit()
        print("Transfer Successful!")

    except Exception as e:
        con.rollback()
        print("Transfer Failed:", e)

# Transfer 200 from Ali to Ahmad
transfer(1, 2, 200)

# 5. Display balances after transfer
print("After Transfer:")
cur.execute("SELECT * FROM accounts")
print(cur.fetchall())

# 6. Close database
con.close()