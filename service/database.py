import sqlite3


def connect(path):
    db = sqlite3.connect(path, isolation_level=None, check_same_thread=False)
    db.row_factory = sqlite3.Row
    db.execute(
        "create table if not exists accounts(id integer primary key,kind text,name text,balance integer default 0)"
    )
    return db
