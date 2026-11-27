import io
from contextlib import redirect_stdout

from estruturas.lista import Lista
from estruturas.fila import Fila
from estruturas.arvore import NoArvore
from clinica.tutores import CadastroTutores

# Lista
lista = Lista()
for n in (1, 2, 3):
    lista.adicionar(n)
assert list(lista) == [1, 2, 3]
assert lista.buscar(lambda n: n == 2) == 2
assert lista.buscar(lambda n: n == 9) is None
assert lista.remover(lambda n: n == 3) == 3
lista.adicionar(4)  # depois de remover o último, o fim tem que apontar para o 2
assert list(lista) == [1, 2, 4]
assert lista.remover(lambda n: n == 1) == 1
assert list(lista) == [2, 4]

# Fila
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

# Árvore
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

# Tutores e animais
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

print("ok")
