MOD_ADD = 65536        # 2^16
MOD_MUL = 65537        # 2^16 + 1


#Допоміжні операції

def add_mod(a, b):
    return (a + b) % MOD_ADD


def mul_mod(a, b):
    if a == 0:
        a = MOD_ADD
    if b == 0:
        b = MOD_ADD
    r = (a * b) % MOD_MUL
    if r == MOD_ADD:
        return 0
    return r


#Операції одного циклу

def round_idea(X1, X2, X3, X4, Z):
    # 1–4
    Y1 = mul_mod(X1, Z[0])
    Y2 = add_mod(X2, Z[1])
    Y3 = add_mod(X3, Z[2])
    Y4 = mul_mod(X4, Z[3])

    # 5–6
    T1 = Y1 ^ Y3
    T2 = Y2 ^ Y4

    # 7–9
    T3 = mul_mod(T1, Z[4])
    T4 = add_mod(T2, T3)
    T5 = mul_mod(T4, Z[5])

    # 10–14
    X1n = Y1 ^ T5
    X2n = Y2 ^ add_mod(T3, T5)
    X3n = Y3 ^ T5
    X4n = Y4 ^ add_mod(T3, T5)

    return X1n, X2n, X3n, X4n


#Заключне перетворення

def output_transform(X1, X2, X3, X4, Z):
    Y1 = mul_mod(X1, Z[0])
    Y2 = add_mod(X2, Z[1])
    Y3 = add_mod(X3, Z[2])
    Y4 = mul_mod(X4, Z[3])
    return Y1, Y2, Y3, Y4


#Генерація підключів

def generate_keys(key):
    Z = []
    for i in range(52):
        Z.append((key >> 112) & 0xFFFF)
        key = ((key << 16) | (key >> 112)) & ((1 << 128) - 1)
        if (i + 1) % 8 == 0:
            key = ((key << 25) | (key >> 103)) & ((1 << 128) - 1)
    return Z


#Шифрування IDEA

def idea_encrypt(block, key):
    Z = generate_keys(key)

    X1, X2, X3, X4 = block
    k = 0

    for i in range(8):
        X1, X2, X3, X4 = round_idea(
            X1, X2, X3, X4,
            Z[k:k+6]
        )
        k += 6

        if i != 7:
            X2, X3 = X3, X2   # перестановка

    X1, X2, X3, X4 = output_transform(
        X1, X2, X3, X4,
        Z[48:52]
    )

    return X1, X2, X3, X4


#Перевірка роботи

if __name__ == "__main__":
    plaintext = (0x1234, 0x5678, 0x9ABC, 0xDEF0)
    key = 0x2BD6459F82C5B300952C49104881FF48

    ciphertext = idea_encrypt(plaintext, key)

    print("Вхідний блок   :", plaintext)
    print("Шифрований блок:", ciphertext)
