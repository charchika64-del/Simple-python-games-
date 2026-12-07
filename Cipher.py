import string

letters = list(string.ascii_uppercase)

def caesar_cipher(phrase):
    cipher = ""
    for letter in phrase:
        index = letters.index(letter)
        if index<=22:
            new_letter=letters[index+3]
        else:
            new_letter=letters[(index+3)%26]#23(X)+3%26=0(A)
        cipher=cipher+new_letter
    return  f"{phrase} encrypted in {cipher} (caesar cipher)"
     
def atbash_cipher(phrase):
    cipher = "" 
    for letter in phrase:
         letter_position = letters.index(letter)
         new_position = 25-letter_position#For C => 25-3 = 23 =X
         cipher = cipher + letters[new_position]
    return  f"{phrase} encrypted in {cipher} (atbash cipher)" 
    
def vigenere_cipher(phrase):
     cipher=""
     key_index=0
     period=["K","E","Y"]
     for letter in phrase:   
         if key_index<3:#if period letter is on index 0,1,2
             period_letter=period[key_index]
         else:#if key_index is more than 2
             key_index=0
             period_letter=period[key_index]
         new_position=(letters.index(period_letter)+letters.index(letter))%26#(H(7)+Y(24))%26=>31%26=5(E)
         new_letter=letters[new_position]
         cipher=cipher+new_letter    
         key_index+=1
     return f"{phrase} encrypted in {cipher} (vigenere cipher)"
             
print("Type 1 for caesar cipher.")   
print("Type 2 for atbash cipher.")
print("Type 3 for vigenere cipher.")   
print("Type 4 for to view past encryptions.")
print("Type 5 to exit.")

def save_to_file(data):
    with open("Cipher.txt","a") as file:
        file.write(f"{data}\n")
        
def read_file():
    with open("Cipher.txt","r") as file:
        data=file.read()
        print(data.strip())
        
operations={1:caesar_cipher, 2:atbash_cipher, 3:vigenere_cipher}
while True:
    try:
        number = int(input("Enter  number: "))
    except ValueError:
        print("Type a number.")
        continue
    if number in operations:
        text = input("Enter text: ").upper()
        encrypted_text=operations[number](text)
        save_to_file(encrypted_text)
        print(encrypted_text)
    elif number == 4:
        read_file()
    elif number == 5:
        break
    else:
        print("Type a valid number")
        
