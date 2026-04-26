from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

questions = [
    {
        "id": 1,
        "question": "What does CI/CD stand for?",
        "options": ["A) Continuous Integration/Continuous Delivery",
                    "B) Code Integration/Code Delivery",
                    "C) Continuous Input/Continuous Data",
                    "D) None of the above"],
        "answer": "A"
    },
    {
        "id": 2,
        "question": "Which tool is used for containerization?",
        "options": ["A) Jenkins", "B) Git", "C) Docker", "D) Python"],
        "answer": "C"
    },
    {
        "id": 3,
        "question": "What is Git used for?",
        "options": ["A) Running apps", "B) Version control",
                    "C) Building containers", "D) Testing code"],
        "answer": "B"
    },
    {
        "id": 4,
        "question": "What is Jenkins primarily used for?",
        "options": ["A) Database management", "B) Automation of CI/CD pipelines",
                    "C) Frontend development", "D) Containerization"],
        "answer": "B"
    },
    {
        "id": 5,
        "question": "What command builds a Docker image?",
        "options": ["A) docker run", "B) docker pull",
                    "C) docker build", "D) docker start"],
        "answer": "C"
    }
]

@app.route('/')
def home():
    return render_template('index.html', questions=questions)

@app.route('/submit', methods=['POST'])
def submit():
    data = request.json
    score = 0
    results = []
    for q in questions:
        user_answer = data.get(str(q['id']), '')
        correct = user_answer == q['answer']
        if correct:
            score += 1
        results.append({
            "id": q['id'],
            "correct": correct,
            "correct_answer": q['answer']
        })
    return jsonify({
        "score": score,
        "total": len(questions),
        "percentage": round((score / len(questions)) * 100, 2),
        "results": results
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
