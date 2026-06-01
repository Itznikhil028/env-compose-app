from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Day 64 - Docker Resource Limits</h1>
    <p>CPU and Memory limited container running 🚀</p>
    """

app.run(host="0.0.0.0", port=5000)
