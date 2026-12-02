

class Projetor:
    def __init__(self, patrimonio, modelo):
        self.patrimonio = patrimonio
        self.modelo = modelo

    def __repr__(self):
        return f"Projetor(patrimonio = {self.patrimonio}, modelo ={self.modelo}:)"


class Sala:
    def __init__(self, numero):
        self.numero = numero
        self.projetor_atual = None

    def instalar(self, projetor):
        if self.projetor_atual is None:
            self.projetor_atual = projetor
            return True
        else:
            return False
        
    def remover(self):
        proj_ret = self.projetor_atual
        self.projetor_atual = None
        return proj_ret
    
    def __repr__(self):
        return f"Sala: numero = {self.numero}, o projetor atual é = {self.projetor_atual})"
    


prj1 = Projetor("P4864", 'ZECA PAGODINHO')
prj2 = Projetor('P225', 'BEE MOVIE')
sala = Sala('B207')

print('Projetores criados:', prj1, 'e', prj2)
print("Estado inicial:", sala)

resultado = sala.instalar(prj1)
print('instalar o primeiro projetor resultou', resultado)
print('Projetor na sala:', sala.projetor_atual)


resultado2= sala.instalar(prj2)
print('instalar o segundo projetor resultou', resultado2)
print('Projetor na sala:', sala.projetor_atual)


retirado = sala.remover()
print('Projetor retirado', retirado)
print('Patrimonio do projetor retirado', retirado.patrimonio)
print('Projetor na sala: None é igual a vazio', sala.projetor_atual)
print('Estado final: None é igual vazio', sala)