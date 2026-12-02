"""Seed inicial dos 6 reinos e lugares da Terra-média."""

from app.extensions import db
from app.models import Lugar

LUGARES_INICIAIS = [
    {
        "nome": "O Condado",
        "slug": "o-condado",
        "regiao": "Eriador Ocidental",
        "descricao": (
            "Um território bucólico repleto de tocas hobbits aconchegantes, "
            "moinhos e colinas verdes. Seus habitantes prezam a paz, "
            "banquetes diários e jardinagem cuidadosa."
        ),
        "vilas_ou_capital": "Hobbiton, Beirágua, Grilos",
        "governo_ou_lider": "Hobbits da linhagem Pés-peludos, Cascalves e Alvos",
        "marco_historico": "Terra pacífica onde começou a jornada do Um Anel",
        "destaque_carrossel": True,
        "legenda_carrossel": (
            "Terra fértil, pacífica e alegre habitada pelos Hobbits, "
            "onde a boa comida e festas nunca faltam."
        ),
        "imagem": "assets/img/condado.jpg",
    },
    {
        "nome": "Valfenda (Imladris)",
        "slug": "valfenda",
        "regiao": "Montanhas Sombrias",
        "descricao": (
            "Escondida em um vale íngreme cortado por cascatas de água cristalina, "
            "Valfenda é o santuário dos elfos onde canções antigas e tratados "
            "históricos continuam vivos."
        ),
        "vilas_ou_capital": "Imladris (A Última Casa Amiga)",
        "governo_ou_lider": "Elrond Meio-Elfo",
        "marco_historico": "Conselho de Elrond e a forja da Sociedade",
        "destaque_carrossel": True,
        "legenda_carrossel": (
            "A Última Casa Amiga a leste do Mar, refúgio de paz, cura e "
            "sabedoria governado pelo Mestre Elrond."
        ),
        "imagem": "assets/img/valfenda.jpg",
    },
    {
        "nome": "Gondor (Minas Tirith)",
        "slug": "gondor",
        "regiao": "Sul da Terra-média",
        "descricao": (
            "O maior reino dos Homens na Terceira Era. Guardião vigilante das "
            "fronteiras contra as forças das sombras, simbolizado pela Árvore "
            "Branca no pátio do Rei."
        ),
        "vilas_ou_capital": "Minas Tirith (originalmente Osgiliath)",
        "governo_ou_lider": "Regentes Senhores e Linhagem Real de Elessar",
        "marco_historico": "Cerco de Gondor e Batalha dos Campos do Pelennor",
        "destaque_carrossel": True,
        "legenda_carrossel": (
            "A imponente capital de Gondor, esculpida na rocha do Monte "
            "Mindolluin em sete níveis fortificados."
        ),
        "imagem": "assets/img/minas_tirith.jpg",
    },
    {
        "nome": "Rohan (Os Cavaleiros)",
        "slug": "rohan",
        "regiao": "Planícies de Calenardhon",
        "descricao": (
            "Uma terra de vastas pradarias douradas onde cavalgam os Rohirrim, "
            "mestres dos cavalos. Sua capital é Edoras, com o reluzente salão "
            "dourado de Meduseld."
        ),
        "vilas_ou_capital": "Edoras (Meduseld)",
        "governo_ou_lider": "Théoden, Filho de Thengel",
        "marco_historico": "Fosso de Helm (Hornburg)",
        "destaque_carrossel": False,
        "legenda_carrossel": None,
        "imagem": None,
    },
    {
        "nome": "Khazad-dûm (Moria)",
        "slug": "khazad-dum",
        "regiao": "Sob as Montanhas Sombrias",
        "descricao": (
            "A mais esplêndida cidade subterrânea já construída pelos anões. "
            "Famosa por suas minas do precioso minério Mithril e sua trágica "
            "queda para o flagelo do Balrog."
        ),
        "vilas_ou_capital": "Minas de Moria",
        "governo_ou_lider": "Durin, o Imortal",
        "marco_historico": "A Ponte de Khazad-dûm",
        "destaque_carrossel": False,
        "legenda_carrossel": None,
        "imagem": None,
    },
    {
        "nome": "Mordor",
        "slug": "mordor",
        "regiao": "Cercada pelas Montanhas da Sombra",
        "descricao": (
            "Terra vulcânica desolada e sombria protegida por muralhas naturais "
            "de pedra, onde o Monte da Perdição (Orodruin) queima sem cessar ao "
            "lado da torre Barad-dûr."
        ),
        "vilas_ou_capital": "Barad-dûr e Monte da Perdição (Orodruin)",
        "governo_ou_lider": "Sauron",
        "marco_historico": "O Portão Negro (Morannon)",
        "destaque_carrossel": False,
        "legenda_carrossel": None,
        "imagem": None,
    },
]


def seed_lugares():
    """Insere os 6 reinos iniciais no banco caso ainda não existam."""
    inseridos = 0

    for dados in LUGARES_INICIAIS:
        if Lugar.query.filter_by(slug=dados["slug"]).first() is None:
            db.session.add(Lugar(**dados))
            inseridos += 1

    db.session.commit()
    return inseridos
