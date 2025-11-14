from flask import Flask, jsonify, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/weather")
def weather():
    data = {"city": "Taipei", "temp": [25, 26, 27, 26, 25]}
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
