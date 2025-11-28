from flask import Flask, render_template, request

app = Flask(__name__)

def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    year = int(request.form["year"])
    if is_leap_year(year):
        result = f"{year} is a leap year!"
    else:
        result = f"{year} is NOT a leap year."

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
