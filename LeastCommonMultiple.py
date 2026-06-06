Number_1=int(input("Enter the first number:"))
Number_2=int(input("Enter the second number:"))

greater_number=max(Number_1,Number_2)
while True:
    if greater_number%Number_1==0 and greater_number%Number_2==0:
        lcm=greater_number
        break
    greater_number+=1
print("LCM is",lcm)