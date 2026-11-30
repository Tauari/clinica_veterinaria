from datetime import date

from clinica.atendimento import Atendimento
from clinica.diagnostico import marcar_alterado
from clinica.estoque import Estoque
from clinica.pagamento import Caixa
from clinica.prontuario import Prontuarios
from clinica.tutores import CadastroTutores

hoje = date.today()

cadastro = CadastroTutores()
cadastro.cadastrar_tutor("Ana Souza", "123.456.789-00", "(11) 98888-1111")
cadastro.cadastrar_tutor("Carlos Lima", "987.654.321-00", "(11) 97777-2222")
cadastro.cadastrar_animal("123.456.789-00", "Rex", "Cão", "Vira-lata", 5)
cadastro.cadastrar_animal("123.456.789-00", "Mia", "Gato", "Siamês", 2)
cadastro.cadastrar_animal("987.654.321-00", "Thor", "Cão", "Labrador", 7)

estoque = Estoque()
estoque.cadastrar_produto("ANT01", "Antibiótico", minimo=5)
estoque.cadastrar_produto("VAC01", "Vacina antirrábica", minimo=3)
estoque.comprar("ANT01", "L100", "VetFarma", 15.0, 30.0, date(2025, 1, 10), date(2025, 12, 31), 4)
estoque.comprar("ANT01", "L101", "VetFarma", 16.0, 32.0, date(2026, 3, 5), date(2027, 3, 5), 3)
estoque.comprar("ANT01", "L102", "PetMed", 14.0, 28.0, date(2026, 8, 20), date(2027, 8, 20), 10)
estoque.comprar("VAC01", "L200", "PetMed", 40.0, 80.0, date(2026, 6, 1), date(2027, 6, 1), 5)

prontuarios = Prontuarios(estoque)
caixa = Caixa(estoque, prontuarios)
atendimento = Atendimento(consultorios=1)

print("1. Chegada dos animais")
for cpf, nome, queixa, emergencia in (
    ("123.456.789-00", "Rex", "vômito", False),
    ("987.654.321-00", "Thor", "atropelamento", True),
    ("123.456.789-00", "Mia", "falta de apetite", False),
):
    tutor = cadastro.buscar_tutor(cpf)
    animal = cadastro.buscar_animal(cpf, nome)
    atendimento.chegar(animal, tutor, queixa, emergencia)
    tipo = "emergência" if emergencia else "normal"
    print(f"   {animal.nome} ({tutor.nome}) chegou com {queixa}, fila {tipo}")

print("\n2. Chamada para o consultório e abertura do prontuário")
espera = atendimento.chamar()
prontuario = prontuarios.abrir(espera, "Dra. Paula")
print(f"   Chamado: {espera.animal.nome}, prontuário {prontuario.numero}, {prontuario.veterinario}")

print("\n3. Diagnóstico")
marcar_alterado(prontuario.diagnostico, "PEL-02")
marcar_alterado(prontuario.diagnostico, "RES-01")
prontuario.diagnostico.exibir()

print("\n4. Medicamentos e procedimentos")
prontuarios.adicionar_medicamento(prontuario.numero, "ANT01", 5)
prontuarios.adicionar_medicamento(prontuario.numero, "VAC01", 1)
prontuarios.adicionar_procedimento(prontuario.numero, "Consulta", 150.0)
prontuarios.adicionar_procedimento(prontuario.numero, "Raio-X", 200.0)
prontuarios.adicionar_procedimento(prontuario.numero, "Curativo", 50.0)
prontuarios.remover_procedimento(prontuario.numero, "Raio-X")
prontuarios.remover_medicamento(prontuario.numero, "VAC01")
for medicamento in prontuario.medicamentos:
    print(f"   Medicamento {medicamento.codigo}: {medicamento.quantidade} un.")
for procedimento in prontuario.procedimentos:
    print(f"   Procedimento {procedimento.nome}: R$ {procedimento.valor:.2f}")

print("\n5. Alta, fechamento e pagamento")
if caixa.fechar(prontuario.numero, "Carlos Lima", "PIX", 1, hoje) is None:
    print("   O prontuário não pode ser fechado antes da alta")
prontuarios.dar_alta(prontuario.numero)
pagamento = caixa.fechar(prontuario.numero, "Carlos Lima", "Cartão", 3, hoje)
print(f"   Pago por {pagamento.pagador} no {pagamento.forma} em {pagamento.parcelas}x")
print(f"   Medicamentos R$ {pagamento.valor_medicamentos:.2f}, procedimentos R$ {pagamento.valor_procedimentos:.2f}, total R$ {pagamento.total:.2f}")
print(f"   Data: {pagamento.data:%d/%m/%Y %H:%M}")

print("\nConsumo registrado")
for consumo in caixa.consumos:
    print(f"   {consumo.tutor.nome} / {consumo.animal.nome}: {consumo.quantidade} un. de {consumo.produto.nome}, lote {consumo.lote.numero}, R$ {consumo.valor:.2f}")

print("\nPerdas por validade")
for produto, lote in estoque.perdas:
    print(f"   {produto.nome}, lote {lote.numero}, {lote.quantidade} un., venceu em {lote.validade:%d/%m/%Y}")

print("\nConsultório liberado")
proximo = atendimento.liberar_consultorio()
print(f"   Próximo a ser atendido: {proximo.animal.nome} ({proximo.queixa})")
