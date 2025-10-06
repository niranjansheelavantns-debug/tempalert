a=float(input("Enter temprature in celsius:"))
if a<0:
    print("COLD!!")
elif a<=24:
    print("NORMAL!!")
else:
    print("HOT!!")

f=a*(9/5)+32
print("temprature in fahrenheit is:",f)
