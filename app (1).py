
from flask import Flask, render_template, request, jsonify
import sqlite3
import os

app = Flask(__name__)

DATABASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "notes.db"
)

# Create database and notes table
def init_db():
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

# Display home page
@app.route("/")
def home():
    return render_template("index.html")

# Save a note
@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True) or {}
    note_text = data.get("text", "").strip()

    if not note_text:
        return jsonify({
            "error": "Note cannot be empty"
        }), 400

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes (text) VALUES (?)",
        (note_text,)
    )

    conn.commit()

    conn.close()

    return jsonify({
        "message": "Note saved successfully"
    }), 201

# Display all notes
@app.route("/notes", methods=["GET"])
def get_notes():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    notes = conn.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return jsonify([dict(note) for note in notes])

# Create database when app starts
init_db()

if __name__ == "__main__":
    app.run(debug=True)