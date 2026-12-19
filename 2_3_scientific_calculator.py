# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit 2 | Q2.3
import math
class NegativeSqrtError(Exception): pass
history=[]
while True:
    print("\n1 Add 2 Subtract 3 Multiply 4 Divide 5 Power 6 Square root 7 Log 8 Sin 9 Cos 0 Exit")
    ch=input("Choice: ")
    if ch=="0": break
    try:
        if ch in ("1","2","3","4","5"):
            a=float(input("First number: ")); b=float(input("Second number: "))
            if ch=="1": result=a+b
            elif ch=="2": result=a-b
            elif ch=="3": result=a*b
            elif ch=="4": result=a/b
            else: result=a**b
        elif ch=="6":
            a=float(input("Number: "))
            if a<0: raise NegativeSqrtError("Negative square root")
            result=math.sqrt(a)
        elif ch=="7":
            a=float(input("Number: ")); result=math.log(a)
        elif ch in ("8","9"):
            a=float(input("Angle in degrees: "))
            result=math.sin(math.radians(a)) if ch=="8" else math.cos(math.radians(a))
        else:
            print("Invalid choice"); continue
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as e:
        print("Error:",e)
    else:
        history.append((ch,result)); print("Result:",result)
    finally:
        print("Audit: calculation attempt completed")
print("Valid history:",history)
