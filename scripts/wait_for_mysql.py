import os
import time
from mysql.connector import connect, Error

HOST = os.getenv("DBhost", "mysql")
PORT = int(os.getenv("DBport", "3306"))
USER = os.getenv("DBuser", "root")
PASSWORD = os.getenv("DBpwd", "")
DATABASE = os.getenv("DBname")
TIMEOUT = int(os.getenv("DB_WAIT_TIMEOUT", "120"))
INTERVAL = int(os.getenv("DB_WAIT_INTERVAL", "3"))

if __name__ == "__main__":
    deadline = time.monotonic() + TIMEOUT
    attempt = 1

    while True:
        try:
            conn = connect(host=HOST, port=PORT, user=USER, password=PASSWORD, database=DATABASE)
            conn.close()
            print("MySQL connection available.")
            break
        except Error as exc:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise SystemExit(f"Database unavailable after {TIMEOUT}s: {exc}")
            print(f"[{attempt}] Waiting for MySQL ({exc}); retrying in {INTERVAL}s...", flush=True)
            time.sleep(INTERVAL)
            attempt += 1
