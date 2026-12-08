"""Synthetic AutoFix case (unsafe): the requested name is joined under a base directory without containment."""
import os

from flask import Flask, request, send_file

app = Flask(__name__)
BASE_DIR = os.path.join(os.path.dirname(__file__), "files")


@app.route("/download")
def download():
    name = request.args.get("name", "")
    return send_file(os.path.join(BASE_DIR, name))
