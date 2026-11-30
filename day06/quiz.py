import random

QUESTIONS = [
    {
        "question": "What does LLM stand for?",
        "options": ["Large Language Model", "Long Learning Machine",
                    "Linked Logic Module", "Light Language Mode"],
        "answer": 1,
    },
    {
        "question": "Which symbol gives the remainder of a division in Python?",
        "options": ["%", "//", "&", "^"],
        "answer": 1,
    },
    {
        "question": "What type does input() always return?",
        "options": ["int", "float", "str", "bool"],
        "answer": 3,
    },
    {
        "question": "What does len([4, 5, 6]) return?",
        "options": ["2", "3", "4", "6"],
        "answer": 2,
    },
    {
        "question": "Which keyword leaves a loop immediately?",
        "options": ["stop", "exit", "break", "end"],
        "answer": 3,
    },
    {
        "question": "In a Python list, the first item is at position...",
        "options": ["0", "1", "-1", "2"],
        "answer": 1,
    },
]

def ask_question(number, data):
    print(f"Q.{number}: {data["question"]}")
    for i, option in enumerate(data["options"], start=1):
        print(f"{i}. {option}")
    while True:
        answer = input("Answer: ").strip()
        try:
            if int(answer):
                if 1 <= int(answer) <= 4:
                    return int(answer) == data["answer"]
                else:
                    print("Please enter a valid option number(1 - 4).")
            else:
                print("Please enter a number(1 - 4).")
        except ValueError:
            print("Please enter a valid option from (1 - 4).")

            
def start_quiz():
    questions = QUESTIONS.copy()
    random.shuffle(questions)
    score = 0
    for number, data in enumerate(questions, start=1):
        if ask_question(number, data):
            score+=1
    return score

def main():
    print("Welcome to the Python Quiz!")
    score = start_quiz()
    print(f"Your final score is: {score}/{len(QUESTIONS)}")

main()