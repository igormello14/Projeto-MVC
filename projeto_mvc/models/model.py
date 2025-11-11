import sqlite3 # Importa a biblioteca do SQLite

class Model:
    def __init__(self, controller):
        self.controller = controller
        print("  6-model")
        self.conexao = sqlite3.connect('alunos.db')
        self._criar_tabela()

    def _criar_tabela(self):
        print("  7-model (verificando/criando tabela)")
        try:
            cursor = self.conexao.cursor()
            # --- MUDANÇA AQUI ---
            # Simplificamos a tabela para guardar a string formatada
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS alunos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dados_aluno TEXT
            )
            """)
            self.conexao.commit()
            print("   Tabela 'alunos' (simplificada) criada.")
        except sqlite3.Error as e:
            print(f"   Erro ao criar tabela: {e}")

    # --- MUDANÇA AQUI ---
    # Agora recebe apenas UMA string formatada
    def salvar_aluno(self, dados_formatados):
        print(f" (model) Salvando dados: {dados_formatados}")
        try:
            cursor = self.conexao.cursor()
            cursor.execute("""
            INSERT INTO alunos (dados_aluno) 
            VALUES (?)
            """, (dados_formatados,)) # Passa a string como uma tupla
            
            self.conexao.commit()
            print("   Aluno salvo no banco de dados!")
            return "Aluno salvo com sucesso!"
            
        except sqlite3.Error as e:
            print(f"   Erro ao inserir aluno: {e}")
            return f"Erro ao salvar: {e}"

   
    def buscar_todos_alunos(self):
        """
        Busca todas as entradas de alunos salvas no banco de dados.
        Retorna uma lista de strings.
        """
        print(" (model) Buscando todos os alunos no DB...")
        try:
            cursor = self.conexao.cursor()
            cursor.execute("SELECT dados_aluno FROM alunos ORDER BY id")
            
            # fetchall() retorna uma lista de tuplas, ex: [('NOME: ...',), ('NOME: ...',)]
            resultados_tuplas = cursor.fetchall()
            
            # Convertemos para uma lista simples de strings
            resultados_lista = [item[0] for item in resultados_tuplas]
            
            print(f"  Encontrados {len(resultados_lista)} registros.")
            return resultados_lista
            
        except sqlite3.Error as e:
            print(f"   Erro ao buscar alunos: {e}")
            return [] # Retorna lista vazia em caso de erro

    # Função antiga (só para o botão 1 não dar erro, se ele ainda existir)
    def acessar_bd(self, acao: str):
        print("  (model) 'acessar_db' de exemplo chamado")
        return "Consultei o BD! vindo de '"+acao+"'"
