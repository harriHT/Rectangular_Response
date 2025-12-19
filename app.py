from flask import Flask, request, jsonify, render_template, abort
import os
import sincosModel

APP_PASSWORD = os.environ.get("APP_PASSWORD")

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/run_model', methods=['POST'])
def run_model():
    data = request.json

    # Password check
    password = data.get("password")
    if password != APP_PASSWORD:
        return jsonify({"error": "Unauthorized"}), 401

    try:
        a = float(data.get("a", 5.08))
        b = float(data.get("b", 5.05))
        h = float(data.get("h", 3.5))
    except Exception:
        return jsonify({"error": "Invalid parameters"}), 400

    angles, y_norm = sincosModel.angularDistribution(a, b, h)

    return jsonify({
        "a": a,
        "b": b,
        "h": h,
        "angles": list(angles),
        "normalized": list(y_norm)
    })

    return jsonify(result)

if __name__ == "__main__":
    # For local testing only
    app.run(debug=False)
