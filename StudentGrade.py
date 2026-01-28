n1=int(input("enter your first number"))
n2=int(input("enter your second number"))
n3=int(input("enter your third number"))
n4=int(input("enter your fourth number"))
n5=int(input("enter your fifth number"))
total=n1+n2+n3+n4+n5
percentage=float((total/500)*100)
if percentage>=75:
    print("Grade A")
elif percentage>=50 and percentage<75:
    print("Grade B")
elif percentage>=30 and percentage<50:
    print("Grade C")
elif percentage>=30:
    print("Grade F")
else:
    print("Invalid data")