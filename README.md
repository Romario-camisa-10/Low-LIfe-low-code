# Low-LIfe-low-code

Um aplicativo simples com interface gráfica para organizar arquivos em pastas por categoria e excluir pastas vazias.

## Funcionalidades

- Organiza automaticamente arquivos em pastas por categoria (Imagens, Documentos, Vídeos, etc.)
- Exclui pastas vazias após a organização
- Interface gráfica amigável feita com Tkinter
- Execução em thread separada para não travar a interface durante o processo

## Categorias de Arquivos

O aplicativo organiza os arquivos nas seguintes categorias:

- **Imagens**: .jpg, .jpeg, .png, .gif, .bmp, .tiff, .svg
- **Documentos**: .pdf, .doc, .docx, .txt, .rtf, .odt, .xls, .xlsx, .ppt, .pptx
- **Vídeos**: .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm
- **Áudios**: .mp3, .wav, .ogg, .flac, .aac, .wma
- **Compactados**: .zip, .rar, .7z, .tar, .gz
- **Programação**: .py, .java, .js, .html, .css, .php, .c, .cpp, .h, .cs, .rb
- **Executáveis**: .exe, .msi, .bat, .sh
- **Outros**: Qualquer arquivo que não se encaixe nas categorias acima

## Como usar

1. Execute o arquivo `organizador_arquivos.py`
2. Clique no botão "Selecionar" para escolher o diretório que deseja organizar
3. Clique no botão "Organizar Arquivos" para iniciar o processo
4. Aguarde a mensagem de conclusão

## Requisitos

- Python 3.x
- Tkinter (geralmente já vem instalado com o Python)

## Instalação

1. Clone este repositório:
```
git clone https://github.com/seu-usuario/organizador-arquivos.git
```

2. Navegue até o diretório do projeto:
```
cd organizador-arquivos
```

3. Execute o aplicativo:
```
python organizador_arquivos.py
```

## Licença

Este projeto está licenciado sob a licença MIT - veja o arquivo LICENSE para mais detalhes.