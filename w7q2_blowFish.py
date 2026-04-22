from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad, unpad

key = b'secretkey'

data = b'Hello World'

cipher = Blowfish.new(key, Blowfish.MODE_CBC)

ciphertext = cipher.encrypt(pad(data, Blowfish.block_size))
print("Encrypted:", ciphertext)

decipher = Blowfish.new(key, Blowfish.MODE_CBC, cipher.iv)
plaintext = unpad(decipher.decrypt(ciphertext), Blowfish.block_size)
print("Decrypted:", plaintext)