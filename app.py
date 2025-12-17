from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd

app = Flask(__name__)
CORS(app)  # <-- allows all cross-origin requests

df = pd.read_excel("call_data.xlsx", dtype=str)

@app.route("/check", methods=["GET"])
def check_number():
    number = request.args.get("number")
    if not number:
        return jsonify({"error": "Number required"}), 400

    result = df[df["MOBILE_DLY"] == number]

    if not result.empty:
        status = result.iloc[0]["Mapping"]
        return jsonify({"status": status})
    else:
        return jsonify({"status": "Not Found in file/ OK TO CALL"})

if __name__ == "__main__":
    app.run()
