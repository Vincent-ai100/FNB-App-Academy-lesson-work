learner_name = input("Enter learner name: ") 

marks = float(input("Enter the marks: "))

subjects = ['accounting', 'business', 'economics']
if marks >= 80:
    print("pass !!!")
elif marks < 50:
    print("failed!!!!")  
elif marks < 40:
    print("needs intervention")  

