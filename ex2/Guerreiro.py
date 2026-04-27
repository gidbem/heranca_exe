from Personagem import Personagem
class Guerreiro(Personagem):
    def __init__(self, nome, armadura):
        super().__init__(nome, hp = 150)
        self.armadura = armadura



