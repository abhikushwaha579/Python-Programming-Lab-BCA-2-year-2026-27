rollNum = [101,105,102,101,108,105,110]
unique_lst = []

for i in rollNum :
    if i not in unique_lst :
        unique_lst.append(i)

print(unique_lst)