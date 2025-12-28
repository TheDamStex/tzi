import os

m = 4096
a = 5
b = 1
seed = 4003


def lcg_generator(y):
    return (a * y + b) % m


def process_file(input_file, output_file, seed):
    with open(input_file, 'rb') as f:
        data = f.read()

    result = bytearray()
    y = seed

    for byte in data:
        y = lcg_generator(y)
        gamma = y & 0xFF
        result.append(byte ^ gamma)

    with open(output_file, 'wb') as f:
        f.write(result)


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    source = os.path.join(base_dir, "Source.txt")
    coded = os.path.join(base_dir, "Coded.txt")
    decoded = os.path.join(base_dir, "DeCoded.txt")

    process_file(source, coded, seed)
    process_file(coded, decoded, seed)

    print("Шифрування та дешифрування виконано успішно.")


if __name__ == "__main__":
    main()
