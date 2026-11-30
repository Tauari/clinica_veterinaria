import io
from contextlib import redirect_stdout
from datetime import date

from estruturas.lista import Lista
from estruturas.fila import Fila
from estruturas.arvore import NoArvore
from clinica.tutores import CadastroTutores
from clinica.atendimento import Atendimento
from clinica.diagnostico import criar_arvore, marcar_alterado
from clinica.estoque import Estoque
from clinica.prontuario import Prontuarios
from clinica.pagamento import Caixa

lista = Lista()
for n in (1, 2, 3):
    lista.adicionar(n)
assert list(lista) == [1, 2, 3]
assert lista.buscar(lambda n: n == 2) == 2
assert lista.buscar(lambda n: n == 9) is None
assert lista.remover(lambda n: n == 3) == 3
lista.adicionar(4)
assert list(lista) == [1, 2, 4]
assert lista.remover(lambda n: n == 1) == 1
assert list(lista) == [2, 4]

fila = Fila()
assert fila.vazia() and fila.desenfileirar() is None
fila.enfileirar("a")
fila.enfileirar("b")
assert fila.primeiro() == "a"
assert fila.desenfileirar() == "a"
assert fila.desenfileirar() == "b"
assert fila.vazia()
fila.enfileirar("c")
assert list(fila) == ["c"]

raiz = NoArvore("Animal")
pele = raiz.adicionar_filho("Pele")
pele.adicionar_filho("Pelos")
raiz.adicionar_filho("Sistema respiratório")
saida = io.StringIO()
with redirect_stdout(saida):
    raiz.exibir()
assert saida.getvalue() == "Animal\n    Pele\n        Pelos\n    Sistema respiratório\n"
assert raiz.buscar(lambda d: d == "Pelos") == "Pelos"
assert raiz.buscar(lambda d: d == "Unhas") is None

cadastro = CadastroTutores()
assert cadastro.cadastrar_tutor("Ana", "111", "9999") is not None
assert cadastro.cadastrar_tutor("Outra Ana", "111", "8888") is None
assert cadastro.cadastrar_animal("111", "Rex", "Cão", "Vira-lata", 3) is not None
assert cadastro.cadastrar_animal("111", "Mia", "Gato", "Siamês", 2) is not None
assert cadastro.cadastrar_animal("111", "Rex", "Cão", "Poodle", 1) is None
assert cadastro.cadastrar_animal("999", "Bob", "Cão", "Pug", 1) is None
assert cadastro.buscar_animal("111", "Mia").raca == "Siamês"
assert cadastro.remover_animal("111", "Rex").nome == "Rex"
assert cadastro.buscar_animal("111", "Rex") is None
assert cadastro.remover_tutor("111").nome == "Ana"
assert cadastro.buscar_tutor("111") is None

atendimento = Atendimento(consultorios=1)
atendimento.chegar("Rex", "Ana", "vômito")
atendimento.chegar("Mia", "Ana", "atropelamento", emergencia=True)
atendimento.chegar("Bob", "Caio", "intoxicação", emergencia=True)
assert atendimento.chamar().animal == "Mia"
assert atendimento.chamar() is None
assert atendimento.liberar_consultorio().animal == "Bob"
assert atendimento.liberar_consultorio().animal == "Rex"
assert atendimento.liberar_consultorio() is None
assert atendimento.livres == 1

arvore = criar_arvore()
assert marcar_alterado(arvore, "DIG-01").nome == "Estômago"
assert marcar_alterado(arvore, "Pele").estado == "Alterado"
assert marcar_alterado(arvore, "XYZ") is None
saida = io.StringIO()
with redirect_stdout(saida):
    arvore.exibir()
assert "        Estômago (DIG-01) - Alterado\n" in saida.getvalue()
assert "        Intestino (DIG-02) - Saudável\n" in saida.getvalue()

hoje = date(2026, 11, 30)
estoque = Estoque()
estoque.cadastrar_produto("ANT", "Antibiótico", minimo=5)
estoque.comprar("ANT", "L1", "Fornec A", 10, 20, date(2026, 1, 1), date(2026, 6, 1), 4)
estoque.comprar("ANT", "L2", "Fornec A", 12, 25, date(2026, 2, 1), date(2027, 1, 1), 3)
estoque.comprar("ANT", "L3", "Fornec B", 11, 22, date(2026, 3, 1), date(2027, 6, 1), 10)
with redirect_stdout(io.StringIO()):
    consumo = estoque.baixar("ANT", 5, hoje)
assert [(lote.numero, qtd) for lote, qtd in consumo] == [("L2", 3), ("L3", 2)]
assert [lote.numero for produto, lote in estoque.perdas] == ["L1"]
assert estoque.buscar_produto("ANT").quantidade() == 8
assert estoque.baixar("ANT", 100, hoje) is None
assert estoque.ajustar("ANT", "L3", 2).quantidade == 2
saida = io.StringIO()
with redirect_stdout(saida):
    assert estoque.verificar_minimo(estoque.buscar_produto("ANT"))
assert "ALERTA" in saida.getvalue()

estoque = Estoque()
estoque.cadastrar_produto("VER", "Vermífugo", minimo=0)
estoque.comprar("VER", "V1", "Fornec A", 5, 10, date(2026, 1, 1), date(2027, 1, 1), 2)
estoque.comprar("VER", "V2", "Fornec A", 6, 12, date(2026, 2, 1), date(2027, 2, 1), 5)
prontuarios = Prontuarios(estoque)
caixa = Caixa(estoque, prontuarios)
espera = Atendimento(1).chegar("Rex", "Ana", "ferimento na pata")
numero = prontuarios.abrir(espera, "Dr. João").numero
assert prontuarios.adicionar_medicamento(numero, "VER", 2).quantidade == 2
assert prontuarios.adicionar_medicamento(numero, "VER", 1).quantidade == 3
assert prontuarios.adicionar_medicamento(numero, "VER", 10) is None
assert prontuarios.adicionar_medicamento(numero, "XXX", 1) is None
prontuarios.adicionar_procedimento(numero, "Consulta", 100)
prontuarios.adicionar_procedimento(numero, "Exame", 80)
assert prontuarios.remover_procedimento(numero, "Exame").nome == "Exame"
assert caixa.fechar(numero, "Ana", "PIX", 1, hoje) is None
prontuarios.dar_alta(numero)
assert caixa.fechar(numero, "Ana", "Cheque", 1, hoje) is None
assert caixa.fechar(numero, "Ana", "Cartão", 0, hoje) is None
pagamento = caixa.fechar(numero, "Ana", "Dinheiro", 5, hoje)
assert pagamento.parcelas == 1
assert pagamento.valor_medicamentos == 2 * 10 + 1 * 12
assert pagamento.total == 132
assert [(consumo.lote.numero, consumo.quantidade) for consumo in caixa.consumos] == [("V1", 2), ("V2", 1)]
assert estoque.buscar_produto("VER").quantidade() == 4
assert prontuarios.buscar(numero) is None

print("ok")
