// JavaScript modularizado (main.js)
import {
  initPreloader, // Importa a função do preloader
  initMobileMenu,
  initFAQ,
  initSmoothScroll,
  initActiveNavigation,
  initScrollEffects,
  initContactForm,
  initServicesToggle,
  initCounterAnimation
} from './modules/core.js'; // Todas as inicializações vêm de core.js agora

// Execute após DOM carregar completamente
document.addEventListener('DOMContentLoaded', () => {
  // Chama as funções de inicialização
  initMobileMenu();
  initFAQ();
  initContactForm();
  initSmoothScroll();
  initActiveNavigation();
  initScrollEffects();
  initServicesToggle();
  initCounterAnimation();
});

// O preloader deve ser escondido assim que a página estiver pronta,
// não necessariamente esperando o DOM completo, por isso o 'load' listener.
window.addEventListener('load', () => {
    initPreloader(); // Chama a função que esconde o preloader
}); 