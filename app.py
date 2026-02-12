from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

DATA_FILE = "data.json"

# Agar JSON file nahi hai, to create karo
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f, indent=4)

# Load data from JSON
def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return []

# Save data to JSON
def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# GET route
@app.route("/api/data", methods=["GET"])
def get_data():
    return jsonify(load_data())

# POST route
@app.route("/api/data", methods=["POST"])
def add_data():
    new_entry = request.json
    data = load_data()
    data.append(new_entry)
    save_data(data)
    return jsonify({"status": "success", "data": new_entry})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)