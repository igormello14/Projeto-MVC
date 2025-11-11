# models/automato.py

class AutomatoRA:
    """
    Esta classe atua como um validador (autômato) para 
    RAs (Registros Acadêmicos) com base em regras específicas.
    
    A "nota" (estado de aceitação) é definida pelas seguintes regras:
    1. Deve ter exatamente 8 caracteres.
    2. Deve começar com "05".
    3. O antepenúltimo caractere (índice 5) deve ser "0".
    """
    
    def __init__(self):
        # "Coisas padrões" pedidas: definindo as regras como constantes
        self.TAMANHO_ESPERADO = 8
        self.PREFIXO_ESPERADO = "05"
        self.INDICE_ANTEPENULTIMO = 5 # (Para um RA de 8 chars, o índice 5 é o antepenúltimo)
        self.VALOR_ANTEPENULTIMO = "0"
        print("  Autômato de RA inicializado.")

    def validar(self, ra_string):
        """
        Executa a validação do RA, simulando a aceitação do autômato.
        Retorna: (True, "Mensagem de sucesso") ou (False, "Mensagem de erro")
        """
        
        # Regra 1: Tamanho (Estado de Erro 1)
        if len(ra_string) != self.TAMANHO_ESPERADO:
            msg = f"Erro: O RA deve ter exatamente {self.TAMANHO_ESPERADO} caracteres."
            return False, msg
        
        # Regra 2: Prefixo (Estado de Erro 2)
        if not ra_string.startswith(self.PREFIXO_ESPERADO):
            msg = f"Erro: O RA deve começar com '{self.PREFIXO_ESPERADO}'."
            return False, msg
            
        # Regra 3: Antepenúltimo (Estado de Erro 3)
        if ra_string[self.INDICE_ANTEPENULTIMO] != self.VALOR_ANTEPENULTIMO:
            msg = f"Erro: O antepenúltimo dígito (índice 5) deve ser '{self.VALOR_ANTEPENULTIMO}'."
            return False, msg
            
        # Se passou por todas as regras, é aceito
        return True, "RA aceito pelo autômato."
