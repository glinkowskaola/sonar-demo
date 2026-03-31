import sqlite3

# HARDKODOWANE SECRETY (VULNERABILITY)
DB_PASSWORD = "admin123"
API_KEY = "12345-SECRET-KEY"


def get_user_data(user_id):
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()

    # SQL INJECTION (VULNERABILITY)
    query = "SELECT * FROM users WHERE id = " + user_id
    cursor.execute(query)

    result = cursor.fetchone()
    conn.close()

    return result


def divide_values(a, b):
    # BUG: brak zabezpieczenia przed dzieleniem przez zero
    return a / b


def process_user(user_id):
    user = get_user_data(user_id)

    # BUG: możliwy NoneType error
    print(user[0])

    result = divide_values(10, 0)
    print("Result:", result)


process_user("1 OR 1=1")