a=int(input("Enter a no:"))
b=int(input("Enter a no:"))
c=int(input("Enter a no:"))    
if a==b or b==c:
    print("Equal Number")
elif  a>b and a>c:
    print(a,"Is Greatest no.")    
elif  b>a and b>c: 
    print(b,"Is Greatest no.")
else:
    print(c,"Is Greatest no.")       