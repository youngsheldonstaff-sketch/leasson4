#taking input 

Withdrawl = int(input ("please anter an amount:  "))



note_1=Withdrawl//100
note_2=(Withdrawl%100)//50
note_3=((Withdrawl%100)%50)//10

#printing
print ("notes of 100",note_1)
print ("notes of 50",note_2)
print ("notes of 10",note_3)