StudentDetails1 = {
    "Name" :"Abhishek",
    "Class" : "BCA",
    "Subject" :"Python"
}

StudentDetails2 ={
    "Rollno." :5,
    "College" :"CCM"
}

# #m-1
# merge_studentDetails = StudentDetails1 | StudentDetails2
# print(merge_studentDetails)

# #m-2
# merge_studentDetails1 = {**StudentDetails1 ,**StudentDetails2}
# print(merge_studentDetails1)

#m-3
StudentDetails1.update(StudentDetails2)
print(StudentDetails1)