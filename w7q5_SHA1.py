import hashlib

message = "hello"
sha1 = hashlib.sha1(message.encode())
digest = sha1.hexdigest()

print("Message:", message)
print("SHA-1 Digest:", digest)