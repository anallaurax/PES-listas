


class Computador:
    def __init__(self, patrimonio, sistema):
        self.patrionio = patrimonio
        self.sistema = sistema


class Laboratorio:
    def __init__(self, nome, computadores):
        self.nome = nome
        self.computadores = []

    def adicionar_computadores(self, patrimonio, sistema):
        computador = Computador(patrimonio, sistema)
        self.computadores.append(computador)

    def total(self):
      return len(self.computadores)
    
    def relatorio(self):
        if self.total() == 0:
            return f" NENHUM COMPUTADOR CADASTRADO"
        else:
            return f"O nome é: {self.nome}, o patrimonio é: {self.patrimonio}, o sistema é {self.sistema}, e o total é {self.total()}"
        
    



#teste

nome = input('Digite o  nome do laboratório:')
comp = input('Digite o nome do comp:')
lab = Laboratorio(nome, comp)

print(lab.relatorio())
print("resultado:" )
print(lab.total())

print("Cadastro de computadores:")

for i in range(3):

    print('Os compututadores sao:')
   

    
    patri = int(input('Digite o patrimonio do computador:'))
    sis = input("Digite o sistema operacional do computador: ")

    lab.adicionar_computadores(patri, sis)

    print(lab.relatorio())

    

