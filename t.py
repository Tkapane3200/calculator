
def add(x ,y):
    return x+y
def sub(x,y):
    return x-y
def mul(x,y):
    return(x*y)
def div(x,y):
    if y ==0:
        return "erroe: div bye zero"
    return x/y
print("=== simple calculator ===")
print("choose operation:")
print("1. Add (+)")
print("1. sub (-)")
print("3. mul(*)")
print("4. div(/)")
op = input("enter ypur choice (+,-,*,/):")
a = float(input("enter first number:"))
b =float (input("enter second number:"))
if op == '+':
    result = add(a,b)
elif op == '-':
    result = sub(a-b)
elif op == '*':
    result = mul(a*b)
elif op == '/':
    result = div(a/b)
else:
    result = "invalid operator"
print("Result:", result)