import ast
from typing import List, Any


# Approach

# Loop through the characters of the sentence.

# Keep building a word until we hit a space (' ').

# Once we hit a space, push the word into a list and reset.

# At the end, don’t forget to push the last word.

# Reverse the list of words ([::-1]).

# Join them back into a sentence (we’ll also avoid using join() if you want).

def string_reverse(input_string: str):

    input_string = input_string

    string_list = []

    word = ""

    for char in input_string:
        if char!=" ":
            word += char
        else:
            if word:
            # string_list = ''.join(word)
                string_list.append(word)
                word = " "

    if word:
        string_list.append(word)
  

    string_list_reverse = string_list[::-1]

    reversed_string = ""

    for i in string_list_reverse:

        reversed_string += i + " "

    return reversed_string

def main():

    user_input = input(" Enter the string sentence :")

    final_string = string_reverse(user_input)

    # remove the trailing space at the end
    reversed_string = final_string.strip()


    print(f'The reversed string of """{user_input}""" is:::\n{reversed_string}')


if __name__ == '__main__':
    main()  