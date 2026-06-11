from cryptography.fernet import Fernet

# Load key
with open("secret.key", "rb") as key_file:
    key = key_file.read()

fernet = Fernet(key)

print("1. Encrypt File")
print("2. Decrypt File")

choice = input("Enter your choice: ")

if choice == "1":

    with open("sample.txt", "rb") as file:
        original = file.read()

    encrypted = fernet.encrypt(original)

    with open("sample.txt", "wb") as encrypted_file:
        encrypted_file.write(encrypted)

    print("File encrypted successfully!")

elif choice == "2":

    with open("sample.txt", "rb") as encrypted_file:
        encrypted = encrypted_file.read()

    decrypted = fernet.decrypt(encrypted)

    with open("sample.txt", "wb") as decrypted_file:
        decrypted_file.write(decrypted)

    print("File decrypted successfully!")

else:
    print("Invalid Choice")