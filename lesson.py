####List Comprehension

# numbers = [1,2,3]
# new_list = []
# for n in numbers:
#     add_1 = n + 1
#     new_list.append(add_1)

# print(new_list)

###OR
# numbers = [1,2,3]
# ##new_list = [new_item for item in list]
# new_list = [(n + 1) for n in numbers]

# print(new_list)

####CONDITIONAL LIST COMPREHENSION

##new_list = [new_item for item in list if test]

# names = ["Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]

# short_names = [name for name in names if len(name) < 5]
# print(short_names)

##Dictionary Comprehension

# import random
# names = ["Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]
# students_scores = {student:random.randint(1,100) for student in names}
# passed_students = {student:grade for (student,grade) in students_scores.items() if grade > 75}

# sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
# sentence_list = sentence.split()
# result = {word: len(word) for word in sentence_list}
# print(result)

# weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}

# weather_list = 0
# weather_f = {day:temp_c * 9/5 + 32 for (day,temp_c) in weather_c.items()}

# print(weather_f)

import pandas

student_dict = {
    "student": ["Angela", "James", "Lily"],
    "score": [56, 76, 98]
}

student_df = pandas.DataFrame(student_dict)

print(student_df)
#  student  score
# 0  Angela     56
# 1   James     76
# 2    Lily     98

#Loop through a data frame

# for (key, value) in student_df.items():
#     print(value)

for (index, row) in student_df.iterrows():
    print(row.score)