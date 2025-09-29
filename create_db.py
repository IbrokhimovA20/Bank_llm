import argparse
import sqlite3
import random
import datetime
from faker import Faker
import numpy as np
from tqdm import tqdm

def create_tables(conn):
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS clients (
      id INTEGER PRIMARY KEY,
      name TEXT,
      birth_date TEXT,
      region TEXT
    );""")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS accounts (
      id INTEGER PRIMARY KEY,
      client_id INTEGER,
      balance REAL,
      open_date TEXT
    );""")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
      id INTEGER PRIMARY KEY,
      account_id INTEGER,
      amount REAL,
      date TEXT,
      type TEXT
    );""")
    conn.commit()

def generate_clients(conn, n_clients, fake, regions, batch=10000):
    cur = conn.cursor()
    buf=[]
    for i in range(1, n_clients+1):
        buf.append((i, fake.name(), fake.date_of_birth(minimum_age=18, maximum_age=90).isoformat(), random.choice(regions)))
        if len(buf) >= batch:
            cur.executemany("INSERT INTO clients(id,name,birth_date,region) VALUES (?,?,?,?)", buf)
            buf=[]
    if buf:
        cur.executemany("INSERT INTO clients(id,name,birth_date,region) VALUES (?,?,?,?)", buf)
    conn.commit()

def generate_accounts(conn, n_accounts, n_clients, batch=10000):
    cur = conn.cursor()
    base = datetime.date(2015,1,1)
    buf=[]
    for i in range(1, n_accounts+1):
        client_id = int(np.random.randint(1, n_clients+1))
        balance = float(np.round(np.random.exponential(2000),2))
        open_date = (base + datetime.timedelta(days=int(np.random.randint(0,4000)))).isoformat()
        buf.append((i, client_id, balance, open_date))
        if len(buf) >= batch:
            cur.executemany("INSERT INTO accounts(id,client_id,balance,open_date) VALUES (?,?,?,?)", buf)
            buf=[]
    if buf:
        cur.executemany("INSERT INTO accounts(id,client_id,balance,open_date) VALUES (?,?,?,?)", buf)
    conn.commit()

def generate_transactions(conn, n_tx, n_accounts, chunk=50000):
    cur = conn.cursor()
    types = ["deposit","withdrawal","payment","transfer"]
    probs = [0.4, 0.3, 0.2, 0.1]
    base = datetime.date(2020,1,1)

    remaining = n_tx
    cur_id = 1
    pbar = tqdm(total=n_tx, desc="Transactions")
    while remaining > 0:
        batch_size = min(chunk, remaining)
        buf = []
        for _ in range(batch_size):
            account_id = int(np.random.randint(1, n_accounts+1))
            ttype = np.random.choice(types, p=probs)
            if ttype == "deposit":
                amount = float(np.round(np.random.exponential(300),2))
            else:
                amount = -float(np.round(abs(np.random.exponential(200)),2))
            date = (base + datetime.timedelta(days=int(np.random.randint(0,2000)))).isoformat()
            buf.append((cur_id, account_id, amount, date, ttype))
            cur_id += 1
        cur.executemany("INSERT INTO transactions(id,account_id,amount,date,type) VALUES (?,?,?,?,?)", buf)
        conn.commit()
        pbar.update(batch_size)
        remaining -= batch_size
    pbar.close()

    # indexlar — so'rovlarni tezlashtirish uchun
    cur.execute("CREATE INDEX IF NOT EXISTS idx_tx_account ON transactions(account_id);")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_tx_date ON transactions(date);")
    conn.commit()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", default="bank.db")
    parser.add_argument("--clients", type=int, default=50000)
    parser.add_argument("--accounts", type=int, default=100000)
    parser.add_argument("--transactions", type=int, default=1000000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    random.seed(args.seed)
    np.random.seed(args.seed)
    fake = Faker()
    Faker.seed(args.seed)

    conn = sqlite3.connect(args.db)
    conn.execute("PRAGMA synchronous = OFF;")
    conn.execute("PRAGMA journal_mode = MEMORY;")

    create_tables(conn)

    regions = ["Toshkent","Samarqand","Buxoro","Fargona","Namangan","Andijon","Xorazm","Sirdaryo"]
    print("Generating clients...")
    generate_clients(conn, args.clients, fake, regions)
    print("Generating accounts...")
    generate_accounts(conn, args.accounts, args.clients)
    print("Generating transactions (this can take several minutes)...")
    generate_transactions(conn, args.transactions, args.accounts)

    conn.close()
    print("Done. DB written to", args.db)

if __name__ == "__main__":
    main()
