import string
ALPHABET = string.ascii_uppercase
alphabet = string.ascii_lowercase

from day_8_Caesar_Cipher.day_8_Caesar_Cipher_library import caesar_cipher_logo
print(caesar_cipher_logo)

def encrypt(original_text, shift_amount):
    result = ""
    for letter in original_text:
        if letter in alphabet:
            result += alphabet[(alphabet.index(letter) + shift_amount) % 26]
        elif letter in ALPHABET:
            result += ALPHABET[(ALPHABET.index(letter) + shift_amount) % 26]
        else:
            result += letter
    return result

def decrypt(original_text, shift_amount):
    return encrypt(original_text, -shift_amount)

while True:
    print("======================================== CAESAR CIPHER ========================================")
    direction = input("Type [ENCODE] to encrypt, type [DECODE] to decrypt:\n").lower()
    while direction not in ("encode", "decode"):
        direction = input(f"Command [{direction}] is wrong. Please type again: [ENCODE]/[DECODE]\n").lower()
    text = input("Type your message:\n")
    shift = int(input("Type the shift number:\n"))

    if direction == 'encode':
        print(encrypt(original_text= text, shift_amount= shift))
    elif direction == 'decode':
        print(decrypt(original_text= text, shift_amount= shift))

    user_continue = input("Do you want to go again? Type 'NO' to end program. Type 'YES' to continue.\n").lower()
    while user_continue not in ('yes', 'no'):
        user_continue = input(f"Command [{user_continue}]is wrong. Please type again: [YES]/[NO]\n").lower()
    if user_continue == 'no':
        print("Program ends. Goodbye!")
        break
    elif user_continue == 'yes':
        continue
