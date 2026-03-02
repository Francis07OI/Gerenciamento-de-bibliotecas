class itembibliotea:
    def __init__(self,codigo, titulo, ano):
        self.codigo = codigo
        self.__set__titulo(titulo)
        self.__set__ano(ano)
        self.__disponivel = True
    def emprestar(self):
        if self.__disponivel:
            self.__disponivel = False 
            print(f"sucesso:'{self.__titulo}' foi emprestado.")
        else:
            print(f"Erro: '{self.__titulo}' ja esta emprestado.")



    def devolver(self):
        self.__disponivel = True 
        print(f"sucesso: '{self.__titulo}' foi devolvido e esta disponivel.")


    def exibir_detalhes (self):
        pass 
      
    def get_titulo(self):
        return self.__titulo

    def get_ano(self):
        return self.__ano

    def esta_disponivel(self):
        return self.__disponivel