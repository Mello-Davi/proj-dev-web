# 🗡️ Jornada pela Terra-média | Trabalho 1 - Desenvolvimento Web

Website temático desenvolvido como atividade prática para a disciplina de **Desenvolvimento Web**. O projeto é inspirado no universo de *O Senhor dos Anéis* (J.R.R. Tolkien).

---

## 👥 Integrantes do Grupo (5 alunos)
- Davi Rodrigues de Mello
- Filype Abreu da Costa
- Gabriel do Camara Castilho Alvares
- João Marcello da Costa
- Gustavo Marques Mendonca Lira

---

## 📋 Requisitos Atendidos (Trabalho 1)

| Requisito do Enunciado | Como foi Implementado |
| :--- | :--- |
| **Apenas HTML, CSS, JS e Bootstrap** | Utilizados exclusivamente **HTML5**, **CSS3**, **JavaScript (ES6+)** e **Bootstrap 5.3.3** (com Bootstrap Icons). |
| **Ao menos 3 páginas além da `index.html`** | Criadas **4 páginas adicionais** completas:<br>1. [`personagens.html`](pages/personagens.html) (Galeria de Personagens)<br>2. [`lugares.html`](pages/lugares.html) (Reinos e Geografia)<br>3. [`quiz.html`](pages/quiz.html) (Quiz Interativo & Curiosidades)<br>4. [`contato.html`](pages/contato.html) (Formulário & Recrutamento) |
| **Menu do tipo "drop-down"** | Menu suspenso **"Explorar Terra-média"** na barra de navegação superior (`navbar-nav .dropdown`), funcional em todas as páginas e adaptado tanto para desktop quanto para mobile. |
| **Ser Responsivo** | Grid responsivo de 12 colunas do Bootstrap (`col-12 col-md-6 col-lg-4`), menu hambúrguer colapsável (`navbar-toggler`), carrossel adaptável e media queries personalizadas em `css/style.css`. |

---

## 📁 Estrutura de Arquivos

```text
pro-dev-web/
├── index.html            # Página inicial (ponto de entrada)
├── pages/
│   ├── personagens.html  # Galeria de Personagens com modais, filtros e busca
│   ├── lugares.html      # Reinos e Geografia: carrossel, cards e acordeom histórico
│   ├── quiz.html         # Quiz interativo e curiosidades da obra
│   └── contato.html      # Formulário de contato validado e apresentação da equipe
├── css/
│   └── style.css         # Folha de estilos personalizada com paleta temática
├── js/
│   └── main.js           # Lógica JavaScript (filtros, busca, quiz, validação e navegação)
├── assets/
│   └── img/              # Imagens dos heróis, vilões e paisagens da Terra-média
└── README.md             # Documentação do projeto
```

---

## 🌐 Como Executar o Projeto

Abra diretamente o arquivo [`index.html`](index.html) em qualquer navegador ou execute um servidor local:
```bash
python3 -m http.server 8000
```
E acesse no navegador: `http://localhost:8000`
