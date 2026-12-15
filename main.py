# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
#{"A": "Alfa", "B": "Bravo"}
import pandas



alphabet_df = pandas.DataFrame("nato_phonetic_alphabet.csv")
alphabet_dict = {}
for (index,row) in alphabet_df.iterrows():
    alphabet_dict.append(index,row)

print(alphabet_dict)


#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

