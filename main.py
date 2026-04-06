coontinue = "yes"
calculation = []
answer = 1
new_number = 0
while coontinue == "yes":
    new_number = int(input("What do you want the next number in the calculation to be?"))
    calculation.append(new_number)
    coontinue = input ("Do you want to add another number to the calculation?")
    new_number = 0
for i in range(len(calculation)):
    answer *= calculation[i]
print ("The answer to your calculation is", answer)