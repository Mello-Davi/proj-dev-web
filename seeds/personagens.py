"""Seed inicial dos 8 personagens da Terra-média."""

from app.extensions import db
from app.models import Personagem

PERSONAGENS_INICIAIS = [
    {
        "nome": "Aragorn II Elessar",
        "apelido": "Também conhecido como Passolargo (Strider)",
        "raca": "Homem / Dúnedain",
        "categoria": "sociedade",
        "descricao": (
            "Herdeiro legítimo de Isildur e dos tronos de Arnor e Gondor. Liderou a "
            "Sociedade do Anel com bravura após a queda de Gandalf em Moria."
        ),
        "armas": (
            "Andúril, a Chama do Ocidente (forjada a partir dos fragmentos de Narsil)"
        ),
        "feitos_notaveis": (
            "Linhagem: Casa de Telcontar, descendente de Elendil e Isildur.\n"
            "Título: 35º Rei de Gondor e 1º Grão-Rei do Reino Reunificado."
        ),
        "citacao": (
            "Pela honra de tudo aquilo que vocês prezam nesta boa terra, eu lhes "
            "digo para resistir, Homens do Ocidente!"
        ),
        "imagem": "assets/img/aragorn.jpg",
    },
    {
        "nome": "Gandalf, o Cinzento",
        "apelido": "Conhecido pelos elfos como Mithrandir",
        "raca": "Maia / Istari",
        "categoria": "magos sociedade",
        "descricao": (
            "Enviado dos Valar para despertar a coragem dos Povos Livres. Portador "
            "do anel de fogo Narya e empunhador da espada élfica Glamdring."
        ),
        "armas": "Glamdring, a espada élfica",
        "feitos_notaveis": (
            "Ordem: Istari (Magos enviados por Valinor).\n"
            "Anel dos Elfos: Narya, o Anel do Fogo, entregue por Círdan.\n"
            "Montaria: Scadufax (Shadowfax), o senhor dos cavalos."
        ),
        "citacao": (
            "Tudo o que temos de decidir é o que fazer com o tempo que nos é dado."
        ),
        "imagem": "assets/img/gandalf.jpg",
    },
    {
        "nome": "Frodo Bolseiro",
        "apelido": "O Portador do Um Anel",
        "raca": "Hobbit do Condado",
        "categoria": "sociedade",
        "descricao": (
            "Um pacífico hobbit do Bolsão que aceitou o fardo quase impossível de "
            "marchar até o Monte da Perdição para aniquilar o Um Anel."
        ),
        "armas": "Lâmina Ferroada (Sting) e cota de malha de Mithril de Bilbo",
        "feitos_notaveis": (
            "Origem: Bolsão, Hobbiton, O Condado.\nCompanheiro Fiel: Samwise Gamgee."
        ),
        "citacao": "Eu levarei o Anel, embora não conheça o caminho.",
        "imagem": "assets/img/frodo.jpg",
    },
    {
        "nome": "Legolas Folhaverde",
        "apelido": "Príncipe do Reino da Floresta",
        "raca": "Elfo Sindar",
        "categoria": "elfos sociedade",
        "descricao": (
            "Arqueiro formidável de olhos aguçados e passos silenciosos. "
            "Desenvolveu uma amizade eterna e lendária com o anão Gimli."
        ),
        "armas": "Arco e flechas",
        "feitos_notaveis": (
            "Origem: Floresta das Trevas (Mirkwood), filho do Rei Thranduil.\n"
            "Habilidades: Pontaria infalível, capacidade de andar sobre a neve "
            "sem afundar.\n"
            "Laço de Honra: Amizade histórica que quebrou séculos de rancor entre "
            "Elfos e Anões."
        ),
        "citacao": "Um sol vermelho nasce. Sangue foi derramado esta noite.",
        "imagem": "assets/img/legolas.jpg",
    },
    {
        "nome": "Galadriel",
        "apelido": "Senhora da Floresta Dourada de Lothlórien",
        "raca": "Alta Elfa (Noldor)",
        "categoria": "elfos",
        "descricao": (
            "Uma das criaturas mais nobres, sábias e poderosas da Terra-média. "
            "Portadora de Nenya, o Anel da Água, e capaz de penetrar a mente de "
            "Sauron."
        ),
        "armas": None,
        "feitos_notaveis": (
            "Reino: Caras Galadhon, Floresta de Lothlórien.\n"
            "Poderes: Telepatia, vidência através do Espelho d'Água e proteção "
            "imaculada contra o mal."
        ),
        "citacao": "Mesmo a menor das criaturas pode mudar o curso do futuro.",
        "imagem": "assets/img/galadriel.jpg",
    },
    {
        "nome": "Sauron",
        "apelido": "O Senhor dos Anéis e Forjador de Barad-dûr",
        "raca": "Maia Decaído",
        "categoria": "antagonistas",
        "descricao": (
            "O principal antagonista da Terceira Era. Forjou o Um Anel nas chamas "
            "da Montanha da Perdição para dominar todos os povos de Arda sob a "
            "escuridão."
        ),
        "armas": None,
        "feitos_notaveis": (
            "Fortaleza: Barad-dûr, a Torre Sombria de Mordor.\n"
            "Mestre Original: Morgoth (Melkor), o primeiro Senhor do Escuro.\n"
            "O Um Anel: Concentrou nele a maior parte de seu próprio poder e "
            "vontade tirânica."
        ),
        "citacao": (
            "Um Anel para a todos governar, Um Anel para encontrá-los, Um Anel para "
            "a todos trazer e na escuridão aprisioná-los."
        ),
        "imagem": "assets/img/sauron.jpg",
    },
    {
        "nome": "Samwise Gamgi",
        "apelido": "O Herói Mais Fiel da Terra-média",
        "raca": "Hobbit do Condado",
        "categoria": "sociedade",
        "descricao": (
            "Jardineiro do Bolsão cuja lealdade inabalável e coragem indomável "
            "guiaram Frodo através das terras desoladas de Mordor até a Montanha da "
            "Perdição."
        ),
        "armas": None,
        "feitos_notaveis": (
            "Origem: Condado (Colina de Bolsão).\n"
            "Função: Guardião fiel de Frodo Bolseiro e membro da Sociedade do "
            "Anel.\n"
            "Feito Heroico: Enfrentou a aranha Laracna e carregou Frodo encosta "
            "acima na Montanha da Perdição."
        ),
        "citacao": (
            "Há algo de bom neste mundo, Sr. Frodo, e vale a pena lutar por isso."
        ),
        "imagem": "assets/img/samwise.jpg",
    },
    {
        "nome": "Saruman, o Branco",
        "apelido": "Líder dos Magos e Senhor de Isengard",
        "raca": "Maia / Istari",
        "categoria": "magos antagonistas",
        "descricao": (
            "Originalmente o líder do Conselho Branco, foi corrompido pela soberba "
            "e pelo poder de Sauron através do Palantír, forjando um exército de "
            "Uruk-hai em Orthanc."
        ),
        "armas": None,
        "feitos_notaveis": (
            "Fortaleza: Orthanc, no círculo de Isengard.\n"
            "Ordem: Líder da Ordem dos Istari (Magos) e outrora presidente do "
            "Conselho Branco.\n"
            "Queda: Cedeu à ambição do poder e à influência de Mordor através do "
            "Palantír de Orthanc."
        ),
        "citacao": (
            "Contra o poder de Mordor não pode haver vitória. Temos que nos unir a "
            "ele, Gandalf."
        ),
        "imagem": "assets/img/saruman.jpg",
    },
]


def seed_personagens():
    """Insere os 8 personagens iniciais no banco caso ainda não existam."""
    inseridos = 0

    for dados in PERSONAGENS_INICIAIS:
        if Personagem.query.filter_by(nome=dados["nome"]).first() is None:
            db.session.add(Personagem(**dados))
            inseridos += 1

    db.session.commit()
    return inseridos
