"""Synthetic test application for TuringOwl AppScan AutoFix verification. Not production code; contains no secrets."""
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/hello")
def hello():
    name = request.args.get("name", "")
    return "<h1>Hello " + name + "</h1>"


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    if not host or host.startswith("-"):
        return "Invalid host", 400
    return subprocess.check_output(["ping", "-c", "1", host])


if __name__ == "__main__":
    app.run()
