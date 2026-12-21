def chkdivisible(A):
    if A % 3 == 0 and A % 5 == 0:

        print("divisible by  3 and 5")

    else:
        print(" not divisible by 3 and 5")

A = int(input("Enter the number: "))

chkdivisible(A) 
