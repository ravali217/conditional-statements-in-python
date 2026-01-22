
# 2.Take marks input from user.
# 3.Use if-elif-else to determine grade.
# 4.Add logical operators (and, or).
# 5.Handle invalid marks using conditions.
# 6.Display proper messages for each grade.
# 7.Nest conditions to simulate real business rules.
# 8.Refactor code to improve readability.
# 9.Test with multiple inputs

marks=input("enter the scores:")
if marks.isdigit():
    marks=int(marks)
    
    if marks>0 and marks<100:
        if marks>90 and marks<100:
            print("grade A")
        elif marks>80 and marks<=90:
            print("grade B")
        else:
            print("pass")
    else:
        print("enter valid marks")
else:
    print("enter the valid marks")
