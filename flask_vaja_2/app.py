from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/ljubezn", methods = ["POST"])
def love_calc():
    print(request.form)
    i1= request.form["ime1"]
    i2= request.form["ime2"]
    procent=0
    prijatelji = ["patrik", "bor", "grega", "peter"]
    komentar = ""

    if i1.strip().lower()=="matej" or i2.strip().lower()=="matej":
        procent = random.randint(90,100)
    else:
        procent = random.randint(0,100)

    if i1.strip().lower() in prijatelji or i2.strip().lower() in prijatelji:
        procent = random.randint(0, 10)
    else:
        pass

    if procent < 30:
        komentar = "Pozabi"
    elif procent < 70:
        komentar = "Morda"
    else:
        komentar = "Poroka!"

    if i1.strip().lower() == i2.strip().lower():
        procent = 100
        komentar = "Samoljubje"
    else:
        pass

    if "x" in i1.strip().lower() or "x" in i2.strip().lower():
        procent = procent * 2
    else:
        pass

    return render_template("index.html",ime1=i1,ime2= i2,p=procent, komentar = komentar) 

app.run(debug=True)