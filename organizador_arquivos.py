import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
import threading

class OrganizadorArquivos:
    """Classe para organizar arquivos em pastas por categoria e excluir pastas vazias."""
    
    def __init__(self):
        """Inicializa o organizador com as categorias de arquivos."""
        # Dicionário de categorias e suas extensões
        self.categorias = {
            'Imagens': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.svg'],
            'Documentos': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx'],
            'Vídeos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'],
            'Áudios': ['.mp3', '.wav', '.ogg', '.flac', '.aac', '.wma'],
            'Compactados': ['.zip', '.rar', '.7z', '.tar', '.gz'],
            'Programação': ['.py', '.java', '.js', '.html', '.css', '.php', '.c', '.cpp', '.h', '.cs', '.rb'],
            'Executáveis': ['.exe', '.msi', '.bat', '.sh']
        }
    
    def organizar_arquivos(self, diretorio_origem):
        """Organiza os arquivos do diretório em pastas por categoria."""
        try:
            # Verifica se o diretório existe
            if not os.path.exists(diretorio_origem):
                return False, "O diretório não existe."
            
            # Contadores para estatísticas
            arquivos_movidos = 0
            arquivos_ignorados = 0
            
            # Percorre todos os arquivos no diretório
            for arquivo in os.listdir(diretorio_origem):
                caminho_arquivo = os.path.join(diretorio_origem, arquivo)
                
                # Ignora diretórios e o próprio script
                if os.path.isdir(caminho_arquivo) or arquivo == os.path.basename(__file__):
                    arquivos_ignorados += 1
                    continue
                
                # Obtém a extensão do arquivo
                _, extensao = os.path.splitext(arquivo)
                extensao = extensao.lower()
                
                # Determina a categoria do arquivo
                categoria = 'Outros'  # Categoria padrão
                for cat, exts in self.categorias.items():
                    if extensao in exts:
                        categoria = cat
                        break
                
                # Cria a pasta da categoria se não existir
                pasta_destino = os.path.join(diretorio_origem, categoria)
                if not os.path.exists(pasta_destino):
                    os.makedirs(pasta_destino)
                
                # Define o caminho de destino
                destino = os.path.join(pasta_destino, arquivo)
                
                # Verifica se já existe um arquivo com o mesmo nome no destino
                if os.path.exists(destino):
                    nome_base, ext = os.path.splitext(arquivo)
                    contador = 1
                    while os.path.exists(os.path.join(pasta_destino, f"{nome_base}_{contador}{ext}")):
                        contador += 1
                    destino = os.path.join(pasta_destino, f"{nome_base}_{contador}{ext}")
                
                # Move o arquivo para a pasta da categoria
                shutil.move(caminho_arquivo, destino)
                arquivos_movidos += 1
            
            # Exclui pastas vazias
            pastas_excluidas = self.excluir_pastas_vazias(diretorio_origem)
            
            return True, f"Organização concluída! {arquivos_movidos} arquivos organizados, {arquivos_ignorados} itens ignorados, {pastas_excluidas} pastas vazias excluídas."
        
        except Exception as e:
            return False, f"Erro ao organizar arquivos: {str(e)}"
    
    def excluir_pastas_vazias(self, diretorio):
        """Exclui pastas vazias no diretório especificado."""
        pastas_excluidas = 0
        
        try:
            # Percorre todas as pastas no diretório
            for pasta in os.listdir(diretorio):
                caminho_pasta = os.path.join(diretorio, pasta)
                
                # Verifica se é um diretório e não é uma das categorias principais
                if os.path.isdir(caminho_pasta):
                    # Verifica se a pasta está vazia
                    if not os.listdir(caminho_pasta):
                        # Exclui a pasta vazia
                        os.rmdir(caminho_pasta)
                        pastas_excluidas += 1
            
            return pastas_excluidas
        
        except Exception as e:
            print(f"Erro ao excluir pastas vazias: {str(e)}")
            return pastas_excluidas


class InterfaceGrafica:
    """Interface gráfica para o organizador de arquivos."""
    
    def __init__(self, root):
        """Inicializa a interface gráfica."""
        self.root = root
        self.organizador = OrganizadorArquivos()
        
        # Configurações da janela principal
        self.root.title("Organizador de Arquivos")
        self.root.geometry("500x300")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        # Frame principal
        self.frame_principal = tk.Frame(self.root, bg="#f0f0f0")
        self.frame_principal.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título
        tk.Label(
            self.frame_principal, 
            text="Organizador de Arquivos", 
            font=("Arial", 16, "bold"),
            bg="#f0f0f0"
        ).pack(pady=10)
        
        # Descrição
        tk.Label(
            self.frame_principal, 
            text="Selecione o diretório para organizar os arquivos por categoria e excluir pastas vazias.",
            font=("Arial", 10),
            bg="#f0f0f0",
            wraplength=450
        ).pack(pady=10)
        
        # Frame para seleção de diretório
        self.frame_diretorio = tk.Frame(self.frame_principal, bg="#f0f0f0")
        self.frame_diretorio.pack(fill=tk.X, pady=10)
        
        # Campo de entrada para o diretório
        self.entrada_diretorio = tk.Entry(self.frame_diretorio, width=50)
        self.entrada_diretorio.pack(side=tk.LEFT, padx=(0, 10))
        
        # Botão para selecionar diretório
        tk.Button(
            self.frame_diretorio, 
            text="Selecionar", 
            command=self.selecionar_diretorio,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold")
        ).pack(side=tk.RIGHT)
        
        # Botão para organizar arquivos
        self.btn_organizar = tk.Button(
            self.frame_principal, 
            text="Organizar Arquivos", 
            command=self.iniciar_organizacao,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12, "bold"),
            width=20,
            height=2
        )
        self.btn_organizar.pack(pady=20)
        
        # Status
        self.label_status = tk.Label(
            self.frame_principal, 
            text="Pronto para organizar.",
            font=("Arial", 10),
            bg="#f0f0f0"
        )
        self.label_status.pack(pady=10)
    
    def selecionar_diretorio(self):
        """Abre um diálogo para selecionar o diretório."""
        diretorio = filedialog.askdirectory()
        if diretorio:
            self.entrada_diretorio.delete(0, tk.END)
            self.entrada_diretorio.insert(0, diretorio)
    
    def iniciar_organizacao(self):
        """Inicia o processo de organização em uma thread separada."""
        diretorio = self.entrada_diretorio.get()
        if not diretorio:
            messagebox.showwarning("Aviso", "Por favor, selecione um diretório.")
            return
        
        # Desabilita o botão durante a organização
        self.btn_organizar.config(state=tk.DISABLED)
        self.label_status.config(text="Organizando arquivos...")
        
        # Inicia a organização em uma thread separada
        threading.Thread(target=self.executar_organizacao, args=(diretorio,)).start()
    
    def executar_organizacao(self, diretorio):
        """Executa a organização de arquivos e atualiza a interface."""
        sucesso, mensagem = self.organizador.organizar_arquivos(diretorio)
        
        # Atualiza a interface na thread principal
        self.root.after(0, lambda: self.atualizar_interface(sucesso, mensagem))
    
    def atualizar_interface(self, sucesso, mensagem):
        """Atualiza a interface após a organização."""
        # Reabilita o botão
        self.btn_organizar.config(state=tk.NORMAL)
        
        # Atualiza o status
        self.label_status.config(text=mensagem)
        
        # Mostra mensagem de conclusão
        if sucesso:
            messagebox.showinfo("Sucesso", mensagem)
        else:
            messagebox.showerror("Erro", mensagem)


if __name__ == "__main__":
    # Cria a janela principal
    root = tk.Tk()
    
    # Inicializa a interface
    app = InterfaceGrafica(root)
    
    # Inicia o loop principal
    root.mainloop()
    