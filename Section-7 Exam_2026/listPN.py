def count_pos_neg(L):
    pos=0
    neg=0
    for x in L :
        if x>0:
            pos +=1
        elif x<0:
            neg +=1
    return{"Neg : " , neg , "Pos : ", pos}                   


L=[1,-2,-3,4]
result=count_pos_neg(L)
print(result)