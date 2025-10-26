#taking input

print ("enter marks in each subject")

maths = int(input("maths "))
english = int(input("english"))
physics = int(input("physics"))


#finding out percentage

add= maths+english+physics

totalpercent=(add/300)*100
print ("your percent is ",totalpercent,"%")
