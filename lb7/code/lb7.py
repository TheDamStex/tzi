import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

P = 3
Q = 11
e = 7
d = 3

N = P * Q

INPUT_FILE = os.path.join(BASE_DIR, "message.txt")
ENCRYPTED_FILE = os.path.join(BASE_DIR, "encrypted.txt")
DECRYPTED_FILE = os.path.join(BASE_DIR, "decrypted.txt")


def encrypt_rsa(message, e, N):
    encrypted = []
    for ch in message:
        m = int(ch)               # символ 0–9
        c = pow(m, e, N)          # C = M^e mod N
        encrypted.append(str(c))
    return encrypted


def decrypt_rsa(encrypted, d, N):
    decrypted = []
    for c in encrypted:
        m = pow(int(c), d, N)     # M = C^d mod N
        decrypted.append(str(m))
    return decrypted


# Зчитування відкритого повідомлення
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    message = f.read().strip()

# Шифрування
encrypted_data = encrypt_rsa(message, e, N)

with open(ENCRYPTED_FILE, "w", encoding="utf-8") as f:
    f.write(" ".join(encrypted_data))

# Розшифрування 
decrypted_data = decrypt_rsa(encrypted_data, d, N)

with open(DECRYPTED_FILE, "w", encoding="utf-8") as f:
    f.write("".join(decrypted_data))

print("Вихідне повідомлення:", message)
print("Криптограма:", encrypted_data)
print("Відновлене повідомлення:", "".join(decrypted_data))
