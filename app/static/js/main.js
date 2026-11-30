document.addEventListener('DOMContentLoaded', () => {
    initBackToTop();
  initFavoritesFilter();
    initCharacterFilter();
  initQuiz();
    initContactForm();
  initCurrentPageNav();
});

function initCurrentPageNav() {
  const currentPath = window.location.pathname.split('/').pop() || 'index.html';
  const navLinks = document.querySelectorAll('.navbar-nav .nav-link, .dropdown-item');

  navLinks.forEach(link => {
    const href = link.getAttribute('href');
    if (!href) return;
    const linkPath = href.split('/').pop();
    if (linkPath === currentPath || (currentPath === '' && linkPath === 'index.html')) {
      link.classList.add('active');
      const parentDropdown = link.closest('.dropdown');
      if (parentDropdown) {
        const toggle = parentDropdown.querySelector('.dropdown-toggle');
        if (toggle) toggle.classList.add('active');
      }
    }
  });
}

function initBackToTop() {
    const btn = document.getElementById('btn-back-to-top');
  if (!btn) return;

  window.addEventListener('scroll', () => {
      if (window.scrollY > 300) {
        btn.style.display = 'block';
    } else {
        btn.style.display = 'none';
    }
  });

    btn.addEventListener('click', () => {
      window.scrollTo({
        top: 0,
          behavior: 'smooth'
      });
    });
}

function initFavoritesFilter() {
  const searchInput = document.getElementById('search-favorites');
    const tableBody = document.querySelector('#tabela-favoritos tbody');

  if (!searchInput || !tableBody) return;

    searchInput.addEventListener('input', (e) => {
      const term = e.target.value.toLowerCase().trim();
        const rows = tableBody.querySelectorAll('tr');

      rows.forEach(row => {
          const text = row.textContent.toLowerCase();
        if (text.includes(term)) {
            row.style.display = '';
        } else {
            row.style.display = 'none';
        }
      });
    });
}

function initCharacterFilter() {
    const filterBtns = document.querySelectorAll('.btn-filter-char');
  const searchInput = document.getElementById('search-character');
    const charCards = document.querySelectorAll('.char-card-item');

  if (!charCards.length) return;

  let activeFilter = 'todos';
    let searchTerm = '';

  function applyFilters() {
      let visibleCount = 0;

    charCards.forEach(card => {
        const category = card.getAttribute('data-category') || '';
      const name = (card.getAttribute('data-name') || '').toLowerCase();
      const categoriesList = category.trim().split(/\s+/);
      const matchCategory = (activeFilter === 'todos' || categoriesList.includes(activeFilter));
      const text = card.textContent.toLowerCase();
      const matchSearch = (name.includes(searchTerm) || text.includes(searchTerm));

      if (matchCategory && matchSearch) {
          card.style.display = '';
        visibleCount++;
      } else {
          card.style.display = 'none';
      }
    });

    const noResultMsg = document.getElementById('no-characters-found');
      if (noResultMsg) {
        noResultMsg.style.display = visibleCount === 0 ? 'block' : 'none';
      }
  }

  filterBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        filterBtns.forEach(b => b.classList.remove('active', 'btn-dark'));
          filterBtns.forEach(b => b.classList.add('btn-outline-dark'));
        
        btn.classList.add('active', 'btn-dark');
          btn.classList.remove('btn-outline-dark');

        activeFilter = btn.getAttribute('data-filter') || 'todos';
          applyFilters();
      });
  });

  if (searchInput) {
      searchInput.addEventListener('input', (e) => {
        searchTerm = e.target.value.toLowerCase().trim();
          applyFilters();
      });
  }
}

function initQuiz() {
  const quizForm = document.getElementById('lotr-quiz-form');
    if (!quizForm) return;

  const correctAnswers = {
      q1: 'frodo',
      q2: 'valfenda',
      q3: 'mithrandir',
      q4: '9',
      q5: 'gollum'
  };

  const explanations = {
      q1: 'Frodo Bolseiro foi o Portador do Anel incumbido da missão de destruí-lo no Monte da Perdição.',
      q2: 'Valfenda (Imladris), governada pelo Mestre Elrond, foi o local sagrado onde a Sociedade foi formada.',
      q3: 'Mithrandir é o nome de Gandalf na língua dos elfos (Sindarin), significando "O Peregrino Cinzento".',
      q4: 'A Sociedade era formada por exatamente 9 companheiros, para rivalizar com os 9 Nazgûl.',
      q5: 'Sméagol era o nome original da criatura antes de ser corrompida pela obsessão com o Um Anel.'
  };

  quizForm.addEventListener('submit', (e) => {
      e.preventDefault();

    let score = 0;
      let total = Object.keys(correctAnswers).length;
    let unanswered = false;

    for (let q in correctAnswers) {
        const selected = quizForm.querySelector(`input[name="${q}"]:checked`);
      const feedbackContainer = document.getElementById(`feedback-${q}`);

      if (!selected) {
          unanswered = true;
          continue;
      }

      const isCorrect = (selected.value === correctAnswers[q]);
        if (isCorrect) {
          score++;
          if (feedbackContainer) {
              feedbackContainer.className = 'alert alert-success mt-2 py-2 small';
            feedbackContainer.innerHTML = `<strong>Correto!</strong> ${explanations[q]}`;
              feedbackContainer.style.display = 'block';
          }
        } else {
          if (feedbackContainer) {
              feedbackContainer.className = 'alert alert-danger mt-2 py-2 small';
            feedbackContainer.innerHTML = `<strong>Incorreto.</strong> ${explanations[q]}`;
              feedbackContainer.style.display = 'block';
          }
        }
    }

    if (unanswered) {
        alert('Por favor, responda todas as perguntas do teste antes de enviar!');
      return;
    }

    const resultContainer = document.getElementById('quiz-result');
      const scoreDisplay = document.getElementById('quiz-score');
    const badgeDisplay = document.getElementById('quiz-badge');

    if (resultContainer && scoreDisplay) {
        scoreDisplay.textContent = `Você acertou ${score} de ${total} perguntas (${Math.round((score/total)*100)}%)!`;

      let badgeHtml = '';
        if (score === 5) {
          badgeHtml = '<span class="badge bg-warning text-dark p-2 fs-6">🏆 Título Honorário: Mago Branco dos Povos Livres</span>';
      } else if (score >= 3) {
          badgeHtml = '<span class="badge bg-success p-2 fs-6">🏹 Título: Guardião Vigilante de Valfenda</span>';
      } else {
          badgeHtml = '<span class="badge bg-secondary p-2 fs-6">🍺 Título: Cidadão Honrado de Beirágua (Condado)</span>';
      }

      if (badgeDisplay) badgeDisplay.innerHTML = badgeHtml;
        resultContainer.style.display = 'block';
      resultContainer.scrollIntoView({ behavior: 'smooth' });
    }
  });

  const resetBtn = document.getElementById('btn-reset-quiz');
    if (resetBtn) {
      resetBtn.addEventListener('click', () => {
          quizForm.reset();
        const resultContainer = document.getElementById('quiz-result');
          if (resultContainer) resultContainer.style.display = 'none';

        document.querySelectorAll('[id^="feedback-q"]').forEach(el => {
            el.style.display = 'none';
        });
          window.scrollTo({ top: 0, behavior: 'smooth' });
      });
    }
}

function initContactForm() {
    const form = document.getElementById('form-contato');
  if (!form) return;

  form.addEventListener('submit', (e) => {
      e.preventDefault();
    e.stopPropagation();

    if (!form.checkValidity()) {
        form.classList.add('was-validated');
      return;
    }

    form.classList.add('was-validated');

    const alertSuccess = document.getElementById('alert-envio-sucesso');
      if (alertSuccess) {
        const nomeUsuario = document.getElementById('nome')?.value || 'Aventureiro';
        alertSuccess.innerHTML = `
            <h5 class="alert-heading"><i class="bi bi-check-circle-fill me-2"></i>Mensagem enviada com sucesso!</h5>
            <p class="mb-0">Obrigado por nos contatar, <strong>${escapeHtml(nomeUsuario)}</strong>. Responderemos em breve!</p>
        `;
        alertSuccess.style.display = 'block';
          alertSuccess.scrollIntoView({ behavior: 'smooth' });
      }

    form.reset();
      form.classList.remove('was-validated');
  });
}

function escapeHtml(text) {
  const map = {
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#039;'
  };
  return text.replace(/[&<>"']/g, m => map[m]);
}
