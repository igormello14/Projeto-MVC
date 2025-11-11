import tkinter as tk
from tkinter import ttk

class View:
    def __init__(self, root, controller):
        print("     11-view")
        self.janela = root
        self.controlador = controller
        self.janela.geometry("400x350") 
        self.janela.title("Meu Projeto MVC Igor e Vinicyus")

        self.style = ttk.Style()
        self.style.configure('Cinza.TFrame', background='#4F4F4F')
        self.style.configure('BrancoTexto.TLabel', background='#4F4F4F', foreground='white')

        self._criar_frame_topo()
        self._criar_frame_meio()
        self._criar_frame_baixo()

    def _criar_frame_topo(self):
        # ... (Sem mudanças aqui) ...
        print("     12-view")
        self.frame_topo = ttk.Frame(self.janela, height=50, style='Cinza.TFrame')
        self.frame_topo.pack(fill="x", padx=1, pady=1)
        self.frame_topo.pack_propagate(False)
        self.label_titulo = ttk.Label(
            self.frame_topo, text="Cadastro de Alunos",
            font=("Helvetica", 16, "bold"), style='BrancoTexto.TLabel'
        )
        self.label_titulo.place(x=20, y=10)

    def _criar_frame_meio(self):
        # ... (Sem mudanças aqui) ...
        print("     13-view")
        self.frame_meio = ttk.Frame(self.janela)
        self.frame_meio.pack(padx=1, pady=1, fill="both", expand=True)
        
        # Campo Nome
        self.label_nome = ttk.Label(self.frame_meio, text="Nome:")
        self.label_nome.place(x=20, y=20)
        self.caixa_nome = ttk.Entry(self.frame_meio, width=40)
        self.caixa_nome.place(x=150, y=20)

        # Campo RA
        self.label_ra = ttk.Label(self.frame_meio, text="RA:")
        self.label_ra.place(x=20, y=60)
        self.caixa_ra = ttk.Entry(self.frame_meio, width=40)
        self.caixa_ra.place(x=150, y=60)
        
        # Botão Entrar
        self.botao_entrar = ttk.Button(
            self.frame_meio, 
            text="Cadastrar", 
            command=self.controlador.handle_salvar_aluno
        )
        self.botao_entrar.place(x=150, y=100)

        # Label e Caixa de Resultados
        self.label_resultados = ttk.Label(self.frame_meio, text="Mensagens e Resultados:")
        self.label_resultados.place(x=20, y=140)
        self.texto_resultados = tk.Text(self.frame_meio, height=8, width=45)
        self.texto_resultados.place(x=20, y=160)
        self.scrollbar_resultados = ttk.Scrollbar(self.frame_meio, 
                                                  orient="vertical", 
                                                  command=self.texto_resultados.yview)
        self.scrollbar_resultados.place(x=375, y=160, height=130) 
        self.texto_resultados.config(yscrollcommand=self.scrollbar_resultados.set)


    def _criar_frame_baixo(self):
        print("     14-view")
        self.frame_baixo = ttk.Frame(self.janela, height=50, style='Cinza.TFrame')
        self.frame_baixo.pack(fill="x", padx=1, pady=1, side="bottom")
        self.frame_baixo.pack_propagate(False)
        
        # Botão de Buscar no DB (movido para a esquerda)
        self.botao_buscar_db = ttk.Button(
            self.frame_baixo, 
            text="Buscar no DB",
            command=self.controlador.acao_botao_2 
        ) 
        self.botao_buscar_db.place(x=20, y=10) # <-- Posição X alterada

        self.botao_buscar_txt = ttk.Button(
            self.frame_baixo, 
            text="Buscar Teste (.txt)", # Texto do novo botão
            command=self.controlador.acao_botao_3 # Liga na nova função
        ) 
        self.botao_buscar_txt.place(x=150, y=10) # Posição ao lado do outro
