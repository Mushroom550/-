def numbers(num1, num2):
    start=min(num1, num2)
    end=max(num1, num2)
    for i in range(start+1, end):
        if i%2==0:
            print(i, end=" ")
numbers(7, 21)
