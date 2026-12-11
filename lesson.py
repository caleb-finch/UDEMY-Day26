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

names = ["Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]

short_names = [name for name in names if len(name) < 5]
print(short_names)