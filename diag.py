"""Synthetic PR-gate fixture for advisory mode (unsafe, High): a path from the request reaches a shell."""
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/disk")
def disk():
    path = request.args.get("path", "/")
    return subprocess.check_output("du -sh " + path, shell=True)
