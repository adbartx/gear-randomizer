from flask import Flask, render_template, jsonify
from randomizer import generate_full_loadout

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate")
def generate():
    loadout = generate_full_loadout()
    return jsonify(loadout)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
