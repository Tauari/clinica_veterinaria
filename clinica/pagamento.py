from datetime import datetime

from estruturas.lista import Lista


class Pagamento:
    def __init__(self, pagador, prontuario, forma, parcelas, valor_medicamentos, valor_procedimentos):
        self.pagador = pagador
        self.prontuario = prontuario
        self.forma = forma
        self.parcelas = parcelas
        self.valor_medicamentos = valor_medicamentos
        self.valor_procedimentos = valor_procedimentos
        self.total = valor_medicamentos + valor_procedimentos
        self.data = datetime.now()


class Consumo:
    def __init__(self, tutor, animal, prontuario, produto, lote, quantidade):
        self.tutor = tutor
        self.animal = animal
        self.prontuario = prontuario
        self.produto = produto
        self.lote = lote
        self.quantidade = quantidade
        self.valor = quantidade * lote.preco_venda


class Caixa:
    def __init__(self, estoque, prontuarios):
        self.estoque = estoque
        self.prontuarios = prontuarios
        self.pagamentos = Lista()
        self.consumos = Lista()

    def fechar(self, numero, pagador, forma, parcelas, hoje):
        prontuario = self.prontuarios.buscar(numero)
        if prontuario is None or not prontuario.alta:
            return None
        if forma not in ("PIX", "Cartão", "Dinheiro"):
            return None
        if forma != "Cartão":
            parcelas = 1
        if parcelas < 1:
            return None

        self.estoque.descartar_vencidos(hoje)
        for medicamento in prontuario.medicamentos:
            if self.estoque.buscar_produto(medicamento.codigo).quantidade() < medicamento.quantidade:
                return None

        valor_medicamentos = 0
        for medicamento in prontuario.medicamentos:
            produto = self.estoque.buscar_produto(medicamento.codigo)
            for lote, quantidade in self.estoque.baixar(medicamento.codigo, medicamento.quantidade, hoje):
                consumo = Consumo(prontuario.tutor, prontuario.animal, numero, produto, lote, quantidade)
                self.consumos.adicionar(consumo)
                valor_medicamentos += consumo.valor

        valor_procedimentos = 0
        for procedimento in prontuario.procedimentos:
            valor_procedimentos += procedimento.valor

        pagamento = Pagamento(pagador, numero, forma, parcelas, valor_medicamentos, valor_procedimentos)
        self.pagamentos.adicionar(pagamento)
        self.prontuarios.abertos.remover(lambda prontuario: prontuario.numero == numero)
        return pagamento
