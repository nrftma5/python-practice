def quiz():
    questions = ["What is the capital of Australia? ", "Which planet is closest to the Sun? ",
                 "How many bones does an adult human have? ", "What is the chemical symbol for gold? ",
                 "Which is the largest ocean on Earth? "]
    answers = ["canberra", "mercury", "206", "au", "pacific"]

   
    user_ans = ""
    score = 0
    
  
    
  

    for x in range (0, len(questions)):
        user_ans = input(questions[x])
        tries = 2

        while user_ans.lower() != answers[x] and tries !=0:
             print(f"Not quite, try again! You have {tries} tries remaining")
             user_ans = input(questions[x])
             tries -=1

        if user_ans.lower() == answers[x]:
         score +=1
         print("Correct!")
        else:
            print("Sorry, you ran out of tries.  ")

    return score



print("Welcome to this general knowledge quiz!  ")
score = quiz()
print (f"You scored {score}/5")

with open('highscore.txt', "r") as file:
    highscore = int(file.read())
if score > highscore:
    with open ("highscore.txt", "w") as file:
     file.write(str(score))
    print(f"Congrats, you beat your old highscore! The new highscore is {score}/5  ")
else:
   print(f"You didn't beat your old highscore. Better luck next time. (Highscore = {highscore}/5)  ")



