from flask import Flask, request

app = Flask(__name__)
import sqlite3, os

db = sqlite3.connect(
    os.getenv("DATABASE", "local.db"), isolation_level=None, check_same_thread=False
)
db.row_factory = sqlite3.Row

db.execute(
    "create table if not exists accounts(id integer primary key,kind text,name text,balance integer default 0)"
)


@app.post("/accounts")
def open_account():
    d = request.get_json()
    if d.get("kind") not in ("PF", "PJ") or not d.get("name"):
        return {}, 400
    return {
        "id": db.execute(
            "insert into accounts(kind,name) values(?,?)", (d["kind"], d["name"])
        ).lastrowid
    }, 201


@app.get("/accounts/<int:key>")
def balance(key):
    row = db.execute("select * from accounts where id=?", (key,)).fetchone()
    return dict(row) if row else ({}, 404)


@app.post("/accounts/<int:key>/<action>")
def move(key, action):
    amount = request.get_json().get("cents")
    if (
        type(amount) != int
        or not 0 < amount <= 100000000
        or action not in ("withdraw", "deposit")
    ):
        return {}, 400
    if action == "withdraw":
        amount = -amount
    row = db.execute(
        "update accounts set balance=balance+? where id=? and balance+?>=0 and (kind='PJ' or ?>=-50000) returning balance",
        (amount, key, amount, amount),
    ).fetchone()
    return (
        {"balance": row[0]}
        if row
        else ({"error": "Invalid account, funds or limit"}, 422)
    )
