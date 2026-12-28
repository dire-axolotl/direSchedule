import os
from datetime import datetime, date

from flask import Flask, render_template, request, redirect, url_for, flash

import db

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")
db.init_db()


def to_minutes(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def is_time(value):
    try:
        datetime.strptime(value, "%H:%M")
        return True
    except (ValueError, TypeError):
        return False


def fmt_minutes(total):
    h, m = divmod(total, 60)
    if h and m:
        return f"{h}h {m}m"
    return f"{h}h" if h else f"{m}m"


def add_duration(rows):
    for r in rows:
        r["duration"] = fmt_minutes(to_minutes(r["end"]) - to_minutes(r["start"]))
    return rows


@app.route("/", methods=["GET", "POST"])
def index():
    day = db.today()

    if request.method == "POST":
        kind = "work" if request.form.get("done") else "goal"
        activity = request.form.get("activity", "").strip()
        start = request.form.get("timeStart", "")
        end = request.form.get("timeEnd", "")

        if not activity or len(activity) > 100:
            flash("Name the activity (up to 100 characters).")
        elif not (is_time(start) and is_time(end)):
            flash("Pick a start and an end time.")
        elif to_minutes(end) <= to_minutes(start):
            flash("The end time has to be after the start time.")
        else:
            db.add_entry(day, kind, activity, start, end)
        return redirect(url_for("index"))

    goals = add_duration(db.get_entries(day, "goal"))
    work = add_duration(db.get_entries(day, "work"))

    done_names = {w["activity"].lower() for w in work}
    for g in goals:
        g["done"] = g["activity"].lower() in done_names

    goal_total = sum(to_minutes(g["end"]) - to_minutes(g["start"]) for g in goals)
    work_total = sum(to_minutes(w["end"]) - to_minutes(w["start"]) for w in work)

    return render_template(
        "index.html",
        pretty_day=date.today().strftime("%A, %B %d, %Y").replace(" 0", " "),
        goals=goals,
        work=work,
        done_count=sum(g["done"] for g in goals),
        goal_total=fmt_minutes(goal_total),
        work_total=fmt_minutes(work_total),
    )


@app.route("/delete/<int:entry_id>", methods=["POST"])
def delete(entry_id):
    db.delete_entry(entry_id, db.today())
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.debug = True
    app.run()
