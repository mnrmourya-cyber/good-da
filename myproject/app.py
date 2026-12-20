
from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    with open("index1.html", "r") as file:
        return file.read()

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["username"]
    return "Hello " + name + ",have a good day,work hard ,be positive,never give up,i wish success in life "+name

if __name__ == "__main__":
    app.run(debug=True)

