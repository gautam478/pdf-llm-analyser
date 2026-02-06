from flask import Flask, render_template, request
from aquato import run

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    report = None

    if request.method == "POST":
        file = request.files["pdf"]

        if file and file.filename.endswith(".pdf"):
            file.save("temp.pdf")
            report = run("temp.pdf")
        else:
            report = "Please upload a valid PDF file."

    return render_template("index.html", report=report)


app.run(debug=True)
