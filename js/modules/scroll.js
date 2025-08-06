// scroll.js – controla smooth scroll, navegação ativa e efeitos de scroll
export function initSmoothScroll() {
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

export function initActiveNavigation() {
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

export function initTopBarScroll() {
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

export function initScrollEffects() {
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