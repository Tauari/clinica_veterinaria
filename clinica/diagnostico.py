from estruturas.arvore import NoArvore


class Parte:
    def __init__(self, nome, codigo=None):
        self.nome = nome
        self.codigo = codigo
        self.estado = "Saudável"

    def __str__(self):
        if self.codigo:
            return f"{self.nome} ({self.codigo}) - {self.estado}"
        return f"{self.nome} - {self.estado}"


def criar_arvore():
    animal = NoArvore(Parte("Animal"))

    digestorio = animal.adicionar_filho(Parte("Sistema digestório"))
    digestorio.adicionar_filho(Parte("Estômago", "DIG-01"))
    digestorio.adicionar_filho(Parte("Intestino", "DIG-02"))

    respiratorio = animal.adicionar_filho(Parte("Sistema respiratório"))
    respiratorio.adicionar_filho(Parte("Pulmões", "RES-01"))
    respiratorio.adicionar_filho(Parte("Traqueia", "RES-02"))

    pele = animal.adicionar_filho(Parte("Pele"))
    pele.adicionar_filho(Parte("Pelos", "PEL-01"))
    pele.adicionar_filho(Parte("Unhas", "PEL-02"))

    return animal


def marcar_alterado(arvore, item):
    parte = arvore.buscar(lambda parte: parte.nome == item or parte.codigo == item)
    if parte:
        parte.estado = "Alterado"
    return parte
