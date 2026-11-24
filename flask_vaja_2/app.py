from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ljubezen", methods = ["POST"])
def ljubezen():
    return render_template("index.html")

app.run(debug = True)