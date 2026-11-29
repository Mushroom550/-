def square(side, simvol, isis):
    for i in range(side):
        if isis or i==0 or i==side-1:
            print(simvol * side)
        else:
            print(simvol + " " * (side-2)+simvol)
square(4, "*", True)
print()
square(4, "&", False)
