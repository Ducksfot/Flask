from flask import Flask, render_template, request
import random as r

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calc", methods = ["GET", "POST"])
def calc():
    if request.method == "GET":

        return render_template("index.html")

    elif request.method == "POST":
        seznam = []
        v1= float(request.form["vnos1"])
        v2= float(request.form["vnos2"])
        rezultat = v1 * v2
        rez_sez = seznam.append(rezultat)
    

    return render_template("index.html",vnos1 = v1,vnos2 = v2, rez = rezultat, sez = seznam) 

app.run(debug=True)