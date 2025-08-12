def powerof4(n):
    count = 0
    if (n & (~(n & (n-1)))):
        while(n>1):
            n>>=1
            count +=1
        if (count % 2 == 0):
            return True
        else:
            return False

n2 = int(input("Give number: "))
if (powerof4(n2)):
    print("Number is in the power of 4")
else:
    print("Number isnt in the power of 4")