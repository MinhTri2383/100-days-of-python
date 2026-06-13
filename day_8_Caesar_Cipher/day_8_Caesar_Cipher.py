from day_8_Caesar_Cipher.day_8_Caesar_Cipher_library import caesar_cipher_logo
print(caesar_cipher_logo)

alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
ALPHABET = [letter.upper() for letter in alphabet]

def encrypt(original_text, shift_amount):
    encrypt_text = ""
    for letter in original_text:
        if letter in alphabet:
            for index in range(len(alphabet)):
                if letter == alphabet[index]:
                    encrypt_text += alphabet[(index + shift_amount) % 26]
        elif letter in ALPHABET:
            for index in range(len(ALPHABET)):
                if letter == ALPHABET[index]:
                    encrypt_text += ALPHABET[(index + shift_amount) % 26]
        else:
            encrypt_text += letter
    return encrypt_text

def decrypt(original_text, shift_amount):
    decrypt_text = ""
    for letter in original_text:
        if letter in alphabet:
            for index in range(len(alphabet)):
                if letter == alphabet[index]:
                    decrypt_text += alphabet[index - shift_amount]
        elif letter in ALPHABET:
            for index in range(len(ALPHABET)):
                if letter == ALPHABET[index]:
                    decrypt_text += ALPHABET[index - shift_amount]
        else:
            decrypt_text += letter       
    return decrypt_text

continue_program = True
while continue_program:
    print("======================================== CAESAR CIPHER ========================================")
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    while direction not in ("encode", "decode"):
        direction = input(f"Command ['{direction}'] is wrong. Please type again. ['encode'/'decode']\n").lower()
    text = input("Type your message:\n")
    shift = int(input("Type the shift number:\n"))

    if direction == 'encode':
        print(encrypt(original_text= text, shift_amount= shift))
    elif direction == 'decode':
        print(decrypt(original_text= text, shift_amount= shift))

    user_continue = input("Do you want to go again? Type 'NO' to end program. Press 'ENTER' to continue.\n").lower()
    if user_continue == 'no':
        continue_program = False



























