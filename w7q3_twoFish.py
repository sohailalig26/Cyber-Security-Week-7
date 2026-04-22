from twofish import Twofish

key = b'secretkey123456'   # 16 bytes

data = b'HelloWorld123456'  # 16 bytes

# Create Twofish object
cipher = Twofish(key)

ciphertext = cipher.encrypt(data)
print("Encrypted:", ciphertext)

plaintext = cipher.decrypt(ciphertext)
print("Decrypted:", plaintext)