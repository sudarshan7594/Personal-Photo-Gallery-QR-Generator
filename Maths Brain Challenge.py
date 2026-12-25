
import random

print("MATHS BRAIN CHALLENGE")
print("----------------------")

questions = [
    ("5 * 5 + 5 = ?", "30"),
    ("8 * 4 - 2 = ?", "30"),
    ("100 / 10 + 5 = ?", "15"),
    ("7 * 3 - 4 = ?", "17"),
    ("12 * 2 + 6 = ?", "30"),
    ("9 * 9 = ?", "81"),
    ("15 + 25 = ?", "40"),
    ("50 - 18 = ?", "32"),
    ("6 * 7 = ?", "42"),
    ("144 / 12 = ?", "12")
]

random.shuffle(questions)
questions = questions[:5]

score = 0

for q, ans in questions:
    print("\nQuestion:", q)
    user = input("Enter your answer: ")

    if user == ans:
        print("Correct Answer!")
        score += 10
    else:
        print("Wrong Answer! Correct:", ans)

print("\nGAME OVER!")
print("Your Total Score:", score, "/ 50")

if score >= 30:
    print("Excellent Performance!")
else:
    print("Keep Practicing!")
