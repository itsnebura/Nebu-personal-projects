import random
import time

def hktrivia ():

    correctAns = 0
    totalTime = 0
    points = 0

    print("Hollow Knight Trivia Time!")

    questions = [
        {"question": "Who was infected while mining outside of crystal peak", "answer": "Myla"},
        {"question": "What's the maximum number of masks?", "answer": "9"},
        {"question": "Is the Knight (player) truly hollow?", "answer": "No"},
        {"question": "Who does the nailsmith model for after you don't kill him?", "answer": "Sheo"},
        {"question": "Who is Hornet's mother?", "answer": "Herrah"},
        {"question": "Who infected the bugs of Hallownest?", "answer": "The Radiance", "answer": "Radiance"},
        {"question": "How many bosses are in Hollow Knight?", "answer": "47"},
        {"question": "How many charms are in Hollow Knight?", "answer": "45"},
        {"question": "Who greets you at Dirtmouth?", "answer": "Elderbug"},
        {"question": "What is the secret bug that fixes objects around Hallownest?", "answer": "Menderbug"}
    ]

    random.shuffle(questions) # shuffles questions

    questions_to_ask = questions[:5] # limits number of questions asked to 5

    for q in questions_to_ask:
        print(q["question"])
        startTime = time.time() # start the timer

        userAnswer = input("Your answer: ").strip() # gets the users answer without any extra spaces

        endTime = time.time() # ends the timer
        elapsed = endTime - startTime # records the time it took
        totalTime += elapsed # adds to the total time

        if elapsed >= 20:
            print("Took to long!")
        elif userAnswer.lower() == q["answer"].lower():
            print("Correct!")
            correctAns += 1
            if elapsed <= 3:
                points += 3
                print("That was fast! +3 points!\n")
            elif elapsed > 3 and elapsed <= 10:
                points += 2
                print("Great! +2 points!\n")
            elif elapsed > 10:
                points += 1
                print("Good! +1 point\n")
        else:
            print("Wrong.")
            print(f"The right answer is {q["answer"]}." )

        print(f"Time taken: {elapsed:.2f} seconds.\n")

    print(f"Quiz finished! Your final score was {correctAns}/5!")
    print(f"Your total time was {totalTime:.2f} seconds!")
    print(f"You got {points} out of the possible 15 points!")

hktrivia()