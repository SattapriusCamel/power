def powerof2(n):
    if (n == 0):
        return 0
    if ((n & (~(n - 1)))==n):
        return 1
    return 0

i1 = int(input("Write a number: "))
if (powerof2(i1)):
    print("\nThe number is in the power of 2")
else:
    print("\nThe number isn't in the power of 2")