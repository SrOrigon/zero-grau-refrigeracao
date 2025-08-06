// menu.js – controla menu móvel e botões de contato
export function initMobileMenu() {
  const menuToggle = document.getElementById('menu-toggle');
  const navMenu = document.getElementById('nav-menu');
  if (!menuToggle || !navMenu) return;
  
  let isMenuOpen = false;
  
  // Adicionar botões de contato mobile
  addMobileContactButtons();
  
  // Toggle do menu
  menuToggle.addEventListener('click', (e) => {
    e.preventDefault();
    e.stopPropagation();
    isMenuOpen = !isMenuOpen;
    isMenuOpen ? openMenu() : closeMenu();
  });
  
  function openMenu() {
    isMenuOpen = true;
    menuToggle.classList.add('active');
    navMenu.classList.add('active');
    menuToggle.setAttribute('aria-expanded', 'true');
    menuToggle.setAttribute('aria-label', 'Fechar menu de navegação');
    document.body.style.overflow = 'hidden';
    
    // Adicionar classe para animações após um pequeno delay
    setTimeout(() => {
      navMenu.classList.add('menu-animations-active');
    }, 100);
  }
  
  function closeMenu() {
    isMenuOpen = false;
    menuToggle.classList.remove('active');
    navMenu.classList.remove('active', 'menu-animations-active');
    menuToggle.setAttribute('aria-expanded', 'false');
    menuToggle.setAttribute('aria-label', 'Abrir menu de navegação');
    document.body.style.overflow = '';
  }
  navMenu.querySelectorAll('.nav-link').forEach((link) => {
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
  // Fechar menu ao clicar fora
  document.addEventListener('click', (e) => {
    if (isMenuOpen && !navMenu.contains(e.target) && !menuToggle.contains(e.target)) {
      closeMenu();
    }
  });
  
  // Fechar menu com tecla Escape
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && isMenuOpen) {
      closeMenu();
    }
  });
  
  // Fechar menu ao redimensionar para desktop
  window.addEventListener('resize', () => {
    if (window.innerWidth >= 992 && isMenuOpen) {
      closeMenu();
    }
  });
  
  // Prevenir scroll do body quando menu estiver aberto
  navMenu.addEventListener('touchmove', (e) => {
    e.stopPropagation();
  });
  function addMobileContactButtons() {
    if (navMenu.querySelector('.mobile-contact-buttons')) return;
    const div = document.createElement('div');
    div.className = 'mobile-contact-buttons';
    div.innerHTML = `
            <a href="https://wa.me/5543991869631?text=Olá! Vim do site da Zero Grau Refrigeração. Gostaria de solicitar um orçamento." target="_blank" rel="noopener" class="mobile-btn-whatsapp" aria-label="Entrar em contato via WhatsApp">
        <i class="fab fa-whatsapp" aria-hidden="true"></i>
        <span>WhatsApp</span>
      </a>
                  <a href="tel:+5543991869631" class="mobile-btn-call" aria-label="Ligar para (43) 99186-9631">
                <i class="fas fa-phone" aria-hidden="true"></i>
                <span>(43) 99186-9631</span>
      </a>`;
    navMenu.appendChild(div);
  }
} 