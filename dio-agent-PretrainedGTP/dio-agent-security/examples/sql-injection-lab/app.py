"""Local educational demo of unsafe SQL query construction. Do not deploy."""
import sqlite3


def login(username: str, password: str) -> bool:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users VALUES ('admin', 'LabPass123')")

    # INTENTIONALLY VULNERABLE: user input is concatenated into SQL.
    query = (
        "SELECT * FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )
    print("[DEBUG] Generated query:", query)
    try:
        cursor.execute(query)
        return cursor.fetchone() is not None
    finally:
        conn.close()


if __name__ == "__main__":
    print("Local-only vulnerable SQLi demonstration. Do not expose this app.")
    username = input("Username: ")
    password = input("Password: ")
    print("Login accepted" if login(username, password) else "Login denied")
