from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad


def des_encrypt_ecb(plaintext: bytes, key: bytes) -> bytes:
    if len(key) != 8:
        raise ValueError("Ключ DES повинен бути довжиною 8 байт")

    cipher = DES.new(key, DES.MODE_ECB)
    padded_text = pad(plaintext, DES.block_size)
    return cipher.encrypt(padded_text)


def des_decrypt_ecb(ciphertext: bytes, key: bytes) -> bytes:
    if len(key) != 8:
        raise ValueError("Ключ DES повинен бути довжиною 8 байт")

    cipher = DES.new(key, DES.MODE_ECB)
    decrypted_padded = cipher.decrypt(ciphertext)
    return unpad(decrypted_padded, DES.block_size)


if __name__ == "__main__":
    key = b"DESkey12"
    text = "Тестовий текст".encode("utf-8")

    print("Відкритий текст:", text.decode("utf-8"))

    encrypted = des_encrypt_ecb(text, key)
    print("Шифртекст (hex):", encrypted.hex())

    decrypted = des_decrypt_ecb(encrypted, key)
    print("Розшифрований текст:", decrypted.decode("utf-8"))
