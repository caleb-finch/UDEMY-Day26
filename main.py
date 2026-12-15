# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
#{"A": "Alfa", "B": "Bravo"}

import pandas

alphabet_df = pandas.read_csv("nato_phonetic_alphabet.csv")
alphabet_dict = {row.letter: row.code for (index,row) in alphabet_df.iterrows()}

#print(alphabet_dict)


#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

user_input = input("Enter a word: ").upper()
#user_input = "hello".upper()

user_code = [alphabet_dict[user_letter] for user_letter in user_input]

print(user_code)
# user_letters = [letter for letter in user_input]
# print(user_letters)
# user_code = []
# for letter,code in alphabet_dict.items():
#     # print(letter)
#     # print(code)
#     for user_letter in user_letters:
#         if letter == user_letter:
#             print(letter)
#             user_code.append(code)


# print(user_code)
            