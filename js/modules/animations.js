// js/modules/animations.js - Funções de animação e efeitos visuais

export function initAdvancedCursor() {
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

export function initAdvancedScrollAnimations() {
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

export function initTypingEffect() {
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

export function initCounters() {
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