from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

participants = []
choices = {}
trial_count = 0
result = "待機中"


@app.route("/", methods=["GET", "POST"])
def join():
    if request.method == "POST":
        name = request.form["name"]
        if name not in participants:
            participants.append(name)
        return redirect(url_for("participant", name=name))
    return render_template("join.html")


@app.route("/participant/<name>")
def participant(name):
    if name not in participants:
        return redirect(url_for("join"))
    return render_template(
        "participants.html",
        name=name,
        result=result,
        trial_count=trial_count
    )


@app.route("/choose", methods=["POST"])
def choose():
    name = request.form["name"]
    number = int(request.form["number"])
    choices[name] = number
    return redirect(url_for("participant", name=name))


@app.route("/admin")
def admin():
    all_done = len(choices) == len(participants) and len(participants) > 0
    return render_template(
        "admin.html",
        participants=participants,
        choices=choices,
        result=result,
        trial_count=trial_count,
        all_done=all_done
    )


@app.route("/judge", methods=["POST"])
def judge():
    global trial_count, result

    trial_count += 1
    values = list(choices.values())

    if len(values) == len(set(values)):
        result = "成功"
    else:
        result = "失敗"

    return redirect(url_for("admin"))


@app.route("/next", methods=["POST"])
def next_trial():
    global choices, result
    choices = {}
    result = "待機中"
    return redirect(url_for("admin"))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
