def run_quiz():
    questions = [
        {
            "question": "What is the capital of Pakistan?",
            "options": ["A. Lahore", "B. Islamabad", "C. Karachi", "D. Peshawar"],
            "answer": "B"
        },
        {
            "question": "Which language is used for AI and Data Science?",
            "options": ["A. Python", "B. HTML", "C. CSS", "D. PHP"],
            "answer": "A"
        },
        {
            "question": "2 + 8 = ?",
            "options": ["A. 12", "B. 8", "C. 10", "D. 9"],
            "answer": "C"
        },
        {
            "question": "Which keyword is used to define a function in Python?",
            "options": ["A. function", "B. define", "C. def", "D. fun"],
            "answer": "C"
        },
        {
            "question": "Who developed Python?",
            "options": [
                "A. Dennis Ritchie",
                "B. James Gosling",
                "C. Guido van Rossum",
                "D. Elon Musk"
            ],
            "answer": "C"
        }
    ]

    score = 0

    print("===== Welcome to the Python Quiz =====")

    for i, q in enumerate(questions, start=1):
        print(f"\nQuestion {i}: {q['question']}")
        for option in q["options"]:
            print(option)

        user_answer = input("Enter your answer (A/B/C/D): ").upper()

        if user_answer == q["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer is {q['answer']}.")

    print("\n===== Quiz Finished =====")
    print(f"Your Score: {score}/{len(questions)}")

    percentage = (score / len(questions)) * 100
    print(f"Percentage: {percentage:.2f}%")

    if percentage >= 80:
        print("Grade: A 🎉")
    elif percentage >= 60:
        print("Grade: B 👍")
    elif percentage >= 40:
        print("Grade: C")
    else:
        print("Grade: F")


run_quiz()
