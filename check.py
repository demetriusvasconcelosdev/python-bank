import os

os.environ["DATABASE"] = ":memory:"
from app import app

app.testing = True
c = app.test_client()
assert c.post("/accounts", json=dict(kind="PF", name="Ann")).status_code == 201
assert c.post("/accounts/1/deposit", json=dict(cents=200)).json["balance"] == 200
assert c.post("/accounts/1/withdraw", json=dict(cents=300)).status_code == 422
assert c.get("/accounts/1").json["balance"] == 200
