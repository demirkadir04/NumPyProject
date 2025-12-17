import numpy as np

scores = np.array ([[70, 80, 90, 85],
                    [60, 75, 70, 80],
                    [90, 95, 85, 100]])


print(scores.mean(axis=1,keepdims = True))   #average score of each student, line by line
print(scores.mean(axis=0, keepdims = True))  #average of exams, column by column
student_means = scores.mean(axis=1)
print(student_means.max())  #highest student average
mat=scores.reshape(3,4)
print(mat)

