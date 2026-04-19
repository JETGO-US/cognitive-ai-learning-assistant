from flask import Flask, render_template, request
from cognitive_model import analyze_behavior
from ai_engine import generate_response

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        user_input = request.form["behavior"]
        age_group = request.form["age_group"]
        category = request.form["category"]

        analysis = analyze_behavior(user_input, age_group, category)
        result = generate_response(user_input, analysis, age_group, category)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)