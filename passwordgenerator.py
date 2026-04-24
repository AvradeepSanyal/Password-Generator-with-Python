#imports
import random
import string

#function definition
def generate_password(min_length, numbers = True, spec_char = True):
    #character sets
    letters = string.ascii_letters
    digits = string.digits
    special_chars = string.punctuation
    print(letters, digits, special_chars) #initializing all diff values in diff variables (letters, digits, special_chars)

    #building character pool and logic
    characters = letters
    if numbers:
        characters += digits
    if spec_char:
        characters += special_chars # first we are collecting and combining all the variables value in 1 variable (characters)

    #initialize variable
    pwd = ""
    meets_criteria = False
    has_number = False
    has_special = False # as pwd now a empty string its value will be false, so thats why till then meets_criteria, has_number, has_special are all false
    
    #password generation loop
    while not meets_criteria or len(pwd) < min_length: #The loop will keep going as long as either one of these is true.
        new_char = random.choice(characters)
        pwd += new_char
        
        #check character type
        if new_char in digits:
            has_number = True
        elif new_char in special_chars:
            has_special = True # for checking if new_char or pwd u can say, have numbers or characters, so that we can make has_number and special true (as now pwd is not empty) after line 18
        
        #update criteria
        meets_criteria = True
        if numbers:
            meets_criteria = has_number
        if spec_char:
            meets_criteria = meets_criteria and has_special #this block doesn’t just check the last character, it pulls together the user’s chosen rules (numbers, specials) and the flags (has_number, has_special) into one final truth value (meets_criteria) so the loop knows whether to stop or keep going and make it true or false so that the loop can finaly

    return pwd

#user input
min_length = int(input("Enter the minimum length: "))
has_number = input("Do you want to have numbers (y/n)? ").lower() == 'y'
has_special = input("Do you want to have special characters (y/n)? ").lower() == 'y'

#generate and print password
pwd = generate_password(min_length, has_number, has_special)
print("The generated password is:", pwd)