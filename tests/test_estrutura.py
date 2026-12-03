"""Garante que templates e arquivos estáticos do Trabalho 1 estão em `app/`."""

import re
from pathlib import Path

import pytest

RAIZ_APP = Path(__file__).resolve().parent.parent / "app"
TEMPLATES = RAIZ_APP / "templates"
STATIC = RAIZ_APP / "static"

PAGINAS = ["index", "personagens", "lugares", "quiz", "contato"]
# Páginas que ainda são HTML completo (não estendem `base.html`).
PAGINAS_HTML_COMPLETO = ["base"]
IMAGENS = [
    "aragorn", "condado", "frodo", "galadriel", "gandalf", "legolas",
    "minas_tirith", "samwise", "saruman", "sauron", "valfenda",
]  # fmt: skip


@pytest.mark.parametrize("pagina", PAGINAS)
def test_template_existe(pagina):
    assert (TEMPLATES / f"{pagina}.html").is_file()


@pytest.mark.parametrize("pagina", PAGINAS_HTML_COMPLETO)
def test_template_e_html_completo(pagina):
    conteudo = (TEMPLATES / f"{pagina}.html").read_text(encoding="utf-8")

    assert conteudo.lstrip().lower().startswith("<!doctype html>")
    assert "</html>" in conteudo


@pytest.mark.parametrize("pagina", ["index", "lugares", "personagens", "contato", "quiz"])
def test_paginas_migradas_estendem_o_template_base(pagina):
    conteudo = (TEMPLATES / f"{pagina}.html").read_text(encoding="utf-8")

    # Aceita aspas simples ou duplas: {% extends 'base.html' %} / "base.html".
    assert re.match(r"""\{%\s*extends\s+['"]base\.html['"]\s*%\}""", conteudo.lstrip())


@pytest.mark.parametrize("caminho", ["css/style.css", "js/main.js"])
def test_css_e_js_existem_e_nao_estao_vazios(caminho):
    arquivo = STATIC / caminho

    assert arquivo.is_file()
    assert arquivo.stat().st_size > 0


@pytest.mark.parametrize("imagem", IMAGENS)
def test_imagem_existe_e_e_um_jpeg_valido(imagem):
    arquivo = STATIC / "assets" / "img" / f"{imagem}.jpg"

    assert arquivo.is_file()
    dados = arquivo.read_bytes()
    # Um JPEG íntegro começa com FF D8 e termina com FF D9.
    assert dados[:2] == b"\xff\xd8"
    assert dados[-2:] == b"\xff\xd9"


def test_nao_ha_arquivos_extras_nas_imagens():
    encontradas = sorted(p.stem for p in (STATIC / "assets" / "img").iterdir())

    assert encontradas == sorted(IMAGENS)


@pytest.mark.parametrize(
    "url, tipo",
    [
        ("/static/css/style.css", "text/css"),
        ("/static/js/main.js", "javascript"),
        ("/static/assets/img/frodo.jpg", "image/jpeg"),
    ],
)
def test_flask_serve_os_arquivos_estaticos(client, url, tipo):
    resposta = client.get(url)

    assert resposta.status_code == 200
    assert tipo in resposta.content_type
    resposta.close()
