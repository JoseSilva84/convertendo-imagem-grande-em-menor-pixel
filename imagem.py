from PIL import Image
import glob


# Lista todos os arquivos jpg na pasta atual
arquivos = glob.glob("*.jpg")

# Caminho da imagem original
imagem_original = "imagem.jpg"

for i, arquivo in enumerate(arquivos, start=1):

    # Abrir a imagem
    img = Image.open(imagem_original)

    # Definir nova resolução (por exemplo, metade do tamanho original)
    nova_largura = img.width // 2
    nova_altura = img.height // 2

    # Redimensionar usando o novo atributo
    img_reduzida = img.resize((nova_largura, nova_altura), Image.Resampling.LANCZOS)

    # Salvar nova imagem com qualidade reduzida (opcional: quality de 1 a 95)
    img_reduzida.save(f"imagem_reduzida_{i}.jpg", "JPEG", quality=20)

# Quero ler a quantidade de 'imagem_original' a fim de colocar tal quantidade nos subsequentes nomes da 'imagem_reduzida'
