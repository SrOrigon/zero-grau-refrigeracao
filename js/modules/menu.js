// menu.js – controla menu móvel e botões de contato
export function initMobileMenu() {
  const menuToggle = document.getElementById('menu-toggle-new'); // Alterado para o ID correto no index.html
  const navMenu = document.getElementById('main-navbar-menu'); // Alterado para o ID correto no index.html
  if (!menuToggle || !navMenu) return;

  let isMenuOpen = false;

  // Garante que os botões de contato móveis são adicionados uma única vez
  addMobileContactButtons();

  menuToggle.addEventListener('click', (e) => {
    e.preventDefault();
    e.stopPropagation();
    isMenuOpen = !isMenuOpen;
    isMenuOpen ? openMenu() : closeMenu();
  });

  function openMenu() {
    menuToggle.classList.add('active');
    navMenu.classList.add('active');
    menuToggle.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden'; // Impede o scroll do body
    document.body.classList.add('menu-open'); // Adiciona classe para controle adicional
    setTimeout(() => navMenu.classList.add('menu-animations-active'), 100);
  }

  function closeMenu() {
    isMenuOpen = false;
    menuToggle.classList.remove('active');
    navMenu.classList.remove('active', 'menu-animations-active');
    menuToggle.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = ''; // Restaura o scroll do body
    document.body.classList.remove('menu-open'); // Remove a classe de controle
  }

  navMenu.querySelectorAll('.nav-link-new').forEach((link) => {
    link.addEventListener('click', (e) => {
      const href = link.getAttribute('href');
      if (href && href.startsWith('#')) {
        e.preventDefault();
        const target = document.querySelector(href);
        if (target) {
          closeMenu();
          setTimeout(() => {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
          }, 400);
        }
      } else if (isMenuOpen) {
        closeMenu();
      }
    });
  });

  document.addEventListener('click', (e) => {
    if (isMenuOpen && !navMenu.contains(e.target) && !menuToggle.contains(e.target)) {
      closeMenu();
    }
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && isMenuOpen) closeMenu();
  });

  window.addEventListener('resize', () => {
    if (window.innerWidth >= 992 && isMenuOpen) closeMenu();
  });

  function addMobileContactButtons() {
    // Verificar se já existe para evitar duplicação
    if (navMenu.querySelector('.mobile-contact-buttons')) return;

    const div = document.createElement('div');
    div.className = 'mobile-contact-buttons';
    div.innerHTML = `
        <a href="tel:+5543991869631" class="mobile-btn-call" aria-label="Ligar para (43) 99186-9631">
            <i class="fas fa-phone" aria-hidden="true"></i><span>(43) 99186-9631</span>
        </a>
        <a href="https://wa.me/5543991869631" target="_blank" rel="noopener" class="mobile-btn-whatsapp" aria-label="Entrar em contato via WhatsApp">
            <i class="fab fa-whatsapp" aria-hidden="true"></i><span>WhatsApp</span>
        </a>
    `;
    navMenu.appendChild(div);
  }
}