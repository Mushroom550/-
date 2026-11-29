def col_chis(num):
    if num==0:
        return 1
    num=abs(num)
    col=0
    while num>0:
        num//=10
        col+=1
    return col
print(col_chis(3456))
