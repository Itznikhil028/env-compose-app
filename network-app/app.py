from flask import Flask
import time

app = Flask(__name__)

@app.route("/")
def home():
    return "Monitoring App Running 🚀"

@app.route("/load")
def load():
    x = 0

    for i in range(10000000):
        x += i

    return f"CPU Load Generated: {x}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
