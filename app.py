import sqlite3

from flask import Flask, g, redirect, render_template, request, url_for

app = Flask(__name__)
DB = "guestbook.db"


def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
        g.db.execute("CREATE TABLE IF NOT EXISTS entries (id INTEGER PRIMARY KEY, name TEXT, message TEXT, "
                     "at TEXT DEFAULT CURRENT_TIMESTAMP)")
    return g.db


@app.teardown_appcontext
def close(_):
    conn = g.pop("db", None)
    if conn:
        conn.close()


@app.route("/")
def index():
    rows = db().execute("SELECT * FROM entries ORDER BY id DESC LIMIT 50").fetchall()
    return render_template("index.html", entries=rows)


@app.route("/sign", methods=["POST"])
def sign():
    name, message = request.form.get("name", "").strip(), request.form.get("message", "").strip()
    if name and message:
        db().execute("INSERT INTO entries (name, message) VALUES (?, ?)", (name[:40], message[:200]))
        db().commit()
    return redirect(url_for("index"))


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
