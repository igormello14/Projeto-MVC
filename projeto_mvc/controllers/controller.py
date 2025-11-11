from views.view import View
from models.model import Model
from models.automato import AutomatoRA
from tkinter import filedialog # <--- 1. RE-IMPORTAR O FILE DIALOG
import tkinter as tk 

class Controller:
    def __init__(self, root):     
        print(" 8-controller")
        self.view = View(root, self)
        self.model = Model(self)
        self.automato_ra = AutomatoRA() 

    def handle_salvar_aluno(self):
        print(" (controller) Botão 'Entrar' clicado. Coletando dados...")
        nome = self.view.caixa_nome.get()
        ra_original = self.view.caixa_ra.get() 
        
        if not nome or not ra_original:
            mensagem = "Erro: Nome e RA não podem estar vazios."
            print(f" (controller) Validação falhou: {mensagem}")
            self.view.texto_resultados.delete('1.0', tk.END) 
            self.view.texto_resultados.insert(tk.END, mensagem) 
            return

        dados_formatados = f'NOME: {nome} RA:"{ra_original}"'
        print(f" (controller) Formatado: {dados_formatados}")
        
        mensagem_retorno = self.model.salvar_aluno(dados_formatados)
        self.view.texto_resultados.delete('1.0', tk.END) 
        self.view.texto_resultados.insert(tk.END, mensagem_retorno)
        
        self.view.caixa_nome.delete(0, 'end')
        self.view.caixa_ra.delete(0, 'end')
        print("Dados enviados")


    # (Função de buscar no DB COM autômato
    def acao_botao_2(self):
        print(" (controller) Botão 'Buscar no DB' clicado.")
        self.view.texto_resultados.delete('1.0', tk.END)
        
        try:
            lista_de_alunos = self.model.buscar_todos_alunos()
            if not lista_de_alunos:
                self.view.texto_resultados.insert(tk.END, "Nenhum aluno encontrado no banco de dados.\n")
                return

            self.view.texto_resultados.insert(tk.END, f"--- Alunos VÁLIDOS no DB (Filtro Autômato) ---\n\n")
            resultados_filtrados = []
            
            for linha_original in lista_de_alunos:
                try:
                    partes = linha_original.split('RA:')
                    if len(partes) != 2:
                        print(f"  Ignorando linha mal formatada do DB: {linha_original}")
                        continue 

                    ra_com_lixo = partes[1].strip().strip('"') 
                    ra_para_validar = ra_com_lixo.replace('-', '').replace('.', '')
                    
                    valido, _ = self.automato_ra.validar(ra_para_validar)
                    
                    if valido:
                        print(f"  RA ACEITO ({ra_para_validar}): {linha_original}")
                        self.view.texto_resultados.insert(tk.END, f"{linha_original}\n") 
                        resultados_filtrados.append(linha_original)
                    else:
                        print(f"  RA REJEITADO ({ra_para_validar}): {linha_original}")
                
                except Exception as e_parse:
                    print(f"  Erro ao analisar linha do DB '{linha_original}': {e_parse}")

            if not resultados_filtrados:
                 self.view.texto_resultados.insert(tk.END, "\n--- Nenhum RA válido encontrado no DB. ---")

        except Exception as e:
            print(f"  Erro ao buscar dados: {e}")
            self.view.texto_resultados.insert(tk.END, f"Erro ao buscar dados: {e}\n")


    
    # Lógica de busca em arquivo .txt
    def acao_botao_3(self):
        print(" (controller) Botão 'Buscar Teste (.txt)' clicado.")
        
        self.view.texto_resultados.delete('1.0', tk.END)
        
        # 1. Abre o seletor de arquivos
        filepath = filedialog.askopenfilename(
            title="Selecione o arquivo de RAs (.txt)",
            filetypes=[("Arquivos de Texto", "*.txt"), ("Todos os Arquivos", "*.*")]
        )
        
        if not filepath:
            print("  Nenhum arquivo selecionado.")
            self.view.texto_resultados.insert(tk.END, "Operação cancelada.\n")
            return
        
        print(f"  Abrindo arquivo: {filepath}")
        
        resultados_aceitos = []
        try:
            # 2. Lê o arquivo
            with open(filepath, 'r') as f:
                linhas = f.read().splitlines()
                
            if not linhas:
                self.view.texto_resultados.insert(tk.END, "Arquivo vazio.\n")
                return

            self.view.texto_resultados.insert(tk.END, f"--- RAs VÁLIDOS do arquivo .txt ---\n\n")
            
            # 3. Loop para validar cada linha (mesma lógica da acao_botao_2)
            for linha_original in linhas:
                linha_limpa = linha_original.strip()
                if not linha_limpa:
                    continue
                    
                try:
                    partes = linha_limpa.split('RA:')
                    if len(partes) != 2:
                        print(f"  Ignorando linha mal formatada do TXT: {linha_limpa}")
                        continue

                    ra_com_lixo = partes[1].strip().strip('"') 
                    ra_para_validar = ra_com_lixo.replace('-', '').replace('.', '')
                    
                    valido, _ = self.automato_ra.validar(ra_para_validar)
                    
                    if valido:
                        print(f"  RA ACEITO ({ra_para_validar}): {linha_limpa}")
                        self.view.texto_resultados.insert(tk.END, f"{linha_limpa}\n") 
                        resultados_aceitos.append(linha_limpa)
                    else:
                        print(f"  RA REJEITADO ({ra_para_validar}): {linha_limpa}")
                
                except Exception as e_parse:
                    print(f"  Erro ao analisar linha do TXT '{linha_limpa}': {e_parse}")
            
            if not resultados_aceitos:
                 self.view.texto_resultados.insert(tk.END, "\n--- Nenhum RA válido encontrado no arquivo. ---")

        except Exception as e:
            print(f"  Erro ao ler o arquivo: {e}")
            self.view.texto_resultados.insert(tk.END, f"Erro ao processar o arquivo: {e}\n")
