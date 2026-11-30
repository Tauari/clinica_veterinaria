from datetime import datetime

from clinica.diagnostico import criar_arvore
from estruturas.lista import Lista


class Medicamento:
    def __init__(self, codigo, quantidade):
        self.codigo = codigo
        self.quantidade = quantidade


class Procedimento:
    def __init__(self, nome, valor):
        self.nome = nome
        self.valor = valor


class Prontuario:
    def __init__(self, numero, animal, tutor, veterinario):
        self.numero = numero
        self.animal = animal
        self.tutor = tutor
        self.veterinario = veterinario
        self.abertura = datetime.now()
        self.diagnostico = criar_arvore()
        self.medicamentos = Lista()
        self.procedimentos = Lista()
        self.alta = False


class Prontuarios:
    def __init__(self, estoque):
        self.estoque = estoque
        self.abertos = Lista()
        self.ultimo_numero = 0

    def abrir(self, espera, veterinario):
        self.ultimo_numero += 1
        prontuario = Prontuario(self.ultimo_numero, espera.animal, espera.tutor, veterinario)
        self.abertos.adicionar(prontuario)
        return prontuario

    def buscar(self, numero):
        return self.abertos.buscar(lambda prontuario: prontuario.numero == numero)

    def adicionar_medicamento(self, numero, codigo, quantidade):
        prontuario = self.buscar(numero)
        produto = self.estoque.buscar_produto(codigo)
        if prontuario is None or produto is None or quantidade <= 0:
            return None
        medicamento = prontuario.medicamentos.buscar(lambda medicamento: medicamento.codigo == codigo)
        total = quantidade
        if medicamento:
            total += medicamento.quantidade
        if produto.quantidade() < total:
            return None
        if medicamento:
            medicamento.quantidade = total
        else:
            medicamento = Medicamento(codigo, quantidade)
            prontuario.medicamentos.adicionar(medicamento)
        return medicamento

    def remover_medicamento(self, numero, codigo):
        prontuario = self.buscar(numero)
        if prontuario is None:
            return None
        return prontuario.medicamentos.remover(lambda medicamento: medicamento.codigo == codigo)

    def adicionar_procedimento(self, numero, nome, valor):
        prontuario = self.buscar(numero)
        if prontuario is None:
            return None
        procedimento = Procedimento(nome, valor)
        prontuario.procedimentos.adicionar(procedimento)
        return procedimento

    def remover_procedimento(self, numero, nome):
        prontuario = self.buscar(numero)
        if prontuario is None:
            return None
        return prontuario.procedimentos.remover(lambda procedimento: procedimento.nome == nome)

    def dar_alta(self, numero):
        prontuario = self.buscar(numero)
        if prontuario:
            prontuario.alta = True
        return prontuario
