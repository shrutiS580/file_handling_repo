# student performance analysis
import numpy as np
student=np.array(["sneha","minakshu","darshana","dev","harshit"])
print(student)
marks = np.array([
    [15,43,44,75,72],
    [45,66,78,90,34],
    [23,45,67,89,23],
    [23,67,45,44,56],
    [45,78,90,22,33]
])
# student wise avrage 
stud_avg=marks.mean(axis=1)
print(stud_avg)
# student wise avrage
sub_avg=marks.mean(axis=0)
print(sub_avg)
# num of fail student
failed=(marks<40).sum(axis=1)
print(failed)
# student need support
sup=student[stud_avg<50]
print(sup)
# highest marks in each subject
high_marks=marks.max(axis=0)
print(high_marks)
# lowest marks in each sub
lowest=marks.min(axis=0)
print(lowest)
# find the total marks obtained by each student
total=marks.sum(axis=1)
print(total)
# total marks with student marks 
for i in range(len(student)):
    print(student[i],total[i])
# identify student scoring above 75% avrage 
student_avg=marks.mean(axis=1)
print(student_avg)
top_student=student[student_avg>75]
print(top_student)
# add grace marks without allowing any marks to exceed 100
# grace_marks=marks.