# Documentação do arquivo `imagem.py`

## Descrição

Este script automatiza o processo de redimensionamento de imagens JPEG na pasta atual. Ele busca todos os arquivos `.jpg`, abre cada imagem original, reduz sua resolução pela metade e salva uma nova versão com qualidade reduzida e nome sequencial.

## Funcionalidades

- Lista todos os arquivos `.jpg` na pasta do projeto.
- Redimensiona cada imagem para metade da largura e altura originais.
- Salva as imagens redimensionadas com nomes no formato `imagem_reduzida_{i}.jpg`.
- Define a qualidade da imagem reduzida para 20 (pode ser ajustado conforme necessário).

## Como funciona

1. **Importação de módulos**  
   Utiliza `PIL` para manipulação de imagens e `glob` para busca de arquivos.

2. **Busca de arquivos**  
   ```python
   arquivos = glob.glob("*.jpg")
