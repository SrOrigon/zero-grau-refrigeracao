// ============================================================================
// PRECISTEMP - JavaScript Consolidado
// Todas as funcionalidades em um único arquivo
// ============================================================================

// ============================================================================
// MENU MOBILE
// ============================================================================
function initMobileMenu() {
  const menuToggle = document.getElementById('menu-toggle');
  const navMenu = document.getElementById('nav-menu');
  if (!menuToggle || !navMenu) return;
  
  let isMenuOpen = false;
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
    document.body.style.overflow = 'hidden';
    setTimeout(() => navMenu.classList.add('menu-animations-active'), 100);
  }
  
  function closeMenu() {
    isMenuOpen = false;
    menuToggle.classList.remove('active');
    navMenu.classList.remove('active');
    menuToggle.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
    navMenu.classList.remove('menu-animations-active');
  }
  
  // Fechar menu ao clicar em link
  navMenu.addEventListener('click', (e) => {
    if (e.target.classList.contains('nav-link')) {
      closeMenu();
    }
  });
  
  // Fechar menu ao clicar fora
  document.addEventListener('click', (e) => {
    if (isMenuOpen && !navMenu.contains(e.target) && !menuToggle.contains(e.target)) {
      closeMenu();
    }
  });
  
  // Fechar menu com ESC
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && isMenuOpen) {
      closeMenu();
    }
  });
}

function addMobileContactButtons() {
  const navMenu = document.getElementById('nav-menu');
  if (!navMenu || navMenu.querySelector('.mobile-contact-buttons')) return;
  
  const contactButtons = document.createElement('div');
  contactButtons.className = 'mobile-contact-buttons';
  contactButtons.innerHTML = `
    <div class="contact-section">
              <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20solicitar%20um%20orçamento." target="_blank" rel="noopener" class="btn-call" aria-label="Contato via WhatsApp">
            <i class="fab fa-whatsapp" aria-hidden="true"></i>
            WhatsApp
        </a>
        <a href="tel:+5543991869631" class="phone-number" aria-label="Ligar para (43) 99186-9631">
            <i class="fas fa-phone" aria-hidden="true"></i>
            (43) 99186-9631
      </a>
    </div>
  `;
  navMenu.appendChild(contactButtons);
}

// ============================================================================
// FAQ (PERGUNTAS FREQUENTES)
// ============================================================================
function initFAQ() {
  const faqItems = document.querySelectorAll('.faq-item');
  
  faqItems.forEach(item => {
    const question = item.querySelector('.faq-question');
    if (question) {
      question.addEventListener('click', () => {
        const isActive = item.classList.contains('active');
        
        // Fechar todos os outros itens
        faqItems.forEach(otherItem => {
          otherItem.classList.remove('active');
        });
        
        // Abrir o item clicado se não estava ativo
        if (!isActive) {
          item.classList.add('active');
        }
      });
    }
  });
}

// ============================================================================
// SCROLL FUNCTIONS
// ============================================================================
function initSmoothScroll() {
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
      e.preventDefault();
      const target = document.querySelector(this.getAttribute('href'));
      if (target) {
        target.scrollIntoView({ 
          behavior: 'smooth', 
          block: 'start' 
        });
      }
    });
  });
}

function initActiveNavigation() {
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-link');
  
  function updateActiveNav() {
    let current = '';
    sections.forEach(section => {
      const sectionTop = section.offsetTop;
      const sectionHeight = section.clientHeight;
      if (scrollY >= sectionTop - 200) {
        current = section.getAttribute('id');
      }
    });
    
    navLinks.forEach(link => {
      link.classList.remove('active');
      if (link.getAttribute('href') === `#${current}`) {
        link.classList.add('active');
      }
    });
  }
  
  window.addEventListener('scroll', updateActiveNav);
}

function initTopBarScroll() {
  const topBar = document.querySelector('.top-bar');
  const header = document.querySelector('.header');
  if (!topBar || !header) return;
  
  let ticking = false;
  
  window.addEventListener('scroll', () => {
    if (!ticking) {
      requestAnimationFrame(() => {
        const y = window.scrollY;
        if (y > 100) {
          topBar.style.transform = 'translateY(-100%)';
          header.style.transform = 'translateY(-40px)';
          header.style.top = '0';
        } else {
          topBar.style.transform = 'translateY(0)';
          header.style.transform = 'translateY(0)';
          header.style.top = '40px';
        }
        ticking = false;
      });
      ticking = true;
    }
  }, { passive: true });
}

function initScrollEffects() {
  const elements = document.querySelectorAll('.fade-in, .slide-up');
  
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
      }
    });
  }, { threshold: 0.1 });
  
  elements.forEach(el => observer.observe(el));
}

// ============================================================================
// FORMULÁRIO DE CONTATO
// ============================================================================
function initContactForm() {
  const form = document.getElementById('contact-form');
  if (!form) return;
  
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    
    // Simular envio
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn.textContent;
    
    submitBtn.textContent = 'Enviando...';
    submitBtn.disabled = true;
    
    setTimeout(() => {
      alert('Mensagem enviada com sucesso! Entraremos em contato em breve.');
      form.reset();
      submitBtn.textContent = originalText;
      submitBtn.disabled = false;
    }, 1500);
  });
}

// ============================================================================
// TOGGLE DE SERVIÇOS
// ============================================================================
function initServicesToggle() {
  const toggleBtn = document.getElementById('toggle-services');
  const hiddenServices = document.querySelectorAll('.service-card.hidden');
  
  if (toggleBtn && hiddenServices.length > 0) {
    toggleBtn.addEventListener('click', () => {
      hiddenServices.forEach(service => {
        service.classList.toggle('hidden');
      });
      
      const isShowing = !hiddenServices[0].classList.contains('hidden');
      toggleBtn.textContent = isShowing ? 'Ver Menos Serviços' : 'Ver Mais Serviços';
    });
  }
}

// ============================================================================
// ANIMAÇÃO DE CONTADORES
// ============================================================================
function initCounterAnimation() {
  const counters = document.querySelectorAll('[data-count]');
  
  const animateCounter = (counter) => {
    const target = parseInt(counter.getAttribute('data-count'));
    const increment = target / 100;
    let current = 0;
    
    const timer = setInterval(() => {
      current += increment;
      if (current >= target) {
        counter.textContent = target;
        clearInterval(timer);
      } else {
        counter.textContent = Math.floor(current);
      }
    }, 20);
  };
  
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        animateCounter(entry.target);
        observer.unobserve(entry.target);
      }
    });
  });
  
  counters.forEach(counter => observer.observe(counter));
}

// ============================================================================
// PRELOADER
// ============================================================================
function initPreloader() {
  window.addEventListener('load', () => {
    const preloader = document.getElementById('preloader');
    if (preloader) {
      preloader.style.opacity = '0';
      preloader.style.visibility = 'hidden';
      document.body.classList.remove('loading');
    }
  });
}

// ============================================================================
// INICIALIZAÇÃO PRINCIPAL
// ============================================================================
document.addEventListener('DOMContentLoaded', () => {
  // Inicializar todas as funcionalidades
  initMobileMenu();
  initFAQ();
  initContactForm();
  initSmoothScroll();
  initActiveNavigation();
  initTopBarScroll();
  initServicesToggle();
  initCounterAnimation();
  initScrollEffects();
});

// Inicializar preloader
initPreloader();

// ============================================================================
// UTILITIES & HELPERS
// ============================================================================

// Debounce function para otimizar eventos de scroll
function debounce(func, wait) {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
}

// Throttle function para scroll events
function throttle(func, limit) {
  let inThrottle;
  return function() {
    const args = arguments;
    const context = this;
    if (!inThrottle) {
      func.apply(context, args);
      inThrottle = true;
      setTimeout(() => inThrottle = false, limit);
    }
  }
}

// Verificar se elemento está visível na viewport
function isElementInViewport(el) {
  const rect = el.getBoundingClientRect();
  return (
    rect.top >= 0 &&
    rect.left >= 0 &&
    rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
    rect.right <= (window.innerWidth || document.documentElement.clientWidth)
  );
}

// Lazy loading manual para imagens (backup)
function initLazyLoading() {
  const images = document.querySelectorAll('img[data-src]');
  
  const imageObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const img = entry.target;
        img.src = img.dataset.src;
        img.classList.remove('lazy');
        imageObserver.unobserve(img);
      }
    });
  });
  
  images.forEach(img => imageObserver.observe(img));
}

// Console log para debug (apenas em desenvolvimento)
if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
  console.log('🚀 Precistemp - Site carregado com sucesso!');
  console.log('📱 Funcionalidades ativas: Menu Mobile, FAQ, Scroll Suave, Animações');
} 