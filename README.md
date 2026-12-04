# 🗡️ Jornada pela Terra-média — Desenvolvimento Web (UFF)

Aplicação web desenvolvida em Flask para a disciplina de **Desenvolvimento Web**, inspirada no universo de *O Senhor dos Anéis* (J.R.R. Tolkien). O Trabalho 1 era um site estático (HTML, CSS, JavaScript e Bootstrap); o Trabalho 2 o transformou em uma aplicação com backend, banco de dados, formulários validados, ranking e testes automatizados.

---

## 📌 Preâmbulo

- **Grupo:** Jornada pela Terra-média
- **Disciplina:** Desenvolvimento Web (UFF)
- **Aplicação em produção (PythonAnywhere):** [https://davimello.pythonanywhere.com](https://davimello.pythonanywhere.com)
- **Repositório:** [github.com/Mello-Davi/proj-dev-web](https://github.com/Mello-Davi/proj-dev-web)
- **Guia de Deploy:** [docs/deploy_pythonanywhere.md](docs/deploy_pythonanywhere.md)

Este documento contém:

1. [Integrantes e papéis](#-integrantes-e-papéis) e a [divisão das tarefas de implementação](#️-divisão-das-tarefas-de-implementação);
2. A [organização de diretórios e arquivos](#-organização-de-diretórios-e-arquivos) da aplicação;
3. O [guia do usuário](#-guia-do-usuário);
4. Instruções para [executar localmente](#-como-executar-localmente), [rodar os testes](#-executando-os-testes) e fazer o [deploy](#️-deploy-em-produção).

---

## 👥 Integrantes e Papéis

| Integrante | GitHub | Papel / Responsabilidade Principal |
| :--- | :--- | :--- |
| Davi Rodrigues de Mello | `@Mello-Davi` | Arquitetura inicial Flask, *Application Factory*, SQLAlchemy/SQLite, *logging*, migração de templates/estáticos, rota inicial e estatísticas (`M1`) |
| Gabriel do Camara Castilho Alvares | `@gabriel-camara-dev` | Módulo de personagens (`Personagem`, *seed*, *Blueprint*/rotas, busca/filtros, *cards*/modais Jinja2 e testes automatizados) |
| Gustavo Marques Mendonca Lira | `@GustaLira` | Módulo de lugares (`Lugar`, *seed*, *Blueprint*/rotas, carrossel/reinos Jinja2, detalhe com *slug* e `404` e testes automatizados) |
| Filype Abreu da Costa | `@zfrekey` | Módulo de quiz e *ranking* (`ResultadoQuiz`, `QuizForm`, correção/persistência, resultado, *ranking* e testes automatizados) |
| João Marcello da Costa | `@JoaoMarcelloCosta2000` | Módulo de contato (`Mensagem`, `ContatoForm`, processamento/persistência, refatoração Jinja2 e testes) e entrega `M4` (`wsgi.py`, guia de *deploy* e `README.md`) |

---

## 🛠️ Divisão das Tarefas de Implementação

- **Davi Rodrigues de Mello (`@Mello-Davi`)**
  - `#1` — Configuração da estrutura de diretórios e *Application Factory* do Flask.
  - `#2` — Configuração do SQLAlchemy, SQLite e variáveis de ambiente.
  - `#3` — Configuração do sistema de *logging* centralizado e ambiente de testes.
  - `#4` — Migração de arquivos HTML e *assets* para `templates` e `static`.
  - `#5` — Implementação do *template base* Jinja2, rota inicial e estatísticas dinâmicas.
- **Gabriel do Camara Castilho Alvares (`@gabriel-camara-dev`)**
  - `#6` — Criação do *model* `Personagem` com SQLAlchemy.
  - `#7` — Criação de *seed* para popular os personagens na base de dados.
  - `#8` — Implementação do *Blueprint* e rota de listagem de personagens.
  - `#9` — Implementação de busca textual e filtros de categoria no *backend*.
  - `#10` — Renderização dinâmica de *cards* e modais de detalhes com Jinja2.
  - `#11` — Implementação de testes automatizados para o módulo de personagens.
- **Gustavo Marques Mendonca Lira (`@GustaLira`)**
  - `#12` — Criação do *model* `Lugar` com SQLAlchemy.
  - `#14` — Criação de *seed* para popular os reinos e lugares na base de dados.
  - `#16` — Implementação do *Blueprint* e rota principal de listagem de lugares.
  - `#18` — Renderização dinâmica do carrossel e *cards* de reinos com Jinja2.
  - `#20` — Implementação de rota e página de detalhes do lugar com *slug* e `404`.
  - `#22` — Implementação de testes automatizados para o módulo de lugares.
- **Filype Abreu da Costa (`@zfrekey`)**
  - `#24` — Criação do *model* `ResultadoQuiz` com SQLAlchemy.
  - `#25` — Implementação do `QuizForm` com Flask-WTF e validações.
  - `#26` — Implementação da correção do quiz no *backend* e persistência.
  - `#27` — Implementação da página dinâmica de resultado do quiz.
  - `#28` — Implementação de rota e página de *ranking* com melhores pontuações.
  - `#29` — Implementação de testes automatizados para o módulo de quiz e *ranking*.
- **João Marcello da Costa (`@JoaoMarcelloCosta2000`)**
  - `#30` — Criação do *model* `Mensagem` com SQLAlchemy.
  - `#31` — Implementação do `ContatoForm` com Flask-WTF e validações.
  - `#32` — Implementação do processamento de contato, persistência e *flash messages*.
  - `#33` — Refatoração da renderização do formulário dinâmico com Jinja2 e remoção de JS legado.
  - `#34` — Implementação de testes automatizados para o módulo de contato.
  - `#35` — Configuração de `wsgi.py` e documentação de *deploy* no PythonAnywhere.
  - `#36` — Atualização do `README.md` completo com requisitos obrigatórios.

---

## 🧰 Tecnologias

| Camada | Tecnologia |
| :--- | :--- |
| Backend | Python 3.10+ (desenvolvido com 3.13), Flask 3 com *Application Factory* e *Blueprints* |
| Banco de dados | SQLite via Flask-SQLAlchemy / SQLAlchemy |
| Formulários | Flask-WTF / WTForms (validação no servidor e proteção CSRF), `email-validator` |
| Templates | Jinja2 (herança com `base.html`) |
| Frontend | HTML5, CSS3, JavaScript e Bootstrap 5.3 (com Bootstrap Icons) |
| Configuração | python-dotenv (arquivo `.env`) |
| Testes | pytest |
| Hospedagem | PythonAnywhere |

---

## 📁 Organização de Diretórios e Arquivos

```text
proj-dev-web/
├── app/                              # Pacote da aplicação Flask
│   ├── __init__.py                   # Application Factory create_app(config_class): logging, validação da SECRET_KEY,
│   │                                 #   extensões, comandos CLI e registro dos blueprints
│   ├── extensions.py                 # Instância compartilhada do SQLAlchemy (db)
│   ├── cli.py                        # Comandos: db-create, seed-personagens e seed-lugares
│   ├── models/                       # Modelos ORM (SQLAlchemy)
│   │   ├── __init__.py               #   Exporta os models
│   │   ├── personagem.py             #   Personagem (tabela personagens)
│   │   ├── lugar.py                  #   Lugar (tabela lugares; slug único e flag de destaque no carrossel)
│   │   ├── resultado_quiz.py         #   ResultadoQuiz (tabela resultados_quiz)
│   │   └── mensagem.py               #   Mensagem (tabela mensagens)
│   ├── forms/                        # Formulários Flask-WTF
│   │   ├── __init__.py
│   │   ├── quiz_form.py              #   QuizForm: apelido + 5 perguntas obrigatórias
│   │   └── contato_form.py           #   ContatoForm: nome, e-mail, raça, função, mensagem e termos
│   ├── routes/                       # Blueprints (rotas)
│   │   ├── __init__.py
│   │   ├── home.py                   #   GET /  (página inicial e estatísticas do banco)
│   │   ├── personagens.py            #   GET /personagens  (busca e filtro por categoria)
│   │   ├── lugares.py                #   GET /lugares  e  GET /lugares/<slug>  (404 se não existir)
│   │   ├── quiz.py                   #   GET|POST /quiz, GET /quiz/resultado/<id>, GET /ranking
│   │   └── contatos.py               #   GET|POST /contato
│   ├── templates/                    # Templates Jinja2
│   │   ├── base.html                 #   Layout base: navbar, rodapé e scripts
│   │   ├── index.html                #   Página inicial
│   │   ├── personagens.html          #   Galeria de personagens, busca, filtros e modais
│   │   ├── lugares.html              #   Carrossel, cards dos reinos e acordeom histórico
│   │   ├── lugar_detalhes.html       #   Detalhes de um reino
│   │   ├── quiz.html                 #   Formulário do quiz
│   │   ├── resultado_quiz.html       #   Desempenho e explicações de uma tentativa
│   │   ├── ranking.html              #   Melhores pontuações
│   │   └── contato.html              #   Formulário de contato
│   └── static/                       # Arquivos estáticos
│       ├── css/style.css             #   Folha de estilos com a paleta temática
│       ├── js/main.js                #   JavaScript de interface (menu, botão de voltar ao topo)
│       └── assets/img/               #   Imagens de personagens e paisagens
├── seeds/                            # Dados iniciais
│   ├── personagens.py                #   8 personagens do Trabalho 1
│   └── lugares.py                    #   6 reinos (3 em destaque no carrossel)
├── tests/                            # Testes automatizados (pytest)
│   ├── conftest.py                   #   Fixtures app, db e client (SQLite em memória)
│   ├── test_cli.py                   #   Comandos db-create, seed-personagens e seed-lugares
│   ├── test_config.py                #   Configurações por ambiente, SECRET_KEY e wsgi.py
│   ├── test_estrutura.py             #   Templates e arquivos estáticos presentes e íntegros
│   ├── test_home.py                  #   Página inicial, base.html, navegação e estatísticas
│   ├── test_logging.py               #   Formato e níveis de log
│   ├── test_isolamento.py            #   Isolamento do banco em memória entre testes
│   ├── test_personagens.py           #   Model, seed, listagem, busca e filtros
│   ├── test_lugares.py               #   Model, seed, listagem, detalhes e 404
│   ├── test_quiz.py                  #   Correção, persistência, resultado e ranking
│   ├── test_contato.py               #   Validação e persistência do contato
│   └── test_smoke.py                 #   Verificação básica das fixtures
├── docs/
│   └── deploy_pythonanywhere.md      # Guia passo a passo de deploy no PythonAnywhere
├── config.py                         # DevelopmentConfig, TestingConfig e ProductionConfig
├── run.py                            # Ponto de entrada para desenvolvimento (python run.py)
├── wsgi.py                           # Ponto de entrada WSGI para produção (ProductionConfig)
├── requirements.txt                  # Dependências Python com versões fixadas
├── pytest.ini                        # Configuração do pytest
├── .env.example                      # Modelo das variáveis de ambiente (copiar para .env)
├── .gitignore                        # Ignora venv, caches, .env, instance/ e bancos SQLite
├── index.html, pages/, css/, js/, assets/   # Site estático do Trabalho 1, mantido como referência histórica
└── README.md                         # Esta documentação
```

Durante a execução é criada a pasta `instance/` (ignorada pelo Git), onde fica o banco `terramedia.db`.

---

## 📖 Guia do Usuário

A aplicação está disponível em **[https://davimello.pythonanywhere.com](https://davimello.pythonanywhere.com)**; para rodá-la no seu computador, veja [Como Executar Localmente](#-como-executar-localmente). Não é preciso criar conta nem fazer login.

A barra de navegação, presente em todas as páginas, dá acesso a **Início**, ao menu **Explorar Terra-média** (Personagens, Reinos & Lugares e Quiz & Curiosidades) e ao **Ranking**. O rodapé leva ao formulário de contato.

### 🏠 Início (`/`)
Apresenta o projeto, três cartões com estatísticas atualizadas a partir do banco (**personagens cadastrados**, **lugares cadastrados** e **tentativas de quiz**) e atalhos para as demais páginas.

### 🧙 Personagens (`/personagens`)
1. A galeria mostra os 8 personagens da Terra-média.
2. Use os botões **Todos**, **Sociedade do Anel**, **Magos (Istari)**, **Elfos** e **Antagonistas** para filtrar por categoria.
3. Digite no campo de busca (nome, apelido ou arma, por exemplo *Gandalf* ou *Andúril*) e clique em **Buscar**. Busca e filtro funcionam juntos.
4. Clique em **Ver Detalhes & Citação** para abrir o modal com a ficha completa e a citação do personagem.

### 🏰 Reinos e Lugares (`/lugares`)
1. O carrossel apresenta as paisagens emblemáticas (3 destaques).
2. Os cartões mostram os 6 grandes reinos; clique em **Ver Detalhes** para abrir a página do reino (por exemplo `/lugares/valfenda`), com botão para voltar à lista.
3. Um endereço de reino que não existe exibe a página de erro 404.
4. No fim da página, o acordeom reúne fatos históricos: clique em um tópico para expandi-lo.

### ❓ Quiz (`/quiz`)
1. Informe seu **nome ou apelido** (2 a 50 caracteres) e responda às **5 perguntas**; todas são obrigatórias.
2. Clique em **Finalizar Quiz e Calcular Pontos**. A correção é feita no servidor, e o resultado é salvo.
3. Você é levado à página de resultado, com pontuação, percentual, o título honorário e a explicação de cada resposta. Recarregar essa página não reenvia o quiz.

| Acertos | Título honorário |
| :--- | :--- |
| 5 | Mago Branco dos Povos Livres |
| 3 ou 4 | Guardião Vigilante de Valfenda |
| 0 a 2 | Cidadão Honrado de Beirágua |

### 🏆 Ranking (`/ranking`)
Lista as 50 melhores pontuações, da maior para a menor (em caso de empate, vence quem enviou primeiro). Cada novo quiz enviado aparece automaticamente.

### ✉️ Contato (`/contato`)
1. Preencha **nome**, **e-mail**, **raça**, **função** e **mensagem** (mínimo de 10 caracteres) e marque **Aceito os termos do juramento**.
2. Clique em **Enviar Mensagem**. Campos inválidos recebem a mensagem de erro logo abaixo; se estiver tudo certo, a mensagem é gravada e uma confirmação verde é exibida.

---

## 🚀 Como Executar Localmente

Pré-requisitos: **Python 3.10 ou superior** e **Git**.

```bash
# 1. Clonar o repositório e entrar na pasta
git clone https://github.com/Mello-Davi/proj-dev-web.git
cd proj-dev-web

# 2. Criar e ativar um ambiente virtual
python3 -m venv .venv
source .venv/bin/activate          # Windows (PowerShell): .venv\Scripts\Activate.ps1

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Criar o arquivo de variáveis de ambiente
cp .env.example .env               # opcional em desenvolvimento

# 5. Criar o banco de dados e popular os dados iniciais
flask --app run db-create
flask --app run seed-personagens
flask --app run seed-lugares

# 6. Iniciar o servidor de desenvolvimento
python run.py
```

Abra [http://127.0.0.1:5000](http://127.0.0.1:5000). Os seeds podem ser repetidos sem duplicar registros.

> **macOS:** a porta 5000 costuma estar ocupada pelo *AirPlay Receiver*. Nesse caso, inicie o servidor em outra porta com `flask --app run run --port 5001` e abra `http://127.0.0.1:5001`.

**Variáveis de ambiente** (arquivo `.env`, modelo em `.env.example`):

| Variável | Obrigatória | Descrição |
| :--- | :--- | :--- |
| `SECRET_KEY` | Apenas em produção | Chave que assina sessões e tokens CSRF. Em produção a aplicação **não inicia** sem uma chave real. Para gerar: `python -c "import secrets; print(secrets.token_hex(32))"` |
| `DATABASE_URL` | Não | URI do banco. Padrão: `sqlite:///terramedia.db` (arquivo em `instance/`) |

---

## 🧪 Executando os Testes

Com o ambiente virtual ativo:

```bash
pytest                                  # suíte completa
pytest tests/test_quiz.py               # um módulo específico
pytest -v                               # saída detalhada
pytest -o log_cli=true -o log_cli_level=DEBUG tests/test_smoke.py   # exibe os logs
```

Os testes usam um banco SQLite **em memória** e uma nova aplicação por teste, portanto não alteram o seu `instance/terramedia.db`.

---

## ☁️ Deploy em Produção

A aplicação está publicada em [https://davimello.pythonanywhere.com](https://davimello.pythonanywhere.com). O deploy no PythonAnywhere está descrito, passo a passo, em [docs/deploy_pythonanywhere.md](docs/deploy_pythonanywhere.md). Em resumo: clonar o repositório, criar o ambiente virtual, instalar as dependências, criar o `.env` com uma `SECRET_KEY` real, executar `db-create` e os seeds, apontar o arquivo WSGI para `from wsgi import app as application` e mapear `/static/` para `app/static`.

---

## ✅ Requisitos do Trabalho 2 e Onde Foram Atendidos

| Requisito | Onde |
| :--- | :--- |
| Flask com *Application Factory* | `app/__init__.py` (`create_app`), `config.py` |
| Persistência com SQLAlchemy e SQLite | `app/models/`, `app/extensions.py`, comandos em `app/cli.py` |
| Formulários com Flask-WTF, validação no servidor e CSRF | `app/forms/`, `app/routes/quiz.py`, `app/routes/contatos.py` |
| Busca e filtros processados no backend | `app/routes/personagens.py` |
| Página de detalhes com *slug* e erro 404 | `app/routes/lugares.py`, `app/templates/lugar_detalhes.html` |
| Quiz com correção no servidor, resultado persistido e ranking | `app/routes/quiz.py`, `app/models/resultado_quiz.py` |
| Mensagens de contato persistidas, com *flash messages* | `app/routes/contatos.py`, `app/models/mensagem.py` |
| *Logging* com informações para depuração | `configure_logging` em `app/__init__.py`; não registra e-mail nem texto de mensagens |
| Testes automatizados | `tests/` (`pytest`) |
| Hospedagem no PythonAnywhere | `wsgi.py`, [guia de deploy](docs/deploy_pythonanywhere.md) |
| README com grupo, integrantes, divisão de tarefas, organização de diretórios e guia do usuário | Este documento |
