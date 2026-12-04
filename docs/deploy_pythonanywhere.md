# Guia de Deploy no PythonAnywhere — Jornada pela Terra-média

Este guia leva a aplicação Flask do repositório até o ar no **PythonAnywhere**, partindo de uma conta nova. Os comandos do console (passos 2 a 5) e o trecho do arquivo WSGI (passo 7) foram executados em um clone limpo do repositório antes de serem documentados; os passos da aba **Web** (6, 8 e 9) seguem a interface do PythonAnywhere.

> **Convenção:** `<usuario>` é o seu nome de usuário no PythonAnywhere. Substitua-o em todos os caminhos e na URL final (`https://<usuario>.pythonanywhere.com`).
>
> **Atenção às maiúsculas:** o Linux diferencia maiúsculas de minúsculas, e a URL do site é sempre em minúsculas, mas a pasta pessoal mantém a grafia do cadastro (por exemplo, `/home/DaviMello` para o site `davimello.pythonanywhere.com`). Rode `echo ~` no console Bash e use exatamente o que ele imprimir nos caminhos.

## Visão geral

| Peça | Arquivo | Função |
| :--- | :--- | :--- |
| Ponto de entrada WSGI | `wsgi.py` | Expõe `app`, criada com `ProductionConfig` |
| Configuração | `config.py` | `ProductionConfig`: `DEBUG` desligado e **`SECRET_KEY` obrigatória** |
| Variáveis de ambiente | `.env` (não versionado) | `SECRET_KEY` e, opcionalmente, `DATABASE_URL` |
| Banco de dados | `instance/terramedia.db` | SQLite, criado pelo comando `db-create` |

---

## 1. Criar a conta e abrir um console Bash

1. Acesse [pythonanywhere.com](https://www.pythonanywhere.com/) e crie uma conta gratuita (ou entre na existente).
2. No **Dashboard**, abra um novo **Bash console**.

---

## 2. Clonar o repositório

No console Bash:

```bash
cd ~
git clone https://github.com/Mello-Davi/proj-dev-web.git
cd proj-dev-web
```

O repositório é público, então não é preciso autenticar. A branch padrão (`main`) contém a versão final.

---

## 3. Criar o ambiente virtual e instalar as dependências

Use a mesma versão do Python que será escolhida na aba **Web** (passo 6). O projeto foi desenvolvido com Python 3.13; qualquer versão 3.10 ou superior disponível na sua conta funciona.

```bash
mkvirtualenv terramedia --python=/usr/bin/python3.13
pip install -r requirements.txt
```

Se a sua conta não oferecer o Python 3.13, troque `3.13` por uma versão disponível (por exemplo `3.12`) e use a mesma na aba **Web**. O prompt do console passa a mostrar `(terramedia)` quando o ambiente está ativo. Para reativá-lo depois de abrir um console novo: `workon terramedia`.

---

## 4. Configurar as variáveis de ambiente (`.env`)

A aplicação **se recusa a iniciar em produção sem uma `SECRET_KEY` real**. Isso é proposital: uma chave previsível permitiria forjar sessões e tokens CSRF.

1. Gere uma chave aleatória e copie o resultado:

   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

2. Crie o arquivo `.env` a partir do modelo e edite-o:

   ```bash
   cp .env.example .env
   nano .env
   ```

3. Cole a chave gerada no lugar do placeholder, deixando a linha assim (com o **seu** valor):

   ```text
   SECRET_KEY=cole-aqui-a-chave-de-64-caracteres-gerada-no-passo-1
   ```

   Salve com `Ctrl+O`, `Enter` e saia com `Ctrl+X`.

4. Restrinja o acesso ao arquivo:

   ```bash
   chmod 600 .env
   ```

Observações:

- O `.env` é lido automaticamente (python-dotenv), tanto pelos comandos do console quanto pelo servidor web, independentemente da pasta em que forem executados.
- Não é necessário definir `DATABASE_URL`: sem ela, o banco fica em `instance/terramedia.db`.
- O `.env` está no `.gitignore` e nunca deve ser enviado ao GitHub.

---

## 5. Criar o banco de dados e popular os dados iniciais

Com o ambiente virtual ativo e dentro da pasta `proj-dev-web`:

```bash
flask --app wsgi db-create
flask --app wsgi seed-personagens
flask --app wsgi seed-lugares
```

Resultado esperado:

- `db-create` informa o caminho de `instance/terramedia.db`.
- `seed-personagens` informa `8 inserido(s)`.
- `seed-lugares` informa `6 inserido(s)`.

Os seeds podem ser executados novamente sem risco: não duplicam registros (da segunda vez informam `0 inserido(s)`).

---

## 6. Criar a aplicação web

1. Abra a aba **Web** e clique em **Add a new web app**.
2. Confirme o domínio (`<usuario>.pythonanywhere.com`) e clique em **Next**.
3. Escolha **Manual configuration** (e **não** "Flask"), depois a **mesma versão do Python** usada no passo 3.
4. Na página da aplicação, preencha:

   | Campo | Valor |
   | :--- | :--- |
   | **Source code** | `/home/<usuario>/proj-dev-web` |
   | **Working directory** | `/home/<usuario>/proj-dev-web` |
   | **Virtualenv** | `/home/<usuario>/.virtualenvs/terramedia` |

---

## 7. Editar o arquivo WSGI

Na aba **Web**, seção **Code**, clique no link do **WSGI configuration file** (algo como `/var/www/<usuario>_pythonanywhere_com_wsgi.py`). **Apague todo o conteúdo** e substitua por:

```python
import sys

caminho = "/home/<usuario>/proj-dev-web"
if caminho not in sys.path:
    sys.path.insert(0, caminho)

from wsgi import app as application  # noqa: E402
```

Salve (**Save**). O PythonAnywhere procura uma variável chamada `application`; o `from wsgi import app as application` liga o objeto `app` do `wsgi.py` do projeto a esse nome.

---

## 8. Mapear os arquivos estáticos

Na aba **Web**, seção **Static files**, clique em **Enter URL** e adicione:

| URL | Directory |
| :--- | :--- |
| `/static/` | `/home/<usuario>/proj-dev-web/app/static` |

Assim o PythonAnywhere serve CSS, JavaScript e imagens diretamente, sem passar pelo Flask.

Recomendado: ative **Force HTTPS** na seção **Security**.

---

## 9. Recarregar e testar

1. Na aba **Web**, clique no botão verde **Reload `<usuario>.pythonanywhere.com`**.
2. Abra `https://<usuario>.pythonanywhere.com` e confira cada página:

   | Página | Caminho | O que verificar |
   | :--- | :--- | :--- |
   | Início | `/` | Cards de estatísticas mostram **8** personagens e **6** lugares |
   | Personagens | `/personagens` | 8 cards; busca e filtros funcionam; modais abrem |
   | Lugares | `/lugares` | Carrossel com 3 destaques e 6 reinos; `/lugares/valfenda` abre os detalhes |
   | Quiz | `/quiz` | Enviar o quiz redireciona ao resultado |
   | Ranking | `/ranking` | A tentativa enviada aparece na lista |
   | Contato | `/contato` | Enviar o formulário exibe a mensagem de sucesso |

3. Atualize o link de produção no `README.md` com a URL real.

---

## 10. Atualizar a aplicação depois do deploy

Quando houver novas alterações no GitHub, no console Bash:

```bash
cd ~/proj-dev-web
workon terramedia
git pull
pip install -r requirements.txt
```

Se houver novos models ou tabelas, execute também `flask --app wsgi db-create` (cria apenas as tabelas que faltam, sem apagar dados). Por fim, clique em **Reload** na aba **Web**.

**Backup do banco:** copie o arquivo `instance/terramedia.db` (por exemplo, com `cp instance/terramedia.db ~/terramedia-backup.db`) antes de atualizações maiores.

---

## Solução de problemas

Em qualquer erro, comece pelo **Error log** (link na aba **Web**, seção **Log files**): as mensagens da aplicação e os rastros de exceção aparecem ali.

| Sintoma | Causa provável | Solução |
| :--- | :--- | :--- |
| Página "Something went wrong" | Erro ao iniciar a aplicação | Leia o **Error log** |
| `RuntimeError: SECRET_KEY não definida ou insegura` | `.env` ausente, sem a chave ou ainda com o valor de exemplo | Refaça o passo 4 e clique em **Reload** |
| `ModuleNotFoundError: No module named 'wsgi'` | O `caminho` do arquivo WSGI não aponta para a pasta do projeto (usuário com maiúsculas trocadas, `<usuario>` literal ou nome de pasta diferente) | Rode `echo ~` e `ls ~/proj-dev-web/wsgi.py` e corrija o `caminho` (passo 7) |
| `ModuleNotFoundError` (outro módulo) | Virtualenv não configurado na aba **Web**, ou dependências não instaladas | Confira o campo **Virtualenv** (passo 6) e rode `pip install -r requirements.txt` com o ambiente ativo |
| `no such table` | Banco não criado | Execute o passo 5 |
| Página sem estilo e sem imagens | Mapeamento de estáticos ausente | Refaça o passo 8 |
| Estatísticas da home zeradas | Seeds não executados | Execute `seed-personagens` e `seed-lugares` (passo 5) |
| Alterações do GitHub não aparecem | Falta recarregar | Faça `git pull` e clique em **Reload** |
