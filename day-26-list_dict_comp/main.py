import random
import pandas
# to create a new list where each number is increased by 1
numbers = [1, 2, 3]
new_list = []
for n in numbers:
    add_1 = n + 1
    new_list.append(add_1)

# list comprehension syntax
# new_numbers = [new_item for item in list]

# conditional list comprehension
# [new_item for item in list if test]

name = "Angela"
new_list = [letter for letter in name]


test = range(1,5)
new_test = [t * 2 for t in test]


# another method
range_list = [num * 2 for num in range(1,5)]

# dictionary comprehension
# syntax {new_key:new_value for item in list}
names = ["Alex","Beth", "Caroline", "Dave", "Eleanor", "Freddie" ]
student_scores = {student:random.randint(1, 100) for student in names}

# syntax  for conditional dic comprehension {new_key:new_value for (key, value) in dict.items() if test}
passed_students = {student:scores for (student, scores) in student_scores.items() if scores >= 60}


# how to use loops with pandas DataFrame and how to iterate over a pandas data frame
student_dict = {
    "student": ["Angela", "James", "Lily"],
    "scores": [56, 76, 98]

}
# to use a for loop to loop through the dict
for (key, value) in student_dict.items():
    pass

student_data_frame = pandas.DataFrame(student_dict)
# to loop through a data frame
for (key, value) in student_data_frame.items():
    pass

# to loop through rows of a date frame
for (index,row) in student_data_frame.iterrows():
    # print(row)
    print(row.student)
    if row.student == "Angela":
        print(row.scores)
