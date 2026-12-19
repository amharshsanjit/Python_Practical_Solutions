# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit 2 | Q2.2
operations = 0
def fib(n):
    return n if n < 2 else fib(n-1)+fib(n-2)
def fact(n):
    return 1 if n < 2 else n*fact(n-1)
def rec_sum(a):
    return 0 if not a else a[0]+rec_sum(a[1:])
def binary_search(a, x):
    if not a: return -1
    m = len(a)//2
    if a[m] == x: return m
    return binary_search(a[:m], x) if x < a[m] else (m+1+bsearch(a[m+1:], x))
def bsearch(a, x):
    if not a: return -1
    m=len(a)//2
    if a[m]==x: return m
    r=bsearch(a[:m],x) if x<a[m] else bsearch(a[m+1:],x)
    return r if x<a[m] or r<0 else m+1+r
def greet(name="Student"): return "Hello "+name
def info(**kwargs): return kwargs
def count_op():
    global operations
    operations += 1
    return operations
while True:
    print("\n1 Fibonacci 2 Factorial 3 List sum 4 Binary search 5 Pipeline 6 Scope/functions 0 Exit")
    ch=input("Choice: ")
    if ch=="0": break
    if ch=="1":
        n=int(input("n: ")); print([fib(i) for i in range(n)])
    elif ch=="2": print(fact(int(input("n: "))))
    elif ch=="3": print(rec_sum(list(map(int,input("Numbers: ").split()))))
    elif ch=="4":
        a=sorted(map(int,input("Numbers: ").split())); x=int(input("Search: ")); print("Index:",bsearch(a,x))
    elif ch=="5":
        a=list(map(int,input("Numbers: ").split()))
        clean=list(filter(lambda x:x>=0,a)); evens=list(filter(lambda x:x%2==0,clean))
        print("Clean:",clean,"Evens:",evens,"Discounted:",list(map(lambda x:x*.9,evens)),
              "Squared:",list(map(lambda x:x*x,evens)))
    elif ch=="6":
        print(greet(input("Name (blank for default): ") or "Student"))
        print(info(unit=2, topic="functions"), "Operations:",count_op())
    else: print("Invalid choice")
