// JavaScript modularizado (core.js)
import { initMobileMenu } from './menu.js';
import { initFAQ } from './faq.js';
import { 
  initSmoothScroll, 
  initActiveNavigation, 
  initTopBarScroll, 
  initScrollEffects 
} from './scroll.js';
import { 
  initServicesToggle, 
  initCounterAnimation
} from './functions.js';

// Contact form function
function initContactFormLocal() {
  const form = document.getElementById('contact-form');
  if (!form) return;
  
  form.addEventListener('submit', e => {
    e.preventDefault();
    const formData = new FormData(form);
    const message = `Olá! Vim do site da Zero Grau Refrigeração.

*Nome:* ${formData.get('nome')}
*Email:* ${formData.get('email')}
*Telefone:* ${formData.get('telefone')}
*Mensagem:* ${formData.get('mensagem')}`;
    
    const whatsappUrl = `https://wa.me/5543991869631?text=${encodeURIComponent(message)}`;
    window.open(whatsappUrl, '_blank');
    form.reset();
    alert('Mensagem enviada! Você será redirecionado para o WhatsApp.');
  });
}

// Execute após DOM carregado
document.addEventListener('DOMContentLoaded', () => {
  try {
    initMobileMenu();
    initFAQ();
    initContactFormLocal();
    initSmoothScroll();
    initActiveNavigation();
    initTopBarScroll();
    initServicesToggle();
    initCounterAnimation();
    initScrollEffects();
    
    console.log('✅ Todos os módulos carregados com sucesso');
  } catch (error) {
    console.error('❌ Erro ao carregar módulos:', error);
  }
});

// Preloader - remover loading após carregamento completo
window.addEventListener('load', () => {
  try {
    const preloader = document.getElementById('preloader');
    if (preloader) {
      setTimeout(() => {
        preloader.style.opacity = '0';
        preloader.style.visibility = 'hidden';
        document.body.classList.remove('loading');
        console.log('✅ Preloader removido');
      }, 500);
    }
  } catch (error) {
    console.error('❌ Erro ao remover preloader:', error);
    // Forçar remoção do loading em caso de erro
    document.body.classList.remove('loading');
  }
});

// Fallback - forçar remoção do loading após 3 segundos
setTimeout(() => {
  const preloader = document.getElementById('preloader');
  if (preloader && preloader.style.visibility !== 'hidden') {
    preloader.style.display = 'none';
    document.body.classList.remove('loading');
    console.log('⚠️ Preloader removido por fallback');
  }
}, 3000); 