from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "machine_reviews.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            machine_name TEXT NOT NULL,
            machine_id TEXT NOT NULL,
            department TEXT NOT NULL,
            status TEXT NOT NULL,
            condition_score INTEGER NOT NULL,
            reviewer TEXT NOT NULL,
            review_date TEXT NOT NULL,
            remarks TEXT
        )
    """)
    conn.commit()

    count = conn.execute("SELECT COUNT(*) AS c FROM reviews").fetchone()["c"]
    if count == 0:
        sample_data = [
            ("Centrifugal Pump", "P-101", "Utilities", "Operational", 88, "Admin", "2026-08-10", "Normal vibration; routine inspection completed."),
            ("Air Compressor", "AC-204", "Production", "Needs Attention", 62, "Admin", "2026-08-11", "Check discharge pressure and lubrication."),
            ("Heat Exchanger", "HX-305", "Process", "Operational", 91, "Admin", "2026-08-12", "Good thermal performance; no visible leakage."),
        ]
        conn.executemany("""
            INSERT INTO reviews
            (machine_name, machine_id, department, status, condition_score, reviewer, review_date, remarks)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, sample_data)
        conn.commit()

    conn.close()


@app.route("/")
def dashboard():
    conn = get_db()
    reviews = conn.execute("SELECT * FROM reviews ORDER BY id DESC").fetchall()
    stats = {
        "total": conn.execute("SELECT COUNT(*) FROM reviews").fetchone()[0],
        "operational": conn.execute(
            "SELECT COUNT(*) FROM reviews WHERE status='Operational'"
        ).fetchone()[0],
        "attention": conn.execute(
            "SELECT COUNT(*) FROM reviews WHERE status='Needs Attention'"
        ).fetchone()[0],
        "critical": conn.execute(
            "SELECT COUNT(*) FROM reviews WHERE status='Critical'"
        ).fetchone()[0],
    }
    conn.close()
    return render_template("dashboard.html", reviews=reviews, stats=stats)


@app.route("/add", methods=["GET", "POST"])
def add_review():
    if request.method == "POST":
        data = (
            request.form["machine_name"].strip(),
            request.form["machine_id"].strip(),
            request.form["department"].strip(),
            request.form["status"],
            int(request.form["condition_score"]),
            request.form["reviewer"].strip(),
            request.form["review_date"],
            request.form.get("remarks", "").strip(),
        )
        conn = get_db()
        conn.execute("""
            INSERT INTO reviews
            (machine_name, machine_id, department, status, condition_score, reviewer, review_date, remarks)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, data)
        conn.commit()
        conn.close()
        flash("Machine review added successfully.", "success")
        return redirect(url_for("dashboard"))

    return render_template("add_review.html")


@app.route("/delete/<int:review_id>", methods=["POST"])
def delete_review(review_id):
    conn = get_db()
    conn.execute("DELETE FROM reviews WHERE id = ?", (review_id,))
    conn.commit()
    conn.close()
    flash("Review deleted.", "success")
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
