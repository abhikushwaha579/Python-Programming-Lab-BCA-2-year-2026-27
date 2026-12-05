def average_marks(StudentMarks):
        sum = 0
        count = 0
        for marks in StudentMarks :
             if marks >= 40 :
                    sum += marks
                    count +=1
        avg_marks = sum / count
        return avg_marks            
            




Stu_Marks = [30,37,38,39,67,89]
avg_marks=average_marks(Stu_Marks)
print(avg_marks)