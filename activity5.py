num=int(input("enter a number: "))
r=num%3
r2=num%20
r3=num%15
r4=num%5
if r==0:
    print("buzz")
if r2==0:
    print("twist")
if r3==0:
    pass
if r4==0:
    print("fizz")