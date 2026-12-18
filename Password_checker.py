import string

special_list = list(string.punctuation)

print("Create a password which has—")
print("At least 8 characters.")
print("No repitions.")
print("At least 1 uppercase and lowercase character.")
print("At least 4 unique special characters.")
print("At least 1 digit.")
not_done = True 
while not_done:
    problems = []
    special_char_len =0
    unique_specials = set()
    no_lower = True
    no_upper = True
    no_digits = True
    repeated = []
    seen = set()
    
    password = input("\nEnter password_").strip()
    for char in password:
        if char.islower():
            no_lower = False
        if char.isupper():
            no_upper = False
        if char in special_list:
            special_char_len+=1    
            unique_specials.add(char)
        if char.isdigit():
            no_digits = False
        if char not in seen:
            seen.add(char)
        else:#if the char is in seen
            if char != " " and char not in repeated:
                 repeated.append(char)   
                                              
    if len(password) < 8:
       problems.append('Your password length is less than 8.')   
    if no_lower:
       problems.append('No lowercase character is in your password.')    
    if no_upper:
       problems.append('No uppercase character is in your password.')    
    if " " in password:
       problems.append('Your password has white spaces.')
    if no_digits:
        problems.append('Your password has no digits.')
    if repeated:
       repeated = ",".join(repeated)
       problems.append(f'Repeated characters: {repeated}')
    if len(unique_specials)< 4:
       problems.append("Not enough special characters.")
       repeated_spec = special_char_len-len(unique_specials)
       if repeated_spec:
           problems.append(f"You have repeated {repeated_spec} special characters.")
    if problems:
       print("\n")
       for problem in problems:
           print(problem)   
    else:
       print("Well done.")
       not_done =False
