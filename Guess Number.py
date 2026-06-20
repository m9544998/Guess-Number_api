from flask import Flask, request, jsonify
import sqlite3
import random
app = Flask(__name__)
DATABASE = "guess_game.db"
SECRET_NUMBER = random.randint(1, 10)
def get_db():

    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    return conn


def init_db():

    conn = get_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS guesses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        player_name TEXT NOT NULL,
        guessed_number INTEGER NOT NULL,
        result TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


init_db()


@app.route("/guess", methods=["POST"])
def play():

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Data required"
        }), 400

    player = data.get("player_name")
    number = data.get("number")

    if not player or number is None:

        return jsonify({
            "error": "player_name and number required"
        }), 400

    if number < 1 or number > 10:

        return jsonify({
            "error": "Choose number 1 to 10"
        }), 400
    if number == SECRET_NUMBER:
        result = "Correct"

    elif number > SECRET_NUMBER:
        result = "Too High"

    else:
        result = "Too Low"

    try:

        conn = get_db()

        conn.execute(
            """
            INSERT INTO guesses(
            player_name,
            guessed_number,
            result
            )
            VALUES(?,?,?)
            """,
            (player, number, result)
        )

        conn.commit()

        conn.close()

        return jsonify({
            "player": player,
            "result": result
        })

    except sqlite3.Error as e:

        return jsonify({
            "error": str(e)
        }), 500


@app.route("/history", methods=["GET"])
def history():

    try:

        conn = get_db()

        rows = conn.execute(
            "SELECT * FROM guesses"
        ).fetchall()

        conn.close()

        return jsonify([
            dict(row)
            for row in rows
        ])

    except sqlite3.Error as e:

        return jsonify({
            "error": str(e)
        }), 500

if __name__ == "__main__":
    app.run(debug=True)