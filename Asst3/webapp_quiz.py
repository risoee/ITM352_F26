# AI assistance: ChatGPT was used to help explain Flask concepts, suggest code structure, and assist with debugging.
# The code was reviewed, modified, and tested for this assignment.
import json
import os
import random
import time
import uuid
from datetime import datetime

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    jsonify
)

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "modern-family-quiz-development-key"
)

# File locations
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
QUESTIONS_FILE = os.path.join(BASE_DIR, "questions.json")
HISTORY_FILE = os.path.join(BASE_DIR, "score_history.json")


# Load questions from the JSON file.
# AI assistance: ChatGPT helped draft this function and the quiz routes.
def load_questions():
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    questions = []

    for question_text, details in data.items():
        questions.append({
            "question": question_text,
            "options": details["answers"],
            "correct_answer": details["correct_answer"],
            "explanation": details["explanation"]
        })

    return questions


# Read saved user score history.
def load_score_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"users": {}}


# Save updated user score history.
def save_score_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


# Welcome page and user identification.
@app.route("/", methods=["GET", "POST"])
def index():
    history_data = load_score_history()

    if request.method == "POST":
        username = request.form.get("username", "").strip()

        if not username or len(username) > 30:
            return render_template(
                "index.html",
                returning_user=False,
                username="",
                history=[],
                error="Please enter a name between 1 and 30 characters."
            )

        session["user_id"] = uuid.uuid4().hex
        session["username"] = username

        history_data["users"].setdefault(
            session["user_id"], []
        )
        save_score_history(history_data)

        return redirect(url_for("start_quiz"))

    returning_user = "user_id" in session
    username = session.get("username", "")

    user_history = history_data["users"].get(
        session.get("user_id", ""), []
    )

    return render_template(
        "index.html",
        returning_user=returning_user,
        username=username,
        history=user_history
    )
# Allow returning users to change their username.
# Keep the same user ID so previous quiz scores are preserved.
@app.route("/change-name", methods=["POST"])
def change_name():
    if "user_id" not in session:
        return redirect(url_for("index"))

    new_name = request.form.get("username", "").strip()

    # Check that the new name is valid.
    if not new_name or len(new_name) > 30:
        return redirect(url_for("index"))

    # Update the username without changing the user's ID.
    session["username"] = new_name

    return redirect(url_for("index"))

# Start a new quiz and randomize questions and answers.
@app.route("/quiz")
def start_quiz():
    if "user_id" not in session:
        return redirect(url_for("index"))

    questions = load_questions()
    random.shuffle(questions)

    for question in questions:
        random.shuffle(question["options"])

    session["questions"] = questions
    session["question_number"] = 0
    session["score"] = 0
    session["incorrect_questions"] = []
    session["start_time"] = time.time()

    session.pop("feedback", None)
    session.pop("result_saved", None)

    return redirect(url_for("quiz"))


# Display the current question.
@app.route("/question")
def quiz():
    if "questions" not in session:
        return redirect(url_for("start_quiz"))

    questions = session["questions"]
    question_number = session["question_number"]

    if question_number >= len(questions):
        return redirect(url_for("results"))

    question = questions[question_number]

    return render_template(
        "quiz.html",
        question=question,
        question_number=question_number + 1,
        total_questions=len(questions),
        feedback=session.get("feedback")
    )


# Check the submitted answer.
# AI helped assit the coding. 
@app.route("/answer", methods=["POST"])
def answer():
    if "questions" not in session:
        return redirect(url_for("index"))

    # Prevent submitting multiple answers to one question.
    if "feedback" in session:
        return redirect(url_for("quiz"))

    questions = session["questions"]
    question_number = session["question_number"]

    if question_number >= len(questions):
        return redirect(url_for("results"))

    selected_answer = request.form.get("answer")
    question = questions[question_number]

    if selected_answer not in question["options"]:
        return redirect(url_for("quiz"))

    is_correct = selected_answer == question["correct_answer"]

    if is_correct:
        session["score"] += 1
    else:
        incorrect = {
            "question": question["question"],
            "correct_answer": question["correct_answer"],
            "explanation": question["explanation"]
        }

        missed = session.get("incorrect_questions", [])
        missed.append(incorrect)
        session["incorrect_questions"] = missed

    session["feedback"] = {
        "is_correct": is_correct,
        "selected_answer": selected_answer,
        "explanation": question["explanation"],
        "correct_answer": question["correct_answer"]
    }

    return redirect(url_for("quiz"))


# Move to the next question after feedback.
@app.route("/next", methods=["POST"])
def next_question():
    if "questions" not in session or "feedback" not in session:
        return redirect(url_for("index"))

    session["question_number"] += 1
    session.pop("feedback", None)

    if session["question_number"] >= len(session["questions"]):
        return redirect(url_for("results"))

    return redirect(url_for("quiz"))


# Display results and save the user's score.
@app.route("/results")
def results():
    if "questions" not in session:
        return redirect(url_for("index"))

    questions = session["questions"]
    total_questions = len(questions)

    # Only show results after all questions are completed.
    if session.get("question_number") != total_questions:
        return redirect(url_for("quiz"))

    score = session["score"]
    incorrect_count = len(session.get("incorrect_questions", []))

    elapsed = int(time.time() - session["start_time"])
    minutes, seconds = divmod(elapsed, 60)
    time_taken = f"{minutes} min {seconds} sec"

    history = load_score_history()
    user_id = session["user_id"]

    # Save the result only once.
    if not session.get("result_saved"):
        user_scores = history["users"].setdefault(user_id, [])

        user_scores.append({
            "score": score,
            "total_questions": total_questions,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
        })

        save_score_history(history)
        session["result_saved"] = True

    return render_template(
        "results.html",
        username=session["username"],
        score=score,
        total_questions=total_questions,
        percentage=round((score / total_questions) * 100),
        correct_count=score,
        incorrect_count=incorrect_count,
        time_taken=time_taken,
        incorrect_questions=session.get("incorrect_questions", [])
    )


# API: Return questions without revealing correct answers.
@app.route("/api/questions", methods=["GET"])
def api_questions():
    questions = load_questions()

    public_questions = [
        {
            "question": question["question"],
            "options": question["options"]
        }
        for question in questions
    ]

    return jsonify(public_questions)


# API: Return the current user's saved scores.
@app.route("/api/scores", methods=["GET"])
def api_scores():
    if "user_id" not in session:
        return jsonify({
            "error": "Please identify yourself first."
        }), 401

    history = load_score_history()

    return jsonify({
        "username": session["username"],
        "scores": history["users"].get(session["user_id"], [])
    })


if __name__ == "__main__":
    app.run(debug=True, port=5001)
