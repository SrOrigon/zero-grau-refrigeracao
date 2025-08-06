// Aguardar o DOM carregar completamente
document.addEventListener('DOMContentLoaded', function() {
    // Inicializar funcionalidades
    initAdvancedCursor();
    initAdvancedScrollAnimations();
    initMobileMenu();
    initFormHandler();
    initHeaderScroll();
    initTypingEffect();
    initCounters();
    initFAQ();
    initServicesToggle();
});

// Função para inicializar cursor personalizado
function initAdvancedCursor() {
    // Verificar se é dispositivo móvel ou se prefere movimento reduzido
    const isMobile = window.innerWidth <= 768;
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    
    if (isMobile || prefersReducedMotion) {
        return; // Não inicializar cursor customizado
    }
    
    // Criar elementos do cursor
    const cursorDot = document.createElement('div');
    const cursorOutline = document.createElement('div');
    
    cursorDot.className = 'cursor-dot';
    cursorOutline.className = 'cursor-outline';
    
    document.body.appendChild(cursorDot);
    document.body.appendChild(cursorOutline);
    
    let cursorX = 0;
    let cursorY = 0;
    let outlineX = 0;
    let outlineY = 0;
    
    // Atualizar posição do cursor
    document.addEventListener('mousemove', e => {
        cursorX = e.clientX;
        cursorY = e.clientY;
        
        cursorDot.style.transform = `translate(${cursorX}px, ${cursorY}px)`;
    });
    
    // Animação suave do outline
    function animate() {
        const dx = cursorX - outlineX;
        const dy = cursorY - outlineY;
        
        outlineX += dx * 0.15;
        outlineY += dy * 0.15;
        
        cursorOutline.style.transform = `translate(${outlineX}px, ${outlineY}px)`;
        
        requestAnimationFrame(animate);
    }
    
    animate();
    
    // Adicionar estados do cursor
    const interactiveElements = document.querySelectorAll('a, button, input, textarea, [role="button"]');
    
    interactiveElements.forEach(el => {
        el.addEventListener('mouseenter', () => {
            cursorDot.classList.add('cursor-hover');
            cursorOutline.classList.add('cursor-hover');
        });
        
        el.addEventListener('mouseleave', () => {
            cursorDot.classList.remove('cursor-hover');
            cursorOutline.classList.remove('cursor-hover');
        });
        
        el.addEventListener('mousedown', () => {
            cursorDot.classList.add('cursor-click');
            cursorOutline.classList.add('cursor-click');
        });
        
        el.addEventListener('mouseup', () => {
            cursorDot.classList.remove('cursor-click');
            cursorOutline.classList.remove('cursor-click');
        });
    });
}

// Função para inicializar animações avançadas de scroll
function initAdvancedScrollAnimations() {
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    
    if (prefersReducedMotion) return;
    
    const elements = document.querySelectorAll('[data-animate]');
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add('in-view');
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.2,
        rootMargin: '0px 0px -100px 0px'
    });
    
    elements.forEach((element) => {
        observer.observe(element);
    });
    
    // Adicionar atributos de animação aos elementos
    document.querySelectorAll('.servico-card').forEach((card, index) => {
        card.setAttribute('data-animate', 'fade-up');
        card.style.transitionDelay = `${index * 0.1}s`;
    });
    
    document.querySelectorAll('.number-item').forEach((item, index) => {
        item.setAttribute('data-animate', 'fade-up');
        item.style.transitionDelay = `${index * 0.1}s`;
    });
    
    document.querySelectorAll('.faq-item').forEach((item, index) => {
        item.setAttribute('data-animate', 'fade-left');
        item.style.transitionDelay = `${index * 0.1}s`;
    });
    
    document.querySelectorAll('.about-features .feature-item').forEach((item, index) => {
        item.setAttribute('data-animate', 'fade-right');
        item.style.transitionDelay = `${index * 0.1}s`;
    });
}

// Função para inicializar menu mobile
function initMobileMenu() {
    const menuToggle = document.querySelector('.menu-toggle');
    const navMenu = document.querySelector('.nav-menu');
    const body = document.body;
    
    if (!menuToggle || !navMenu) return;
    
    let isMenuOpen = false;
    
    menuToggle.setAttribute('aria-expanded', 'false');
    menuToggle.setAttribute('aria-label', 'Abrir menu');
    
    function openMenu() {
        isMenuOpen = true;
        navMenu.classList.add('active');
        menuToggle.classList.add('active');
        menuToggle.setAttribute('aria-expanded', 'true');
        menuToggle.setAttribute('aria-label', 'Fechar menu');
        body.style.overflow = 'hidden';
    }
    
    function closeMenu() {
        isMenuOpen = false;
        navMenu.classList.remove('active');
        menuToggle.classList.remove('active');
        menuToggle.setAttribute('aria-expanded', 'false');
        menuToggle.setAttribute('aria-label', 'Abrir menu');
        body.style.overflow = '';
    }
    
    menuToggle.addEventListener('click', function(e) {
        e.preventDefault();
        isMenuOpen ? closeMenu() : openMenu();
    });
    
    navMenu.querySelectorAll('a').forEach(link => {
        link.addEventListener('click', closeMenu);
    });
    
    document.addEventListener('click', function(e) {
        if (isMenuOpen && !navMenu.contains(e.target) && !menuToggle.contains(e.target)) {
            closeMenu();
        }
    });
    
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' && isMenuOpen) {
            closeMenu();
        }
    });
}

// Função para inicializar efeito de scroll no header
function initHeaderScroll() {
    const header = document.querySelector('.header');
    if (!header) return;
    
    window.addEventListener('scroll', function() {
        if (window.scrollY > 10) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    });
}

// Função para o efeito de digitação no Hero
function initTypingEffect() {
    const subtitleElement = document.getElementById('hero-subtitle');
    if (!subtitleElement) return;
    
    const texts = ["Qualidade", "Eficiência", "Confiança em cada serviço"];
    let textIndex = 0;
    let charIndex = 0;
    let isDeleting = false;
    
    function type() {
        const currentText = texts[textIndex];
        if (isDeleting) {
            subtitleElement.textContent = currentText.substring(0, charIndex - 1);
            charIndex--;
        } else {
            subtitleElement.textContent = currentText.substring(0, charIndex + 1);
            charIndex++;
        }
        
        if (!isDeleting && charIndex === currentText.length) {
            setTimeout(() => isDeleting = true, 2000);
        } else if (isDeleting && charIndex === 0) {
            isDeleting = false;
            textIndex = (textIndex + 1) % texts.length;
        }
        
        const typingSpeed = isDeleting ? 100 : 150;
        setTimeout(type, typingSpeed);
    }
    
    setTimeout(type, 1000);
}

// Função para animar os contadores
function initCounters() {
    const counters = document.querySelectorAll('.contador');
    const speed = 200;
    
    const animateCounter = (counter) => {
        const target = +counter.getAttribute('data-target');
        const updateCount = () => {
            const count = +counter.innerText;
            const increment = target / speed;
            
            if (count < target) {
                counter.innerText = Math.ceil(count + increment);
                setTimeout(updateCount, 1);
            } else {
                counter.innerText = target;
            }
        };
        updateCount();
    };
    
    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                animateCounter(entry.target);
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.5 });
    
    counters.forEach(counter => {
        observer.observe(counter);
    });
}

// Função para inicializar FAQ
function initFAQ() {
    const faqItems = document.querySelectorAll('.faq-item');
    
    faqItems.forEach(item => {
        const question = item.querySelector('.faq-question');
        
        question.addEventListener('click', () => {
            const isActive = item.classList.contains('active');
            
            // Fechar todos os itens
            faqItems.forEach(otherItem => {
                otherItem.classList.remove('active');
            });
            
            // Abrir o item clicado
            if (!isActive) {
                item.classList.add('active');
            }
        });
    });
}

// Função para inicializar botão de serviços
function initServicesToggle() {
    const toggleBtn = document.getElementById('toggle-servicos');
    const servicesGrid = document.querySelector('.services-grid');
    
    if (!toggleBtn || !servicesGrid) return;
    
    let isExpanded = false;
    
    toggleBtn.addEventListener('click', () => {
        isExpanded = !isExpanded;
        servicesGrid.style.maxHeight = isExpanded ? servicesGrid.scrollHeight + 'px' : '';
        toggleBtn.classList.toggle('active');
        toggleBtn.querySelector('span').textContent = isExpanded ? 'Ver Menos' : 'Ver Mais Serviços';
    });
}

// Função para inicializar formulário
function initFormHandler() {
    const form = document.getElementById('contact-form');
    if (!form) return;
    
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const formData = new FormData(form);
        const submitBtn = form.querySelector('button[type="submit"]');
        const originalText = submitBtn.textContent;
        
        submitBtn.disabled = true;
        submitBtn.textContent = 'Enviando...';
        
        try {
            // Simular envio
            await new Promise(resolve => setTimeout(resolve, 1000));
            
            form.reset();
            alert('Mensagem enviada com sucesso!');
        } catch (error) {
            alert('Erro ao enviar mensagem. Por favor, tente novamente.');
        } finally {
            submitBtn.disabled = false;
            submitBtn.textContent = originalText;
        }
    });
} 