import random
import string

chars = " " + string.punctuation + string.digits + string.ascii_letters 

chars = list(chars)
key = chars.copy()
random.shuffle(key)
cr = True
print("******************************************")
print("Welcome to Encryption and Decryption tool ")
print("******************************************")

while cr :
    print("If you wanna Encrypt your message press E ")
    print("Ief you wanna Decrypt your message press D ")
    
    option = input("(E/D) ").upper()

    #Encrypt
    if option == "E":

        plain_text = input("Enter a message to encrypt: ")
        cipher_text = ""

        for letter in plain_text:
            index = key.index(letter)
            cipher_text += chars[index]

        print(f"Original message : {plain_text}")
        print(f"Encrypted message : {cipher_text}")

    elif option == "D":
        
        cipher_text = input("Enter a message to decrypt: ")
        plain_text = ""

        for letter in cipher_text:
            index = chars.index(letter)
            plain_text += key[index]

        print(f"Encrypted message : {cipher_text}")
        print(f"Original message : {plain_text}")

    else:
        print("Invalid input")
        cr = False
        