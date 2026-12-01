
from flask import Flask, render_template

app = Flask(__name__, template_folder="templates_ex4")


# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Instructions page
@app.route("/instructions")
def instructions():
    return render_template("instructions.html")


# Quiz page
@app.route("/quiz")
def quiz():
    return render_template("quiz.html")


# Results page
@app.route("/results")
def results():
    return render_template("results.html")


if __name__ == "__main__":
    app.run(debug=True)
