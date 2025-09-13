from flask import Flask, render_template

app = Flask(_name_)

# Sample student wellness data
students = [
    {"name": "Alice", "stress_level": 3, "sleep_hours": 7, "mood": "Happy"},
    {"name": "Bob", "stress_level": 7, "sleep_hours": 5, "mood": "Tired"},
    {"name": "Charlie", "stress_level": 5, "sleep_hours": 6, "mood": "Neutral"},
    {"name": "Diana", "stress_level": 2, "sleep_hours": 8, "mood": "Happy"},
]

@app.route("/")
def dashboard():
    return render_template("dashboard.html", students=students)

if __name__ == "_main_":
    app.run(debug=True)