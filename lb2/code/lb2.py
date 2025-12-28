import math

ALPHABET = "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ_"


def build_trisemus_table(key):
    key = key.upper().replace(" ", "_")

    used = set()
    symbols = []

    for ch in key + ALPHABET:
        if ch in ALPHABET and ch not in used:
            used.add(ch)
            symbols.append(ch)

    size = math.ceil(math.sqrt(len(symbols)))  # 6×6

    table = []
    index = 0
    for _ in range(size):
        row = []
        for _ in range(size):
            if index < len(symbols):
                row.append(symbols[index])
                index += 1
            else:
                row.append("")  # порожні клітинки
        table.append(row)

    return table, size


def print_table(table):
    print("\nТаблиця Трисемуса:")
    for row in table:
        print(" ".join(ch if ch else "·" for ch in row))


def find_position(table, symbol, size):
    for i in range(size):
        for j in range(size):
            if table[i][j] == symbol:
                return i, j
    return None


def decrypt_trisemus(text, table, size):
    result = ""

    for ch in text.upper().replace(" ", "_"):
        if ch not in ALPHABET:
            result += ch
            continue

        i, j = find_position(table, ch, size)

        new_i = (i - 1) % size
        while table[new_i][j] == "":
            new_i = (new_i - 1) % size

        result += table[new_i][j]

    return result.replace("_", " ")



key_word = input("Введіть ключове слово: ")
table, size = build_trisemus_table(key_word)
print_table(table)

encrypted_text = input("\nВведіть зашифрований текст: ")
decrypted_text = decrypt_trisemus(encrypted_text, table, size)

print("\nРезультат дешифрування:")
print(decrypted_text)
