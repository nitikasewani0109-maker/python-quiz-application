# Quiz Application
ADMIN_PASSWORD=1234
QUESTION_SIZE=6
QUESTION_FILE="question.txt"
REVIEW_FILE="review.txt"
SCORE_FILE="score.txt"
# Function
# reads all questions from the file
def file_call():
    try:
        with open(QUESTION_FILE,'r') as f:
            lines=f.readlines()
        return lines
    except FileNotFoundError:
        return[]
def answer_():
        while True:
            try:
                question_answer=int(input("Enter your Answer:"))
                return question_answer
            except ValueError:
                print("Enter your anwer as integer")
# Starts the quiz
def questions_():
    lines=file_call()
    score=0
    for i in range(0,len(lines),QUESTION_SIZE):
        for j in range(i,i+QUESTION_SIZE-1):
            print(lines[j],end="")
        question_answer=answer_()
        with open(REVIEW_FILE,'a') as f:
            f.write(str(question_answer)+'\n')
        if str(question_answer)==lines[i+QUESTION_SIZE-1].strip():
            score+=1
        
    return score
# Add new questions
def admin_add_question():
    add_question=input("Enter the question:")
    option_1=input("option 1:")
    option_2=input("option 2:")
    option_3=input("option 3:")
    option_4=input("option 4:")
    while True:
        try:
            ask_answer=input("Answer:")
        except ValueError:
            print("Enter the anwer as integer")
            continue
    with open(file_name,'a') as f:
        f.write(add_question+'\n'+option_1+'\n'+option_2+'\n'+option_3+'\n'+option_4+'\n'+ask_answer+'\n')
    print("Question added successfully")
def admin_view_questions():
    lines=file_call()
    for i in range(0,len(lines)):
        print(lines[i])
def admin_delete_question():
    delete_question=input("Enter the question to delete:")
    lines=file_call()
    found=False
    with open(QUESTION_FILE,'w') as f:
        for i in range(0,len(lines),QUESTION_SIZE):
            if delete_question==lines[i].strip():
                found=True
            else:
                for j in range(i,i+QUESTION_SIZE):
                    f.write(lines[j])
        if found:
            print("Question deleted successfully")
        else:
            print("Question not found")
    
while True:
    print("\n====Welcome to the Quiz challenge=====")
    print("\n1. Start quiz")
    print("2. View High score")
    print("3. Review Previous quiz")
    print("4. Admin panel")
    print("5. Exit")
   
    try:
        choice=int(input("Enter the choice:"))
    except ValueError:
        print("Enter the input as number:")
        continue
    if choice==1:
        with open(REVIEW_FILE,"w") as f:
            pass
        score=questions_()
        print("Your score is",score)
        with open(SCORE_FILE,'r') as f:
            data=int(f.read())
        if data<score:
            with open(SCORE_FILE,'w') as f:
                f.write(str(score))
    elif choice==2:
        with open(SCORE_FILE,'r') as f:
            data=f.read()
        print("Your high score is",data)
    
    elif choice==3:
        print("=========Review previous Quiz===========")
        
        lines=file_call()
        answer_index=0
        for i in range(0,len(lines),QUESTION_SIZE):
            for j in range(i,i+QUESTION_SIZE-1):
                print(lines[j],end="")
            print("Correct answer:",lines[i+QUESTION_SIZE-1])
            with open(REVIEW_FILE,"r") as f:
                answer=f.readlines()
            print("Your answer:",answer[answer_index].strip())
            answer_index+=1    
    
    elif choice==4:
        password=int(input("Enter admin password:"))
        if password==ADMIN_PASSWORD:
            print("\n=======ADMIN PANEL========")
            print("1. Add Questions")
            print("2. View Questions")
            print("3. Delete Questions")
            print("4. Back")
            try:
                ask=int(input("Enter the choice:"))
            except ValueError:
                print("Enter the input as number:")
                continue
            if ask==1:
                admin_add_question()
            elif ask==2:
                admin_view_questions()
            elif ask==3:
                admin_delete_question()
            elif ask==4:
                break
            else:
                print("Invalid input")
        else:
            print("Wrong password")
    elif choice==5:
        break
        
    else:
        print("Invalid input") 
