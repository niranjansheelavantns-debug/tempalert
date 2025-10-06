a=int(input("enter your marks of subject 1:"))
b=int(input("enter your marks of subject 2:"))
c=int(input("enter your marks of subject 3:"))
d=int(input("enter your marks of subject 4:"))
e=int(input("enter your marks of subject 5:"))
avg=(a+b+c+d+e)/5
print("the average marks of student is:",avg)
if avg>=90:
    print("grade:A+")
elif avg>=80:
    print("grade:A")
elif avg>=70:
    print("grade:B")
elif avg>=60:
    print("grade:C")
elif avg>=40:
    print("grade:D")
else:
    print("FAIL")