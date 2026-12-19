# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit 1 | Q1.1
while True:
    print("\n1.Prime factors/check  2.Armstrong/palindrome  3.GCD/LCM  4.Pyramid  5.Future option  0.Exit")
    try:
        ch = int(input("Choice: "))
    except ValueError:
        print("Enter a number"); continue
    if ch == 0: break
    if ch == 1:
        n = int(input("Number: "))
        if n < 2: print("No prime factors")
        else:
            x, factors = n, []
            for i in range(2, int(n**0.5)+1):
                while x % i == 0:
                    factors.append(i); x //= i
            if x > 1: factors.append(x)
            print("Prime:", len(factors) == 1 and factors[0] == n)
            print("Factors:", factors)
    elif ch == 2:
        n = input("Number: ")
        print("Palindrome:", n == n[::-1])
        print("Armstrong:", n.isdigit() and int(n) == sum(int(d)**len(n) for d in n))
    elif ch == 3:
        a, b = int(input("A: ")), int(input("B: "))
        x, y = a, b
        while y: x, y = y, x % y
        print("GCD:", abs(x), "LCM:", abs(a*b)//abs(x) if x else 0)
    elif ch == 4:
        rows = int(input("Rows: "))
        for i in range(1, rows+1):
            for j in range(1, i+1): print(j, end=" ")
            print()
    elif ch == 5:
        pass
    else:
        print("Invalid choice"); continue
