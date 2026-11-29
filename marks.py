print("College Result and Grade Analyzer")
student_name = input("Enter the student's name: ")
math=float(input("Enter the marks obtained in mathematics: "))
physics=float(input("Enter the marks obtained in physics: "))
chemistry=float(input("Enter the marks obtained in chemistry: "))
if (0<=math<=100) and (0<physics<=100) and (0<=chemistry<=100):
    total_marks=math+physics+chemistry
    percentage=(total_marks/300)*100
    print(f"Student_name: {student_name}")
    print(f"Total marks: {total_marks:.2f}")
    print(f"Percentage: {percentage:.2f}%")
    if(percentage>=90):
        print("Grade A")
    elif(percentage>=80):
        print("Grade B")
    elif(percentage>=70):
        print("Grade C")
    elif(percentage>=60):
        print("Grade D")
    else:
        print("Grade F")
else:
    print("Invalid Input: (Enter marks between 0 and 100)")
              
