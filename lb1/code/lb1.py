def decrypt_table(ciphertext, rows, cols):
    if rows * cols != len(ciphertext):
        raise ValueError("Розмір таблиці не відповідає довжині тексту")

    table = [['' for _ in range(cols)] for _ in range(rows)]

    index = 0
    #Заповнюємо по стовпцях
    for c in range(cols):
        for r in range(rows):
            table[r][c] = ciphertext[index]
            index += 1

    #Зчитуємо по рядках
    plaintext = ''
    for r in range(rows):
        for c in range(cols):
            plaintext += table[r][c]

    return plaintext


#Приклад використання
cipher = input("Введіть шифротекст: ")
rows = int(input("Введіть кількість рядків: "))
cols = int(input("Введіть кількість стовпців: "))

result = decrypt_table(cipher, rows, cols)
print("Розшифрований текст:", result)
