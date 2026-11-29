"""Local educational demo of parameterized SQL. Still not production auth."""
import sqlite3


def login(username: str, password: str) -> bool:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users VALUES (?, ?)", ("admin", "LabPass123"))

    # SAFE QUERY STRUCTURE: values are bound separately from SQL syntax.
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    try:
        cursor.execute(query, (username, password))
        return cursor.fetchone() is not None
    finally:
        conn.close()


if __name__ == "__main__":
    print("Local parameterized-query demo. Not production authentication.")
    username = input("Username: ")
    password = input("Password: ")
    print("Login accepted" if login(username, password) else "Login denied")
