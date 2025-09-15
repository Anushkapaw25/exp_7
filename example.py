import os
import subprocess
import sqlite3
import pickle

# Hardcoded credentials (❌ bad practice)
DB_USER = "admin"
DB_PASS = "password123!"

def connect_db():
    # Insecure connection string (❌ credentials in code)
    conn = sqlite3.connect("users.db")
    return conn

def insecure_query(user_input):
    conn = connect_db()
    cursor = conn.cursor()
    # ❌ SQL Injection risk
    query = "SELECT * FROM users WHERE username = '" + user_input + "';"
    cursor.execute(query)
    return cursor.fetchall()

def insecure_system_call(cmd):
    # ❌ Command injection risk
    os.system(cmd)

def insecure_subprocess(cmd):
    # ❌ Dangerous subprocess with shell=True
    subprocess.call(cmd, shell=True)

def insecure_pickle_load(data):
    # ❌ Arbitrary code execution risk
    obj = pickle.loads(data)
    return obj

def weak_password_check(password):
    # ❌ Weak password policy (only checks length)
    if len(password) < 5:
        return False
    return True

# Simulated usage
if __name__ == "__main__":
    user = input("Enter username: ")
    print(insecure_query(user))

    cmd = input("Enter system command: ")
    insecure_system_call(cmd)

    data = b"cos\nsystem\n(S'echo Hacked!'\ntR."
    insecure_pickle_load(data)

    print("Password valid?", weak_password_check("1234"))
