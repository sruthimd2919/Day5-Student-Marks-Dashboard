student_name = input("Enter Student name: ")
maths = float(input("Enter Maths Marks: "))
science = float(input("Enter Scienc Marks: "))
english = float(input("Enter English Marks: "))

total = maths + science + english
mean = total / 3
percentage = (total / 300) * 100

print("\n   STUDENT MARKS DASHBOARD   ")
print("Student Name: ",student_name)
print("Total: ",total)
print("Mean: ",mean)
print("Percentage: ",percentage)

if percentage >= 90:
    remark = "Excellent"
elif percentage >= 70:
    remark = "Very good"
elif percentage >= 65:
    remark = "Good"
elif percentage >= 35:
    remark = "Pass"
else:
    remark = "Fali"
print("Remark : ",remark)
        