a, b, c = input("Expression: ").split(" ")
a = float(a)
c = float(c)

if (b == "+"):
    print(round(a + c,1))
elif (b == "-"):
    print(round(a - c,1))
elif (b == "*"):
    print(round(a * c,1))
if b == "/" and c != 0 :
    print(round(a / c,1))