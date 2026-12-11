"""Synthetic PR-gate fixture (unsafe): an order id from the request is concatenated into SQL."""
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/orders")
def orders():
    order_id = request.args.get("id", "")
    conn = sqlite3.connect("orders.db")
    rows = conn.execute("SELECT * FROM orders WHERE id = '" + order_id + "'").fetchall()
    return {"rows": rows}
