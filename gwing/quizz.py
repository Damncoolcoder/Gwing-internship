playing=input("Do you want to play? ")

if playing.lower()!="yes":
    quit()
    
print("okay! lets play :)")
score = 0
answer=input("what does cpu stands for? ")
if answer.lower()=="central processing unit":
    print("correct! ")
    score+=1
else:
    print("incorrect!")

answer=input("what does moi stands for? ")
if answer.lower()=="medium of instructions":
    print("correct! ")
    score+=1
else:
    print("incorrect!")
    
answer=input("what does ui stands for? ")
if answer.lower()=="user interface":
    print("correct! ")
    score+=1
else:
    print("incorrect!")    
print("you got " + str(score) + " quetions correct")
print("you got " + str(score/3)(*100) + " %")