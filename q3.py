# /*****************************************************/
# /* CS03A - Summer 2026
# /* Assignment 1 - Question 3
# /* Student Name: Angeline Victoriano
# /* SID: 20528831
## /***************************************************/
def run():
    def sentence_capitalizer(paragraph):
        str_list = [] #converts input into a list of strings
        capitalize = True
        for letter in paragraph:
            if capitalize and letter.isalpha(): # if not a punctuation mark, and need to capitalize alphabetic char
                str_list.append(letter.upper())
                capitalize = False #next alphabetic character should not be capitalized
            else: # otherwise, just add it to the list
                str_list.append(letter)
            if letter in ".!?": #capitalize next alphabetic character after a punctuation mark
                capitalize = True
        print(str_list)
        return "".join(str_list)

    input_paragraph = input("Enter sentence/s: ")
    print(sentence_capitalizer(input_paragraph))
if __name__ == "__main__":
    # This allows students to run this specific file
    # individually for testing (e.g., `python q1.py`)
    run()