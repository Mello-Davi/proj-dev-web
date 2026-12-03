document.addEventListener('DOMContentLoaded', () => {
    initBackToTop();
  initFavoritesFilter();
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

