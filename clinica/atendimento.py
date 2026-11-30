from datetime import datetime

from estruturas.fila import Fila


class Espera:
    def __init__(self, animal, tutor, queixa):
        self.animal = animal
        self.tutor = tutor
        self.queixa = queixa
        self.chegada = datetime.now()


class Atendimento:
    def __init__(self, consultorios):
        self.livres = consultorios
        self.emergencia = Fila()
        self.normal = Fila()

    def chegar(self, animal, tutor, queixa, emergencia=False):
        espera = Espera(animal, tutor, queixa)
        if emergencia:
            self.emergencia.enfileirar(espera)
        else:
            self.normal.enfileirar(espera)
        return espera

    def chamar(self):
        if self.livres == 0:
            return None
        if not self.emergencia.vazia():
            espera = self.emergencia.desenfileirar()
        else:
            espera = self.normal.desenfileirar()
        if espera:
            self.livres -= 1
        return espera

    def liberar_consultorio(self):
        self.livres += 1
        return self.chamar()
