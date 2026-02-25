def caesar_cipher(text, shift, encrypt=True):
    
    shift = shift % 26   # Normalize shift value
    
    if not encrypt:
        shift = -shift   # Reverse shift for decryption
    
    result = ""
    
    for char in text:
        
        if char.isalpha():
            
            # Decide base ASCII (A or a)
            if char.isupper():
                base = ord('A')
            else:
                base = ord('a')
            
            # Apply shifting formula
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result += new_char
        
        else:
            # Keep spaces and symbols unchanged
            result += char
    
    return result


# ===== MAIN PROGRAM =====

print("===== CAESAR CIPHER =====")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter your choice (1 or 2): ")
message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

if choice == "1":
    output = caesar_cipher(message, shift, encrypt=True)
    print("Encrypted Text:", output)

elif choice == "2":
    output = caesar_cipher(message, shift, encrypt=False)
    print("Decrypted Text:", output)

else:
    print("Invalid choice! Please select 1 or 2.")