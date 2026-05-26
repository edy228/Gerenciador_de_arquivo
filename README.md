# Gerenciador_de_arquivo

# 📁 File Organizer Script (Python)

Este script organiza automaticamente arquivos dentro de um diretório, movendo-os para pastas separadas com base no tipo de arquivo.

---

# 🚀 Como funciona

O programa:

1. Pede ao usuário um diretório
2. Lê todos os arquivos dessa pasta
3. Cria pastas automaticamente conforme o tipo de arquivo
4. Move os arquivos para as pastas corretas
5. Se o tipo não for reconhecido → envia para "Other Files"
6. Mostra um resumo final das movimentações

---

# 📂 Categorias de arquivos

O script separa arquivos em:

- 🖼️ Image Files → `.png`, `.jpg`, `.jpeg`, `.avif`
- 🌐 Web → `.html`
- 💻 Programming Files → `.c`, `.py`
- 📄 Text Files → `.txt`, `.pdf`
- 🎵 Music Files → `.mp3`, `.wav`
- 🎬 Video Files → `.mp4`, `.avi`, `.mkv`
- 📦 Other Files → qualquer outro tipo

---

# ⚙️ Como usar

### 1. Executar o script
python Gerenciador_de_arquivo.py

📌 Exemplo de resultado

Se houver 10 imagens e 5 vídeos:

The .jpg was moved 4 times
The .png was moved 6 times
The Video Files was moved 5 times