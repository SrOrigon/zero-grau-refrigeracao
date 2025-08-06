// faq.js – controla funcionalidade de perguntas frequentes
export function initFAQ() {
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