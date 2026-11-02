student_scores = {'Abhi': 97, 'Aman': 92, 'Arpit': 78}


sorted_scores = dict(sorted(student_scores.items(), key=lambda item: item[1]))

print(sorted_scores)  

