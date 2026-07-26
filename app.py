import pdfplumber
from flask import Flask, render_template, request
app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/upload", methods=["POST"])
def upload():
    resume = request.files["resume"]
    if resume.filename != "":
        filepath = "uploads/" + resume.filename
        resume.save(filepath)
        text = ""
        with pdfplumber.open(filepath) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        print(text)
        return render_template(
            "result.html",
            message=text
        )

    return "Please select a resume."
if __name__ == "__main__":
    app.run(debug=True)