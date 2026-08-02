# Secret key
key = 12

# Read input file
with open("input.txt", "r") as file:
    text = file.read()

# Encrypt
encrypted_data = bytearray()

for character in text:
    encrypted_character = ord(character) ^ key
    encrypted_data.append(encrypted_character)

# Save encrypted file
with open("encrypted.bin", "wb") as file:
    file.write(encrypted_data)

# Read encrypted file
with open("encrypted.bin", "rb") as file:
    encrypted_content = file.read()

# Decrypt
decrypted_text = ""

for byte in encrypted_content:
    decrypted_character = chr(byte ^ key)
    decrypted_text += decrypted_character

# Save decrypted file
with open("decrypted.txt", "w") as file:
    file.write(decrypted_text)

print("Encryption Successful!")
print("Encrypted file saved as encrypted.bin")
print("Decryption Successful!")
print("Decrypted file saved as decrypted.txt")