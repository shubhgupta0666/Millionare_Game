#Who wants to be a millionaire game

checkpoint1=False
checkpoint2=False

solution=["a","b","c","d","a","b","c","d","a","b","c","d"]
Prize_value=[1000,2000,3000,4000,5000,6000,7000,8000,9000,10000,11000,12000]

def check(answer,correct):
    if answer==correct:
        print("Correct!")
        return True
    else:
        print(f"Wrong! The correct answer is {correct}")
        if checkpoint2==True and checkpoint1==True:
            print("You have reached checkpoint 2, you will get 10000")
            return False
        elif checkpoint1==True and checkpoint2==False:
            print("You have reached checkpoint 1, you will get 5000")
            return False
        else:
            print("You have not reached any checkpoint, you will get 0")
            return False

def play():
    for i in range(1,13):
        global checkpoint1
        global checkpoint2
        print("enter the solution for question",i)
        answer=input()
        if check(answer,solution[i-1])==False:
            break
        else:
            if i==5:
                checkpoint1=True
            if i==10:
                checkpoint2=True
            if i<12:
                print("Do you want to continue? (yes/no)")
                if input().lower()=="no":
                    print(f"You have won {Prize_value[i-1]}")
                    break
            if i==12:
                print("Congratulations! You have won 12000")

def reset():
    global checkpoint1
    global checkpoint2
    checkpoint1=False
    checkpoint2=False

play()
reset()