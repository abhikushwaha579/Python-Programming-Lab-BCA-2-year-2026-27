marks = [66,78,90]
marks2 = [79,77]

# m-1
combined_marks = marks + marks2
print(combined_marks)

#m-2
# marks.extend(marks2)
# print(marks)

#m-3 
combined_marks2 = [*marks ,23,45, *marks2]
print(combined_marks2)