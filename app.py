"""Лабораторная работа № 2. Приложение на Flask."""
import os
from flask import Flask, jsonify, render_template

app = Flask(__name__, template_folder=".")
VERSION = "1.1"
MESSAGE = "Приложение обновлено через Git."
COMMIT = os.getenv("RENDER_GIT_COMMIT", os.getenv("LAB_COMMIT", ""))[:7]


@app.get("/")
def index():
    return render_template("index.html", message=MESSAGE,
                           version=VERSION, commit=COMMIT)


@app.get("/health")
def health():
    return jsonify(status="ok", version=VERSION, commit=COMMIT)


@app.after_request
def no_cache(response):
    response.headers["Cache-Control"] = "no-store"
    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "5001")))
