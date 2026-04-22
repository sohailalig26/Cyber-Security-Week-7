import random
p = 23        # prime number (should be large in real use)
g = 5         # primitive root modulo p

a = random.randint(1, p-1)  # Alice's private key
b = random.randint(1, p-1)  # Bob's private key

A = pow(g, a, p)  # Alice sends this
B = pow(g, b, p)  # Bob sends this

print("Public values:")
print("p =", p, "g =", g)
print("Alice sends A =", A)
print("Bob sends B =", B)

alice_secret = pow(B, a, p)
bob_secret = pow(A, b, p)

print("\nShared secrets:")
print("Alice's secret =", alice_secret)
print("Bob's secret =", bob_secret)

if alice_secret == bob_secret:
    print("\nKey exchange successful!")
else:
    print("\nKey exchange failed!")