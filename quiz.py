print("WELCOME TO ONLINE QUIZ APPLICATION")
print("--------------------------------")

name = input("Enter your name: ")
print("\nHello", name)
print("Answer the following questions\n")

score = 0
subject_score = {
    "RASONING": 0,
    "QUANTITATIVE": 0,
    "GENERAL KNOWLEDGE": 0,
    "ENGLISH": 0
}
questions = [
       # RASONING
    {
        "question": "Which number comes next in the series: 2, 4, 8, 16, ...?",
        "options": [" 18", " 20", " 32", " 24"],
        "answer": "C",
        "subject": "RASONING"
    },
    {
        "question": "if CAT = DBU, then DOG = ?",
        "options": [" EPH", " EOG", " EOH", " FPH"],
        "answer": "A",
        "subject": "RASONING"
    },
    {
        "question": "Find the odd one out: Apple, Banana, Carrot, Grape",
        "options": [" Apple", " Banana", " Carrot", " Grape"],
        "answer": "C",
        "subject": "RASONING"
    },
    {
        "question": "If 3x + 5 = 20, what is the value of x?",
        "options": [" 5", " 10", " 15", " 20"],
        "answer": "A",
        "subject": "RASONING"
    },
    {
        "question": "what is the next number in the sequence: 1, 4, 9, 16, ...?",
        "options": [" 10", " 11", " 12", " 13"],
        "answer": "C",
        "subject": "REASONING"
    },
    #QUANTITATIVE
    {   
        "question": "What is 15% of 200?",
        "options": [" 25", " 30", " 35", " 40"],
        "answer": "B",  
        "subject": "QUANTITATIVE"
    },
    {
        "question": "If a car travels at a speed of 60 km/h, how far will it travel in 3 hours?",
        "options": [" 120 km", " 150 km", " 180 km", " 200 km"],
        "answer": "C",
        "subject": "QUANTITATIVE"
    },
    {
        "question": "What is the value of π (pi) up to two decimal places?",
        "options": [" 3.12", " 3.14", " 3.16", " 3.18"],
        "answer": "B",
        "subject": "QUANTITATIVE"
    },
    {
        "question": "If you buy 3 items priced at $20, $30, and $50, what is the total cost?",
        "options": [" $90", " $100", " $110", " $120"],
        "answer": "B",
        "subject": "QUANTITATIVE"
    },
    {
        "question": "If the cost price of a product is $80 and it is sold for $100, what is the profit percentage?",
        "options": [" 15%", " 20%", " 25%", " 30%"],
        "answer": "B",
        "subject": "QUANTITATIVE"
    },
    #GENERAL KNOWLEDGE
    {
        "question": "What is the capital of India?",
        "options": [" MUMBAI", " NEW DELHI", " KOLKATA", " BANGALORE"],
        "answer": "B",
        "subject": "GENERAL KNOWLEDGE"
    },
    {
         "question": "Who is the Prime Minister of India?",
         "options": [" ARVIND KEJRIWAL", " NARENDRA MODI", " MANMOTHAN SINGH", " P V NARASIMHA RAO"],
         "answer": "B",
         "subject": "GENERAL KNOWLEDGE"
    },
    {
         "question": "Which is the largest planet in our solar system?",
         "options": [" EARTH", " JUPITER", " MERCURY", " VENUS"],
         "answer": "B",
         "subject": "GENERAL KNOWLEDGE"
    },
    {       
        "question": "Who wrote the play 'Romeo and Juliet'?",
        "options": [" Charles Dickens", " William Shakespeare", " Mark Twain", " Jane Austen"],
        "answer": "B",
        "subject": "GENERAL KNOWLEDGE"
    },
    {
        "question": "What is the chemical symbol for water?",
        "options": [" CO2", " H2O", " O2", " NaCl"],
        "answer": "B",
        "subject": "GENERAL KNOWLEDGE"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": [" Venus", " Mars", " Jupiter", " Saturn"],
        "answer": "B",
        "subject": "GENERAL KNOWLEDGE"
    },      
    {
        "question": "Who is known as the 'Father of Computers'?",
        "options": [" Alan Turing", " Charles Babbage", " Bill Gates", " Steve Jobs"],
        "answer": "B",
        "subject": "GENERAL KNOWLEDGE"  
    },
    {
        "question": "What is the largest mammal in the world?",
        "options": [" Elephant", " Blue Whale", " Giraffe", " Great White Shark"],
        "answer": "B",
        "subject": "GENERAL KNOWLEDGE"
    } ,  
    #ENGLISH
    {           
        "question": "Choose the correct synonym for 'Happy':",
        "options": [" Sad", " Joyful", " Angry", " Tired"],
        "answer": "B",
        "subject": "ENGLISH"
    },
    {
        "question": "What is the plural form of 'Child'?",
        "options": [" Childs", " Children", " Childes", " Childrens"],
        "answer": "B",
        "subject": "ENGLISH"
    },
    {
        "question": "Identify the verb in the following sentence: 'She runs every morning.'",
        "options": [" She", " Runs", " Every", " Morning"],
        "answer": "B",
        "subject": "ENGLISH"
    },
    {
        "question": "Choose the correct article for the word 'Apple':",
        "options": [" A", " An", " The", " No article needed"],
        "answer": "B",
        "subject": "ENGLISH"
    },
    {
        "question": "What is the past tense of 'Go'?",
        "options": [" Goed", " Went", " Gone", " Going"],
        "answer": "B",
        "subject": "ENGLISH"
    }   
]

q_no = 1
for q in questions:
    print(f"\n{q_no}. {q['question']}")
    print("A.", q["options"][0])
    print("B.", q["options"][1])
    print("C.", q["options"][2])    
    print("D.", q["options"][3])       

    while True:
        answer = input("Enter your answer (A/B/C/D): ").upper()
        if answer in ["A", "B", "C", "D"]:
            break
        else:
            print("Invalid input. Please enter A, B, C, or D.")

    if answer == q["answer"]:
        print("Correct!")
        score += 1
        subject_score[q["subject"]] += 1
    else:
        print("Incorrect!")
        print("The correct answer is:", q["answer"])
        print("Your score is:", score)
        
        q_no += 1             
print("\nSubject-wise Scores:")
for sub, sc in subject_score.items():
    print(sub, ":", sc)


print("\nQuiz Over!")
print("Your final score is:", score, "out of" , len(questions))    
 
percentage = (score / len(questions)) * 100
print("You scored", percentage, "%")        
if percentage >= 80:
    print("Grade: A")   
elif percentage >= 60:
    print("Grade: B")  
else:
    print("Grade: C")


import time
start_time = time.time()    
TIME_LIMIT = 120 # 2 minutes in seconds
current_time = time.time()

if current_time - start_time > TIME_LIMIT:
    print("\nTime over! The quiz has ended.")
with open("results.txt", "a"):
    file = open("results.txt", "a")
    file.write(f"Name: {name}, Score: {score}/{len(questions)} out of {len(questions)}, Percentage: {percentage}%, Grade: {'A' if percentage >= 80 else 'B' if percentage >= 60 else 'C'}\n")
    file.close()
    print("Your results have been saved to results.txt")
