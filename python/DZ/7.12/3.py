def line(length, napr, simvol):
    if napr == "горизонтальная":
        print(simvol * length)
    else:
        for i in range(length):
            print(simvol)

line(10, "горизонтальная", "*")
line(7, "вертикальная", "&")
