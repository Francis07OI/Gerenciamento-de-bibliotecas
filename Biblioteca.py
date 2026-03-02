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
    
 
#criando as superclasses itembiblioteca

class itembiblioteca:
    def __init__(self, codigo, titulo, ano):
        self.__codigo = codigo 
        self.__set_titulo(titulo)
        self.__disponivel = True

    def __set__titulo(self, valor):
        if not valor.strip():
            raise ValueError("o titulo não pode ser vazio.")
        self.__titulo = valor 

    def __set_ano(self, valor):
        if valor <= 0:
            raise ValueError("O ano deve ser maior que zero.")
        self.__ano = valor

    def get_titulo(self):
        return self.__titulo

    def get_ano(self):
        return self.__ano

    def esta_disponivel(self):
        return self.__disponivel

    def emprestar(self):
        if self.__disponivel:
            self.__disponivel = False
            print(f"Sucesso: '{self.__titulo}' emprestado.")
        else:
            print(f"Erro: '{self.__titulo}' já está ocupado.")

    def devolver(self):
        self.__disponivel = True
        print(f"Sucesso: '{self.__titulo}' devolvido.")

    def exibir_detalhes(self):
        pass

    # criando a herança para herdar o comportamento da superclassee o polimorfismo para detlhe de cada item 

    class livro(itembiblioteca):
        def __init__(self, codigo, titulo, ano, autor, num_paginas):
            super().__init__(codigo, titulo, ano)
            self.__autor = autor
            self.__num_paginas = num_paginas 

        def exibir_detalhes(self):
        status = "Disponível" if self.esta_disponivel() else "Emprestado"
        print(f"\n--- detalhes do livro  ---")
        print(f"Título: {self.get_titulo()}")
        print(f"Autor: {self.__autor} | Páginas: {self.__num_paginas}")
        print(f"Ano: {self.get_ano()} | Status: {status}")