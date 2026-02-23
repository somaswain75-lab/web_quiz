from flask import Flask, render_template, request

app = Flask(__name__)

# 10 Questions
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Delhi", "Kolkata", "Chennai"],
        "answer": "Delhi"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["Python", "HTML", "Java", "All of these"],
        "answer": "All of these"
    },
    {
        "question": "Who developed Python?",
        "options": ["Elon Musk", "Guido van Rossum", "Bill Gates", "Mark Zuckerberg"],
        "answer": "Guido van Rossum"
    },
    {
        "question": "What does CPU stand for?",
        "options": ["Central Process Unit", "Central Processing Unit", "Computer Processing Unit", "Control Processing Unit"],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which one is a database?",
        "options": ["MySQL", "HTML", "CSS", "Java"],
        "answer": "MySQL"
    },
    {
        "question": "Which company created Windows?",
        "options": ["Apple", "Microsoft", "Google", "IBM"],
        "answer": "Microsoft"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/* */", "<!-- -->"],
        "answer": "#"
    },
    {
        "question": "What is 5 + 3?",
        "options": ["6", "7", "8", "9"],
        "answer": "8"
    },
    {
        "question": "Which is a Python framework?",
        "options": ["Flask", "React", "Angular", "Bootstrap"],
        "answer": "Flask"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "define", "def", "function"],
        "answer": "def"
    }
]


@app.route("/", methods=["GET", "POST"])
def quiz():
    if request.method == "POST":
        score = 0

        for i in range(len(questions)):
            selected = request.form.get(f"q{i}")
            if selected == questions[i]["answer"]:
                score += 1

        percentage = (score / len(questions)) * 100

        return render_template("result.html", score=score, percentage=percentage)

    return render_template("index.html", questions=questions)


if __name__ == "__main__":
    app.run()