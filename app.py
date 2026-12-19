
from flask import Flask, render_template, request, session
import random
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "development-key")

choices = ["Rock", "Paper", "Scissors"]

def play_game(player):
    computer = random.choice(choices)

    if player == computer:
        result = "It's a Draw!"

    elif (
        (player == "Rock" and computer == "Scissors") or
        (player == "Paper" and computer == "Rock") or
        (player == "Scissors" and computer == "Paper")
    ):
        result = "You Win!"
        session["player_score"] += 1

    else:
        result = "Computer Wins!"
        session["computer_score"] += 1

    return computer, result


@app.route("/", methods=["GET", "POST"])
def home():

    if "player_score" not in session:
        session["player_score"] = 0
        session["computer_score"] = 0

    computer = None
    result = None
    player = None

    if request.method == "POST":

        if request.form.get("reset"):
            session["player_score"] = 0
            session["computer_score"] = 0

        else:
            player = request.form.get("choice")

            if player in choices:
                computer, result = play_game(player)

    return render_template(
        "index.html",
        player=player,
        computer=computer,
        result=result,
        player_score=session["player_score"],
        computer_score=session["computer_score"]
    )


if __name__ == "__main__":
    app.run(debug=True)
