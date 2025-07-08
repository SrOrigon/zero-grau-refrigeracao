// JavaScript modularizado (core.js)
// Importações de outros módulos (serão chamadas em main.js)
import { initMobileMenu } from './menu.js';
import { initFAQ } from './faq.js';
import {
  initSmoothScroll,
  initActiveNavigation,
  initScrollEffects // 'initTopBarScroll' foi removido desta lista
} from './scroll.js';
import {
  // initMobileMenu, // REMOVIDO DAQUI
  initContactForm,
  initServicesToggle,
  initCounterAnimation
} from './functions.js'; // Importa do functions.js

// Função exportada para inicializar o preloader
export function initPreloader() {
    const preloader = document.getElementById('preloader');
    if (preloader) {
        preloader.style.opacity = '0';
        preloader.style.visibility = 'hidden';
        document.body.classList.remove('loading');
        // Remove o preloader do DOM após a transição para liberar recursos
        preloader.addEventListener('transitionend', () => {
            preloader.remove();
        }, { once: true });
    }
}

// Exporta outras funções para serem chamadas em main.js
export {
  initMobileMenu,
  initFAQ,
  initSmoothScroll,
  initActiveNavigation,
  initScrollEffects,
  initContactForm,
  initServicesToggle,
  initCounterAnimation
};

// Este arquivo agora apenas define e exporta funções.
// A chamada para o DOMContentLoaded será feita em main.js
