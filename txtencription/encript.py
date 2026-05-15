from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
import os

# GENERATE SECRET KEY
key = ChaCha20Poly1305.generate_key()

# Create cipher object
cipher = ChaCha20Poly1305(key)

# USER INPUT
message = input("Enter your message: ")

# Convert message to bytes
data = message.encode()

# GENERATE NONCE
nonce = os.urandom(12)

# ENCRYPT DATA
ciphertext = cipher.encrypt(nonce, data, None)

print("\nEncrypted Data:")
print(ciphertext)

# DECRYPT DATA
plaintext = cipher.decrypt(nonce, ciphertext, None)

print("\nDecrypted Message:")
print(plaintext.decode())