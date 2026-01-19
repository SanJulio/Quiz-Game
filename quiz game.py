import random

questions = [
    {
        "Question": "What does CPU stand for?",
        "Options": [
            "A) Central Processing Unit", 
            "B) Computer Personal Unit", 
            "C) Central Program Utility", 
            "D) Control Processing User"
        ],
        "Answer": "A"
    },
    {
        "Question": "What is the output of: 2 + 3 * 4 ?",
        "Options": [
            "A) 20", 
            "B) 14", 
            "C) 24", 
            "D) 9"
        ],
        "Answer": "B"
    },
    {
        "Question": "Which data type is: \"hello\" ?",
        "Options": [
            "A) int", 
            "B) float", 
            "C) str", 
            "D) bool"
        ],
        "Answer": "C"
    }
]

while True:
    Score = 0
    random.shuffle(questions)

    print("\n=== Quiz Game ===")

    for i, q in enumerate(questions, start=1):
        print(f"\nQuestion {i}: {q['Question']}")
        for option in q["Options"]:
            print(option)
    
        user_answer = input("Your answer (A/B/C/D): ").strip().upper()

        if user_answer == q["Answer"]:
            print("Correct!")
            Score += 1
        else:
            print(f"Wrong! The correct answer was {q['Answer']}")

    print(f"\nFinal Score: {Score}/{len(questions)}")

    play_again = input("Play again? (yes/no): ").strip().lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break