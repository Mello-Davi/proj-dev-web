document.addEventListener('DOMContentLoaded', () => {
    initBackToTop();
  initFavoritesFilter();
    initCharacterFilter();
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
