# rsa_minimal.py
# Very small RSA example for Problem 3: RSA Encrypted Messages
# (Not secure — just for the assignment demo)

def egcd(a, b):
    if b == 0: return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y

def modinv(a, m):
    g, x, _ = egcd(a, m)
    return x % m

# Small fixed "keys" (public=(n,e), private=(n,d))
p, q = 61, 53
n = p * q
phi = (p-1)*(q-1)
e = 17
d = modinv(e, phi)

public_key = (n, e)
private_key = (n, d)

def encrypt(message, pub):
    n, e = pub
    return [pow(ord(ch), e, n) for ch in message]

def decrypt(cipher, priv):
    n, d = priv
    return ''.join(chr(pow(c, d, n)) for c in cipher)

# Simulate sending a message
plaintext = "Meet at 10."
ciphertext = encrypt(plaintext, public_key)

# Add metadata to follow assignment format
message = {
    "sender": "Alice",
    "receiver": "Bob",
    "metadata": {"type": "encrypted", "scheme": "rsa"},
    "body": ciphertext
}

# Receiver decrypts
decrypted = decrypt(message["body"], private_key)

print("Metadata:", message["metadata"])
print("Ciphertext:", message["body"])
print("Decrypted:", decrypted)
