"""Synthetic PR-gate fixture (fixed): the host is validated and passed as an argument, without a shell."""
import re
import subprocess

from flask import Flask, abort, request

app = Flask(__name__)
HOST = re.compile(r"^[A-Za-z0-9.-]{1,253}$")


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    if not HOST.match(host):
        abort(400)
    out = subprocess.check_output(["ping", "-c", "1", host])
    return out
