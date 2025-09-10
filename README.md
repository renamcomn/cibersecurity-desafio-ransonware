# Script de Criptografia Simples

## Descrição
O encrypter.py é um script Python projetado para criptografar arquivos em um projeto educacional de "ransomware". Ele usa o algoritmo AES para transformar o conteúdo de um arquivo em dados ilegíveis, adicionando a extensão .ransomwaretroll ao nome original.

Este script é a base da parte de "ataque" do projeto, demonstrando como a criptografia pode ser utilizada de forma maliciosa.

## 🚀 Como Utilizar
Para utilizar o script, você deve executá-lo a partir da linha de comando, passando o nome do arquivo que você deseja criptografar como um argumento.

Certifique-se de que o arquivo esteja no mesmo diretório do script.

```
python3 encrypter.py <nome_do_arquivo>
```

## Após a execução bem-sucedida, o script irá:

- Ler e criptografar o conteúdo do arquivo.
- Remover o arquivo original.
- Criar um novo arquivo com o mesmo nome, mas com a extensão .ransomwaretroll (meu_documento.txt.ransomwaretroll).

## ⚠️ **Aviso Importante sobre a Chave de Criptografia**
O script utiliza uma chave de criptografia fixa (hardcoded) chamada testeransomwares. Esta abordagem é utilizada APENAS PARA FINS DE DEMONSTRAÇÃO E APRENDIZADO.

Em um cenário real de ransomware, a chave de criptografia seria gerada de forma única para cada ataque e mantida em segredo pelo atacante. Expor a chave no código, como neste exemplo, comprometeria a segurança de todos os arquivos criptografados.

# Script de Descriptografia Simples

## Descrição
O decrypter.py é um script Python projetado para descriptografar arquivos que foram comprometidos pelo script de "ransomware" para fins educacionais.

Ele foi construído para ser a contraparte direta do script de criptografia, utilizando a mesma chave fixa para restaurar o conteúdo original do arquivo.

## 🚀 Como Utilizar
Para utilizar o script, você deve executá-lo a partir da linha de comando, passando o nome do arquivo criptografado como um argumento.

Certifique-se de que a extensão do arquivo seja .ransomwaretroll.

```
python decrypter.py <nome_do_arquivo_criptografado>
```

## Após a execução bem-sucedida, o script irá:

- Ler e descriptografar o conteúdo do arquivo.
- Remover o arquivo com a extensão .ransomwaretroll.
- Criar um novo arquivo com o nome original (documento.pdf), contendo o conteúdo restaurado.


## ✍️ Autor: Renan Henrique
## 🔒 Propósito: Educação em Cibersegurança
