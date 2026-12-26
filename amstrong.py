n = int(input("Enter a number: "))
a = n
total = 0
p = len(str(n))

while a > 0:
    d= a % 10
    total += d ** p
    a //= 10

if total == n:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
