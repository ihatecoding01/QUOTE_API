from flask import Flask, jsonify, render_template
import random, json

app = Flask(__name__)

# Load quotes
with open("quotes.json", "r") as f:
    quotes = json.load(f)

# ---------- API Routes ----------
@app.route("/random", methods=["GET"])
def get_random_quote():
    return jsonify(random.choice(quotes))

@app.route("/author/<name>", methods=["GET"])
def get_quote_by_author(name):
    results = [q for q in quotes if name.lower() in q["author"].lower()]
    return jsonify(results) if results else jsonify({"error": "No quotes found"}), 404

# ---------- HTML Routes ----------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/pretty-random")
def pretty_random():
    q = random.choice(quotes)
    return render_template("random.html", quote=q)

if __name__ == "__main__":
    app.run(debug=True)
