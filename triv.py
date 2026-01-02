import requests
import random
import html

EDUCATION_CATEGORY_ID = 9
API_URL = f"https://opentdb.com/api.php?amount=10&category={EDUCATION_CATEGORY_ID}&type=multiple"

def get_education_questions():
    try:
        response = requests.get(API_URL)
        if response.status_code == 200:
            data = response.json()
            if data["response_code"] == 0 and data["results"]:
                return data["results"]
    except:
        pass
    return None

def run_quiz():
    questions = get_education_questions()
    if not questions:
        print("Failed to fetch educational questions!")
        return
    score = 0
    print("\nWelcome to the Education Quiz!\n")
    for q in questions:
        question = html.unescape(q["question"])
        correct = html.unescape(q["correct_answer"])
        incorrects = [html.unescape(i) for i in q["incorrect_answers"]]

        options = incorrects + [correct]
        random.shuffle(options)

        print("\nQuestion:")
        print(question)

        for i, opt in enumerate(options, 1):
            print(f"{i}. {opt}")

        while True:
            try:
                choice = int(input("\nYour answer (1-4): "))
                if 1 <= choice <= 4:
                    break
                else:
                    print("Invalid input! Please enter 1-4.")
            except ValueError:
                print("Invalid input! Please enter 1-4.")

        if options[choice-1] == correct:
            print("/ Correct!")
            score += 1
        else:
            print(f"X Wrong! Correct answer: {correct}")
    print("\n---")
    print(f"Final Score: {score}/{len(questions)}")
    print(f"Percentage: {(score/len(questions))*100:.1f}%")
    print("---")
if __name__ == "__main__":
    run_quiz()