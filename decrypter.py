import os
import sys
import pyaes

# --- AVISO DE SEGURANÇA ---
# Esta chave de descriptografia está fixa (hardcoded) no código APENAS PARA FINS
# DE APRENDIZADO E DEMONSTRAÇÃO. Em uma aplicação real, uma chave gerada dinamicamente
# deveria ser recuperada de forma segura, não fixa no código.
# ---
DECRYPTION_KEY = b"testeransomwares"

if len(sys.argv) < 2:
    print("Modo de uso: python simple_decrypter.py <nome_do_arquivo_criptografado>")
    sys.exit(1)

file_name = sys.argv[1]

if not file_name.endswith(".ransomwaretroll"):
    print(f"Erro: O arquivo '{file_name}' não tem a extensão '.ransomwaretroll'.")
    sys.exit(1)

original_file_name = file_name.replace(".ransomwaretroll", "")

print(f"Descriptografando '{file_name}'...")

try:
    file = open(file_name, "rb")
    file_data = file.read()
    file.close()

    aes = pyaes.AESModeOfOperationCTR(DECRYPTION_KEY)
    decrypt_data = aes.decrypt(file_data)

    os.remove(file_name)

    new_file = open(original_file_name, "wb")
    new_file.write(decrypt_data)
    new_file.close()
    
    print(f"Sucesso: Arquivo '{file_name}' descriptografado para '{original_file_name}'.")

except FileNotFoundError:
    print(f"Erro: O arquivo '{file_name}' não foi encontrado.")
except Exception as e:
    print(f"Ocorreu um erro durante a descriptografia: {e}")

