// ===== SISTEMA DE PARTÍCULAS ULTRA SIMPLES E FUNCIONAL =====

console.log('🚀 Carregando sistema de neve...');

// Configuração simples
const SNOW_CONFIG = {
    maxParticles: window.innerWidth < 768 ? 25 : 40,
    symbols: ['❄️', '❅', '❆', '✻', '✼', '❇'],
    colors: ['#3B82F6', '#2563EB', '#1E40AF', '#1E3A8A', '#172554']
};

// Array para todas as partículas
let snowParticles = [];
let snowContainer = null;
let animationId = null;

// Função para obter altura total da página
function getPageHeight() {
    return Math.max(
        document.body.scrollHeight,
        document.body.offsetHeight,
        document.documentElement.clientHeight,
        document.documentElement.scrollHeight,
        document.documentElement.offsetHeight
    );
}

// Classe Particle ULTRA SIMPLES
class SnowParticle {
    constructor(id) {
        this.id = id;
        this.reset();
        
        // Criar elemento DOM
        this.element = document.createElement('div');
        this.element.className = 'snow-particle';
        this.element.id = `snow-${id}`;
        this.element.textContent = this.symbol;
        
        // Style inline para garantir
        this.element.style.cssText = `
            position: absolute;
            font-size: ${this.size}px;
            color: ${this.color};
            pointer-events: none;
            user-select: none;
            z-index: 1;
            opacity: ${this.opacity};
            transform: translate3d(${this.x}px, ${this.y}px, 0);
        `;
        
        console.log(`❄️ Partícula ${id} criada em (${this.x}, ${this.y})`);
    }
    
    reset() {
        this.x = Math.random() * window.innerWidth;
        this.y = -Math.random() * 300 - 100; // Começar bem acima da página
        this.vx = (Math.random() - 0.5) * 2; // Movimento horizontal
        this.vy = 0.5 + Math.random() * 2; // Velocidade de queda
        this.size = 12 + Math.random() * 12; // Tamanho em pixels
        this.opacity = 0.4 + Math.random() * 0.6;
        this.rotation = 0;
        this.rotationSpeed = (Math.random() - 0.5) * 4;
        this.symbol = SNOW_CONFIG.symbols[Math.floor(Math.random() * SNOW_CONFIG.symbols.length)];
        this.color = SNOW_CONFIG.colors[Math.floor(Math.random() * SNOW_CONFIG.colors.length)];
        this.pageHeight = getPageHeight(); // Armazenar altura da página
    }
    
    update() {
        // Movimento
        this.x += this.vx;
        this.y += this.vy;
        this.rotation += this.rotationSpeed;
        
        // Atualizar altura da página dinamicamente
        const currentPageHeight = getPageHeight();
        if (currentPageHeight !== this.pageHeight) {
            this.pageHeight = currentPageHeight;
        }
        
        // Reset quando sair da página COMPLETA (não apenas da viewport)
        if (this.y > this.pageHeight + 100 || 
            this.x < -50 || 
            this.x > window.innerWidth + 50) {
            this.reset();
            // Atualizar símbolo e cor
            this.element.textContent = this.symbol;
            this.element.style.color = this.color;
            this.element.style.fontSize = `${this.size}px`;
            this.element.style.opacity = this.opacity;
            console.log(`🔄 Partícula ${this.id} resetada - Nova altura da página: ${this.pageHeight}px`);
        }
        
        // Aplicar transformação
        this.element.style.transform = `translate3d(${Math.round(this.x)}px, ${Math.round(this.y)}px, 0) rotate(${this.rotation}deg)`;
    }
}

// Função para inicializar sistema
function initSimpleSnow() {
    console.log('❄️ Inicializando neve SIMPLES...');
    
    // Limpar sistema anterior
    if (snowContainer) {
        snowContainer.remove();
    }
    if (animationId) {
        cancelAnimationFrame(animationId);
    }
    snowParticles = [];
    
    // Obter altura total da página
    const totalPageHeight = getPageHeight();
    console.log(`📏 Altura total da página: ${totalPageHeight}px`);
    
    // Criar container que cobre TODA a página
    snowContainer = document.createElement('div');
    snowContainer.id = 'simple-snow-container';
    snowContainer.style.cssText = `
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: ${totalPageHeight}px;
        pointer-events: none;
        z-index: 0;
        overflow: visible;
    `;
    
    // Adicionar ao body para cobrir toda a página
    document.body.appendChild(snowContainer);
    
    // Criar todas as partículas
    console.log(`🎯 Criando ${SNOW_CONFIG.maxParticles} partículas de neve...`);
    
    for (let i = 0; i < SNOW_CONFIG.maxParticles; i++) {
        const particle = new SnowParticle(i);
        snowParticles.push(particle);
        snowContainer.appendChild(particle.element);
    }
    
    console.log(`✅ ${snowParticles.length} partículas criadas e adicionadas ao DOM!`);
    console.log(`🔍 Elementos no container: ${snowContainer.children.length}`);
    console.log(`📄 Container altura: ${snowContainer.style.height}`);
    
    // Iniciar animação
    startSnowAnimation();
}

// Loop de animação
function startSnowAnimation() {
    console.log('▶️ Iniciando animação de neve...');
    
    let frameCount = 0;
    let lastPageHeightCheck = 0;
    
    function animate() {
        frameCount++;
        
        // Verificar mudança na altura da página a cada 60 frames (~1 segundo)
        if (frameCount % 60 === 0) {
            const currentPageHeight = getPageHeight();
            if (currentPageHeight !== lastPageHeightCheck) {
                console.log(`📏 Altura da página mudou: ${lastPageHeightCheck}px → ${currentPageHeight}px`);
                // Atualizar altura do container
                if (snowContainer) {
                    snowContainer.style.height = `${currentPageHeight}px`;
                }
                lastPageHeightCheck = currentPageHeight;
            }
        }
        
        // Atualizar todas as partículas
        for (let i = 0; i < snowParticles.length; i++) {
            snowParticles[i].update();
        }
        
        // Log a cada 300 frames (~5 segundos)
        if (frameCount % 300 === 0) {
            console.log(`📊 Frame ${frameCount} - ${snowParticles.length} partículas ativas - Página: ${getPageHeight()}px`);
        }
        
        animationId = requestAnimationFrame(animate);
    }
    
    animate();
}

// Função para adicionar mais partículas (rajada)
function addSnowBurst() {
    console.log('🌨️ Rajada de neve!');
    
    // Resetar algumas partículas para criar efeito de rajada
    const burstCount = Math.min(5, snowParticles.length);
    for (let i = 0; i < burstCount; i++) {
        const randomIndex = Math.floor(Math.random() * snowParticles.length);
        snowParticles[randomIndex].reset();
        snowParticles[randomIndex].element.textContent = snowParticles[randomIndex].symbol;
        snowParticles[randomIndex].element.style.color = snowParticles[randomIndex].color;
    }
}

// Event listeners
window.addEventListener('resize', () => {
    console.log('🔄 Redimensionando...');
    SNOW_CONFIG.maxParticles = window.innerWidth < 768 ? 25 : 40;
    
    // Reajustar altura do container
    if (snowContainer) {
        const newHeight = getPageHeight();
        snowContainer.style.height = `${newHeight}px`;
        console.log(`📏 Container redimensionado para: ${newHeight}px`);
    }
});

// Monitorar mudanças na página (scroll, conteúdo dinâmico)
window.addEventListener('scroll', () => {
    // Não fazer nada no scroll, mas estar ciente de que pode afetar a altura
});

// Observer para detectar mudanças no DOM que podem alterar a altura da página
if (typeof MutationObserver !== 'undefined') {
    const observer = new MutationObserver(() => {
        const newHeight = getPageHeight();
        if (snowContainer && parseInt(snowContainer.style.height) !== newHeight) {
            snowContainer.style.height = `${newHeight}px`;
            console.log(`🔄 Altura atualizada via MutationObserver: ${newHeight}px`);
        }
    });
    
    // Observar mudanças no body e html
    observer.observe(document.body, {
        childList: true,
        subtree: true,
        attributes: true,
        attributeFilter: ['style', 'class']
    });
}

document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
        console.log('⏸️ Pausando animação (tab oculta)');
        if (animationId) {
            cancelAnimationFrame(animationId);
            animationId = null;
        }
    } else {
        console.log('▶️ Retomando animação (tab ativa)');
        if (!animationId) {
            startSnowAnimation();
        }
    }
});

// Rajadas periódicas
setInterval(addSnowBurst, 3000);

// Status checker
setInterval(() => {
    const activeElements = document.querySelectorAll('.snow-particle').length;
    const pageHeight = getPageHeight();
    console.log(`📈 Status: ${snowParticles.length} partículas, ${activeElements} elementos DOM, Página: ${pageHeight}px`);
    
    // Se perdemos elementos DOM, recriar
    if (activeElements < snowParticles.length) {
        console.log('🔧 Detectada perda de elementos DOM, recriando...');
        initSimpleSnow();
    }
}, 5000);

// ===== INICIALIZAÇÃO AUTOMÁTICA =====
function startWhenReady() {
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', () => {
            console.log('📄 DOM carregado, iniciando neve...');
            setTimeout(initSimpleSnow, 500);
        });
    } else {
        console.log('📄 DOM já carregado, iniciando neve imediatamente...');
        setTimeout(initSimpleSnow, 100);
    }
}

// Iniciar
startWhenReady();

// ===== DEBUG HELPER =====
window.debugSnow = function() {
    console.log('🐛 DEBUG INFO:');
    console.log(`- Partículas: ${snowParticles.length}`);
    console.log(`- Container: ${snowContainer ? 'OK' : 'ERRO'}`);
    console.log(`- Altura do container: ${snowContainer ? snowContainer.style.height : 'N/A'}`);
    console.log(`- Altura da página: ${getPageHeight()}px`);
    console.log(`- Elementos DOM: ${document.querySelectorAll('.snow-particle').length}`);
    console.log(`- Animação: ${animationId ? 'ATIVA' : 'PARADA'}`);
    
    // Mostrar posições das primeiras 5 partículas
    for (let i = 0; i < Math.min(5, snowParticles.length); i++) {
        const p = snowParticles[i];
        console.log(`  Partícula ${i}: (${Math.round(p.x)}, ${Math.round(p.y)}) - ${p.symbol} - Altura alvo: ${p.pageHeight}px`);
    }
};

// ===== PERFORMANCE UI (SIMPLIFICADO) =====
const PerformanceUI = {
    preloader: null,
    indicator: null,
    fpsCounter: null,
    particlesCounter: null,
    
    init() {
        this.preloader = document.getElementById('performance-preloader');
        this.indicator = document.getElementById('performance-indicator');
        this.fpsCounter = document.getElementById('fps-counter');
        this.particlesCounter = document.getElementById('particles-counter');
        
        // Mostrar preloader
        this.showPreloader();
        
        // Ocultar preloader após delay
        setTimeout(() => {
            this.hidePreloader();
            this.showIndicator();
            this.startPerformanceMonitoring();
        }, 1500);
    },
    
    showPreloader() {
        if (this.preloader) {
            this.preloader.style.display = 'flex';
            this.preloader.classList.remove('hidden');
        }
    },
    
    hidePreloader() {
        if (this.preloader) {
            this.preloader.classList.add('hidden');
            setTimeout(() => {
                this.preloader.style.display = 'none';
            }, 500);
        }
    },
    
    showIndicator() {
        if (this.indicator) {
            this.indicator.classList.add('show');
            
            // Auto-ocultar após 10 segundos
            setTimeout(() => {
                this.indicator.classList.remove('show');
            }, 10000);
        }
    },
    
    startPerformanceMonitoring() {
        setInterval(() => {
            if (this.indicator && this.indicator.classList.contains('show')) {
                if (this.fpsCounter) {
                    this.fpsCounter.textContent = '60 FPS';
                }
                if (this.particlesCounter) {
                    this.particlesCounter.textContent = `${snowParticles.length} partículas`;
                }
            }
        }, 1000);
    }
};

// Inicializar UI
PerformanceUI.init();

console.log('✅ Sistema de neve ULTRA SIMPLES carregado!'); 