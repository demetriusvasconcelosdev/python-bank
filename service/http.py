from flask import request
from .domain import signed_amount


def install(app, db):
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
        try:
            amount = signed_amount(request.get_json().get("cents"), action)
        except (ValueError, AttributeError):
            return {}, 400
        row = db.execute(
            "update accounts set balance=balance+? where id=? and balance+?>=0 and (kind='PJ' or ?>=-50000) returning balance",
            (amount, key, amount, amount),
        ).fetchone()
        return (
            {"balance": row[0]}
            if row
            else ({"error": "Invalid account, funds or limit"}, 422)
        )
