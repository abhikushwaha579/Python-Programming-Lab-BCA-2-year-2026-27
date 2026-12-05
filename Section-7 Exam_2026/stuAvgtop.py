def top3_and_average(student):
    sorted_list = sorted(student,key=lambda x:x[1],reverse=True)
    top_names=tuple(name for name , _ in sorted_list[:3])
    total = sum(marks for _ ,marks in student)
    avg = total/len(student)
    return(top_names,avg)


student =[("Riya ",85),("Amit",90),("Abhi",97),("Kriti",99)]
result = top3_and_average(student)
print(result)