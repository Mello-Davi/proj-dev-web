# 🗡️ Jornada pela Terra-média — Desenvolvimento Web (UFF)

Aplicação web desenvolvida em Flask para a disciplina de **Desenvolvimento Web**, inspirada no universo de *O Senhor dos Anéis* (J.R.R. Tolkien).

- **Grupo:** Jornada pela Terra-média
- **Disciplina:** Desenvolvimento Web (UFF)
- **Produção (PythonAnywhere):** [https://<usuario>.pythonanywhere.com](https://<usuario>.pythonanywhere.com)
- **Guia de Deploy:** [docs/deploy_pythonanywhere.md](docs/deploy_pythonanywhere.md)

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

## 📁 Organização de Diretórios e Arquivos

```text
proj-dev-web/
├── app/
│   ├── __init__.py               # Application factory create_app(config_class), extensões e registro de blueprints/rotas
│   ├── models.py                 # Modelos ORM (SQLAlchemy): Personagem, Lugar, ResultadoQuiz, Mensagem e demais entidades
│   ├── static/                   # Arquivos estáticos (CSS, JavaScript e imagens)
│   └── templates/                # Templates HTML (Jinja2) das páginas, modais e formulários
├── docs/
│   └── deploy_pythonanywhere.md  # Guia passo a passo para hospedagem e configuração em produção no PythonAnywhere
├── tests/
│   └── test_contato.py           # Testes automatizados de validação e persistência do módulo de contato
├── config.py                     # Classes de configuração da aplicação (ex.: DevelopmentConfig, TestingConfig, ProductionConfig)
├── requirements.txt              # Dependências Python do projeto
├── run.py                        # Ponto de entrada para execução local em desenvolvimento
├── wsgi.py                       # Ponto de entrada WSGI para produção (instancia app com ProductionConfig)
└── README.md                     # Documentação central do projeto