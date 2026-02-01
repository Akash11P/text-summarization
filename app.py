from flask import Flask, request, render_template
from text_summariser import generate_summary 

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    summary = ""
    if request.method == "POST":
        text = request.form.get("text")
        if text:
            summary = generate_summary(text)
    return render_template("tem.html", summary=summary)

if __name__ == "__main__":
    app.run(debug=True)
