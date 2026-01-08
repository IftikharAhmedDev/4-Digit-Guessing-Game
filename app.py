from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = "secret123"


def calculate_feedback(secret, guess):
    secret_list = list(secret)
    guess_list = list(guess)

    correct_pos = 0
    for i in range(4):
        if guess_list[i] == secret_list[i]:
            correct_pos += 1
            secret_list[i] = guess_list[i] = None

    correct_digit = 0
    for g in guess_list:
        if g and g in secret_list:
            correct_digit += 1
            secret_list[secret_list.index(g)] = None

    return correct_digit + correct_pos, correct_pos


@app.route("/", methods=["GET", "POST"])
def index():
    message = ""

    if request.method == "POST":
        action = request.form.get("action")

        # -------- START MODES --------
        if action == "comp":
            session.clear()
            session["mode"] = "comp"
            session["secret"] = str(random.randint(1000, 9999))
            session["attempts"] = 7
            session["history"] = []
            return redirect(url_for("index"))

        if action == "user":
            session.clear()
            session["mode"] = "user"
            session["history"] = []
            session["stage"] = "set_secret"
            return redirect(url_for("index"))

        # -------- PLAYER 1 SET SECRET --------
        if session.get("stage") == "set_secret":
            secret = request.form["guess"]
            if len(secret) == 4 and secret.isdigit():
                session["secret"] = secret
                session["stage"] = "guessing"
            return redirect(url_for("index"))

        # -------- GUESSING --------
        guess = request.form["guess"]
        if len(guess) != 4 or not guess.isdigit():
            message = "Enter exactly 4 digits"
        else:
            total, pos = calculate_feedback(session["secret"], guess)
            session["history"].append(f"{guess} → {total}/{pos}")

            if pos == 4:
                message = f"🎉 Correct! Number was {session['secret']}"
                session.clear()
                return render_template("index.html", message=message)

            if session.get("mode") == "comp":
                session["attempts"] -= 1
                if session["attempts"] == 0:
                    message = f"❌ Game Over! Number was {session['secret']}"
                    session.clear()
                    return render_template("index.html", message=message)

    return render_template(
        "index.html",
        history=session.get("history", []),
        attempts=session.get("attempts"),
        mode=session.get("mode"),
        stage=session.get("stage"),
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)
