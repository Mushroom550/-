def sonum(inpstr):
    parts = inpstr.split()
    num = []
    for i in parts:
        num.append(int(i))
    num.sort()
    resstr=""
    for j in num:
        resstr = resstr + str(j) + " "
    return resstr.strip()

inpstr= '4 2 56 12 42 69'
print(sonum(inpstr))
