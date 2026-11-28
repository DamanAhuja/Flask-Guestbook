# Flask Guestbook

A guestbook in Flask: Jinja templates, a stylesheet in `static/`, and entries saved in SQLite using Python's
built-in `sqlite3`.

- **On desktop:** `pip install -r requirements.txt`, then `python app.py` and open http://127.0.0.1:5000.

**Tests in Olive:** **a small Flask app**, the classic college-project shape: `app = Flask(__name__)`,
`url_for()` links, a form that POSTs and redirects, and `app.run(debug=True)` at the bottom (only for a laptop:
the runner starts it with gunicorn instead and never turns on debug mode). Signing should add an entry, and the
About link and styling should work.
