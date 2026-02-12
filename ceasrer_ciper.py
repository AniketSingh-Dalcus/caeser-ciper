def encrypt(message,key):
    result=""
    for char in message:
        if char.isalpha():
            base=ord("A")if char.isupper() else ord("a")
            shifted1=(ord(char)-base+key)%26+base
            result+=chr(shifted1)
        else:
            result+=char
    return result
    
def decrypt(message,key):
    return encrypt(message,-key)

input1=input("Choose E for encrypt and D for decrypt ").strip().lower()
if input1=="e":
    text=input("Enter the word you want to encrypt")
    try:
        key=int(input("Choose the number between 1 to 26"))
        print("Encryption started")
        encryption=encrypt(text,key)
        print(encryption)
    except ValueError:
        print("Give the right value")
        
elif input1=="d":
    text=input("Enter the word you want to decrypt")
    try:
        key=int(input("choose the number between 1 to 26"))
        print("Decryption started ")
        decryption=decrypt(text,key)
        print(decryption)
    except ValueError:
        print("Give the right value")
else:
    print("Invalid choice")
        
        
    