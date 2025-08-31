import random

def generate_question(): operations = ["+", "-", "*", "/"] num1 = random.randint(1, 20) num2 = random.randint(1, 20) op = random.choice(operations)

# Avoid division by zero
if op == "/":
    num2 = random.randint(1, 10)
    question = f"{num1 * num2} / {num2}"
    answer = num1
else:
    question = f"{num1} {op} {num2}"
    answer = eval(question)

return question, round(answer, 2)

def math_quiz(): score = 0 total_questions = 5

print("Welcome to the Math Quiz Game! 🎉")
print("You will get 5 random questions. Let's start!\n")

for i in range(total_questions):
    question, answer = generate_question()
    print(f"Q{i+1}: {question} = ?")

    try:
        user_answer = float(input("Your answer: "))
        if user_answer == answer:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer was {answer}\n")
    except ValueError:
        print("❌ Invalid input! Skipped question.\n")

print("Game Over! 🎮")
print(f"Your final score: {score}/{total_questions}")

if name == "main": math_quiz()
