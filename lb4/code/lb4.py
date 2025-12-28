import os
import random
import string

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILES_DIR = os.path.join(BASE_DIR, "files")
os.makedirs(FILES_DIR, exist_ok=True)

ALPHABET = string.ascii_uppercase.replace("J", "")
ROWS, COLS = 5, 5


def generate_key(length=7):
    letters = list(ALPHABET)
    random.shuffle(letters)
    return ''.join(letters[:length])


def build_table(key):
    table_chars = []
    used = set()

    for ch in key:
        if ch not in used:
            table_chars.append(ch)
            used.add(ch)

    for ch in ALPHABET:
        if ch not in used:
            table_chars.append(ch)

    return [table_chars[i:i + COLS] for i in range(0, 25, COLS)]


def find_pos(table, ch):
    for r in range(ROWS):
        for c in range(COLS):
            if table[r][c] == ch:
                return r, c


def encrypt(text, table):
    result = ""
    for ch in text:
        if ch in ALPHABET:
            r, c = find_pos(table, ch)
            result += table[(r + 1) % ROWS][c]
        else:
            result += ch
    return result


def decrypt(text, table):
    result = ""
    for ch in text:
        if ch in ALPHABET:
            r, c = find_pos(table, ch)
            result += table[(r - 1) % ROWS][c]
        else:
            result += ch
    return result


def write_file(name, text):
    path = os.path.join(FILES_DIR, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def print_table(table):
    print("\nТаблиця Трисемуса:")
    for row in table:
        print(" ".join(row))



message = "DO YOU STILL TRY TO CODE ME"

key = generate_key()
table = build_table(key)

encrypted = encrypt(message, table)
decrypted = decrypt(encrypted, table)

# Запис у файли
write_file("input.txt", message)
write_file("key.txt", key)
write_file("encrypted.txt", encrypted)
write_file("decrypted.txt", decrypted)

# ===== ВИВІД У КОНСОЛЬ =====

print("\nКлюч:")
print(key)

print_table(table)

print("\nВихідне повідомлення:")
print(message)

print("\nЗашифроване повідомлення:")
print(encrypted)

print("\nРозшифроване повідомлення:")
print(decrypted)

print("\nФайли збережено у папці:")
print(FILES_DIR)
