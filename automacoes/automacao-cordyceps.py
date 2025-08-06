import os
import gspread
import unicodedata
import re
from oauth2client.service_account import ServiceAccountCredentials

# === FUNÇÕES ===

def remover_caracteres_especiais(texto):
    # Normaliza e remove acentos/caracteres especiais
    texto = unicodedata.normalize("NFD", texto)
    texto = texto.encode("ascii", "ignore").decode("utf-8")
    return texto

def formatar_nome_arquivo(palavra_chave):
    palavra_chave = remover_caracteres_especiais(palavra_chave)
    palavra_chave = re.sub(r"-\s+", "", palavra_chave)  # remove '- '
    palavra_chave = palavra_chave.lower().replace(" ", "-").replace("/", "-")
    palavra_chave = re.sub(r"-{2,}", "-", palavra_chave)  # substitui múltiplos hífens por um só
    return palavra_chave.strip("-")  # remove hífens no início ou fim, se houver

def criar_pagina_html(palavra_chave, nome_arquivo):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cordyceps | Neuro Lions - {palavra_chave}</title>
    <meta name="description" content="Descubra o Cordyceps da Neuro Lions em {palavra_chave}: mais energia, vitalidade e performance para seu corpo e mente. Suplemento 100% natural.">
    
    <meta name="theme-color" content="#4A3B35">
    <link rel="icon" type="image/png" href="/favicon-32x32.png">
    
    <!-- ========== PRELOADS CRÍTICOS PARA OTIMIZAÇÃO ========== -->
    <!-- Preload do CSS crítico -->
    <link rel="preload" href="subpaginacss.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
    <noscript><link rel="stylesheet" href="subpaginacss.css"></noscript>
    
    <!-- Preload dos ícones Font Awesome -->
    <link rel="preload" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
    <noscript><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css"></noscript>
    
    <!-- Preload das imagens críticas above-the-fold -->
    <link rel="preload" href="imagens/logo-lions.png" as="image" type="image/png">
    <link rel="preload" href="imagens/banner-cordyceps.png" as="image" type="image/png">
    <link rel="preload" href="imagens/logo-lions-2.png" as="image" type="image/png">
    
    <!-- Preload das imagens específicas do cordyceps -->
    <link rel="preload" href="imagens/cordyceps-1.png" as="image" type="image/png">
    <link rel="preload" href="imagens/cordyceps-2.png" as="image" type="image/png">
    <link rel="preload" href="imagens/cordyceps-3.png" as="image" type="image/png">
    
    <!-- Fallback para navegadores sem suporte ao preload -->
    <link rel="stylesheet" href="subpaginacss.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    
</head>
<body>
    <!-- Preloader -->
    <div class="loading-spinner" id="loading-spinner">
        <div class="spinner"></div>
    </div>
    
    <!-- Top Bar de Contato e Entrega -->
    <div class="top-bar">
        <div class="container">
            <div class="top-bar-content">
                <div class="contact-info-top">
                    <div class="contact-item-top">
                        <i class="fab fa-whatsapp"></i>
                        <a href="https://wa.me/5521985160897" target="_blank">(21) 98516-0897</a>
                    </div>
                    <div class="contact-item-top">
                        <i class="fas fa-envelope"></i>
                        <a href="mailto:neurolions2@gmail.com">neurolions2@gmail.com</a>
                    </div>
                </div>
                <div class="delivery-info-top">
                    <i class="fas fa-shipping-fast"></i>
                    <span class="delivery-text-top">Entrega Rápida para a região de {palavra_chave}: <strong>7 a 10 dias</strong> para todo Brasil</span>
                </div>
            </div>
        </div>
    </div>
    
    <header class="main-header">
        <a href="index.html" class="logo">
            <img src="imagens/logo-lions.png" alt="Neuro Lions">
        </a>
        
        <button class="mobile-menu-toggle" aria-controls="main-nav" aria-expanded="false">
            <i class="fas fa-bars"></i>
        </button>

        <nav class="main-nav" id="main-nav">
            <a href="index.html">Início</a>
            <a href="index.html#produtos">Produtos</a>
            <a href="index.html#beneficios">Benefícios</a>
            <a href="index.html#depoimentos">Depoimentos</a>
            <a href="blog.html">Blog</a>
            <div class="menu-contato-dropdown">
                <button class="contato-dropbtn" aria-haspopup="true" aria-expanded="false" aria-controls="contato-submenu">
                    Contato <i class="fas fa-caret-down"></i>
                </button>
                <div class="contato-dropdown-content" id="contato-submenu">
                    <a href="https://wa.me/5521985160897?text=Ol%C3%A1%20gostaria%20de%20mais%20informa%C3%A7%C3%B5es%20sobre%20o%20produto." target="_blank" rel="noopener"><i class="fab fa-whatsapp"></i> WhatsApp</a>
                    <a href="https://www.instagram.com/neurolions/" target="_blank" rel="noopener"><i class="fab fa-instagram"></i> Instagram</a>
                    <a href="https://www.facebook.com/neurolions" target="_blank" rel="noopener"><i class="fab fa-facebook"></i> Facebook</a>
                </div>
            </div>
        </nav>
    </header>
    <main>
        <section class="hero-produto" style="background:var(--dark-brown);color:var(--white);padding:60px 20px 50px 20px;min-height:340px;display:flex;align-items:center;">
            <div class="container" style="display:flex; flex-direction: row; flex-wrap: wrap; align-items:center;justify-content:center;gap:3rem;max-width:1200px;width:100%;">
                
                <div class="img-area destaque" style="flex: 1 1 400px; display:flex; align-items:center; justify-content:center; max-width: 420px;">
                    <img src="imagens/banner-cordyceps.png" alt="Frasco do suplemento Cordyceps Neuro Lions com cogumelos ao lado" style="max-width: 100%; height: auto; display: block; border-radius: 18px;">
                </div>
                
                <div class="text-area" style="flex: 1 1 500px; max-width:600px; text-align:left;">
                    <h1 style="font-size:2.8rem;margin-bottom:18px; line-height: 1.2;">Cordyceps Neuro Lions em {palavra_chave}: O Impulso Natural para Sua Energia e Vitalidade</h1>
                    <p style="font-size:1.25rem;margin-bottom:28px;">Alcance seu pico de performance em {palavra_chave}. O suplemento de Cordyceps é a escolha ideal para quem busca mais resistência, foco e um impulso de energia para o dia a dia e para os treinos.</p>
                    <a href="https://wa.me/5521985160897?text=Quero%20comprar%20o%20Cordyceps%20Neuro%20Lions!" class="btn-whatsapp" target="_blank" style="margin-top:10px;">
                        <i class="fab fa-whatsapp"></i> Comprar Agora com Desconto
                    </a>
                </div>

            </div>
        </section>

        <section class="beneficios-destaque" style="background-color: #f7f5f2; padding:60px 0;">
            <div class="container" style="max-width:1100px;margin:0 auto;text-align:center;">
                <h2 style="color: #4a3b35; margin-bottom: 3rem; font-size: 2.2rem;">Benefícios que Impulsionam seu Dia em {palavra_chave}</h2>
                <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:2rem;">
                    
                    <div class="beneficio-card">
                        <i class="fas fa-bolt" style="font-size: 2.5rem; color: #795548; margin-bottom: 1rem;"></i>
                        <h3 style="color:#4a3b35; margin-bottom: 0.5rem;">Mais Energia e Disposição</h3>
                        <p style="color:#555;">Combata o cansaço e sinta um aumento significativo nos seus níveis de energia para enfrentar a rotina em {palavra_chave}.</p>
                    </div>

                    <div class="beneficio-card">
                        <i class="fas fa-dumbbell" style="font-size: 2.5rem; color: #795548; margin-bottom: 1rem;"></i>
                        <h3 style="color:#4a3b35; margin-bottom: 0.5rem;">Performance Atlética</h3>
                        <p style="color:#555;">Melhore sua resistência, força e a utilização de oxigênio durante os treinos, retardando a fadiga.</p>
                    </div>

                    <div class="beneficio-card">
                        <i class="fas fa-shield-alt" style="font-size: 2.5rem; color: #795548; margin-bottom: 1rem;"></i>
                        <h3 style="color:#4a3b35; margin-bottom: 0.5rem;">Suporte Imunológico</h3>
                        <p style="color:#555;">Fortaleça as defesas naturais do seu corpo, mantendo-se mais saudável e resistente no dia a dia em {palavra_chave}.</p>
                    </div>

                    <div class="beneficio-card">
                        <i class="fas fa-brain" style="font-size: 2.5rem; color: #795548; margin-bottom: 1rem;"></i>
                        <h3 style="color:#4a3b35; margin-bottom: 0.5rem;">Foco e Clareza Mental</h3>
                        <p style="color:#555;">Além da energia física, o Cordyceps auxilia na função cognitiva, melhorando o foco e a concentração.</p>
                    </div>

                </div>
            </div>
        </section>
        
        <section class="sobre-produto" style="background:var(--white);padding:60px 20px;">
            <div class="container" style="max-width:1100px; margin: 0 auto;">
                
                <div class="section-header" style="text-align: center; max-width: 700px; margin: 0 auto 3rem auto;">
                    <h2 style="color:var(--dark-blue); margin-bottom:1rem; font-size: 2.2rem; font-weight: 700;">A Força das Montanhas na Sua Rotina em {palavra_chave}</h2>
                    <p style="font-size:1.1rem; color:var(--text-dark);">O poder do cogumelo *Cordyceps* para uma performance superior.</p>
                </div>

                <div class="content-wrapper" style="display:flex; flex-wrap:wrap; align-items:center; justify-content:center; gap:3rem;">
                    <div class="img-area" style="flex:1 1 400px; min-width:300px; display:flex; align-items:center; justify-content:center;">
                        <img src="imagens/cordyceps-1.png" alt="Cogumelo Cordyceps em ambiente natural" style="max-width: 100%; border-radius: 18px; box-shadow: 0 8px 30px rgba(0,0,0,0.12);">
                    </div>
                    <div class="text-area" style="flex:1 1 500px; min-width:300px;">
                        <div class="destaques-container">
                            <div class="destaque-item">
                                <i class="fas fa-scroll fa-2x"></i>
                                <div>
                                    <h3>Uso Ancestral</h3>
                                    <p style="color:var(--text-dark); line-height: 1.6;">Conhecido há séculos na medicina tradicional chinesa por suas propriedades revigorantes e de longevidade.</p>
                                </div>
                            </div>
                            <div class="destaque-item">
                                <i class="fas fa-flask fa-2x"></i>
                                <div>
                                    <h3>Extrato Potente</h3>
                                    <p style="color:var(--text-dark); line-height: 1.6;">Utilizamos um extrato concentrado para garantir a máxima eficácia dos compostos ativos, como a cordicepina.</p>
                                </div>
                            </div>
                            <div class="destaque-item">
                                <i class="fas fa-rocket fa-2x"></i>
                                <div>
                                    <h3>Performance Moderna</h3>
                                    <p style="color:var(--text-dark); line-height: 1.6;">Ideal para atletas, estudantes e profissionais em {palavra_chave} que buscam um diferencial de energia e resistência no dia a dia.</p>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        
        <section class="info-produto" style="background-color: #f7f5f2; padding: 80px 20px;">
            <div class="container" style="max-width: 1100px; margin: 0 auto; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 2rem;">
                <div class="img-area destaque" style="flex: 1 1 450px; display: flex; justify-content: center;">
                    <img src="imagens/cordyceps-2.png" alt="Produto Cordyceps Neuro Lions com sua embalagem" style="max-width: 100%; height: auto; border-radius: 28px; box-shadow: 0 4px 24px rgba(0,0,0,0.07);">
                </div>
                <div class="text-area" style="flex: 1 1 500px; max-width: 600px;">
                    <h2 style="color: var(--dark-blue); margin-bottom: 1.2rem; font-size: 2.2rem; font-weight: 700;">A Essência do Cordyceps Neuro Lions em {palavra_chave}</h2>
                    <p style="font-size: 1.15rem; color: var(--text-dark); margin-bottom: 2rem; line-height: 1.6;">
                        No Cordyceps Neuro Lions, cada cápsula contém a potência pura do *Cordyceps sinensis*, um adaptógeno poderoso para seu corpo e mente, garantindo máxima eficácia.
                    </p>
                    <div class="info-grid">
                        <div class="info-column">
                            <h3>Composição que Você Pode Confiar</h3>
                            <div class="info-item"><i class="fas fa-leaf fa-fw"></i><div class="info-item-text"><strong>Extrato Puro de *Cordyceps sinensis*</strong>.</div></div>
                            <div class="info-item"><i class="fas fa-capsules fa-fw"></i><div class="info-item-text"><strong>Cápsula Vegetal (Hipromelose)</strong>.</div></div>
                            <div class="info-item"><i class="fas fa-shield-alt fa-fw"></i><div class="info-item-text"><strong>Fórmula Pura:</strong> Livre de aditivos, glúten e lactose.</div></div>
                        </div>
                        <div class="info-column">
                            <h3>Diferenciais que Elevam seu Padrão</h3>
                            <div class="info-item"><i class="fas fa-rocket fa-fw"></i><div class="info-item-text"><strong>Alta concentração</strong> de cordicepina.</div></div>
                            <div class="info-item"><i class="fas fa-recycle fa-fw"></i><div class="info-item-text"><strong>Cultivo sustentável</strong> e controlado.</div></div>
                            <div class="info-item"><i class="fas fa-microscope fa-fw"></i><div class="info-item-text"><strong>Qualidade testada</strong> em laboratório.</div></div>
                            <div class="info-item"><i class="fas fa-seedling fa-fw"></i><div class="info-item-text"><strong>100% vegano</strong> e ético.</div></div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        
        <section class="modo-uso" style="background: #fff7ec; padding: 80px 20px;">
            <div class="container" style="max-width: 900px; margin: 0 auto; text-align: center;">
                <h2 style="color: var(--dark-blue); font-size: 2rem; margin-bottom: 1.5rem;">Modo de Uso</h2>
                <p style="font-size: 1.15rem; color: var(--text-dark); margin-bottom: 2.5rem;">Para melhores resultados, incorpore o Cordyceps à sua rotina diária em {palavra_chave}, preferencialmente pela manhã ou antes das atividades físicas.</p>
                
                <div style="display: inline-block; background: #fff; padding: 20px 28px; border-radius: 14px; box-shadow: 0 6px 22px rgba(0,0,0,0.08); font-size: 1.2rem; color: var(--text-dark); max-width: 600px;">
                    <i class="fas fa-capsules" style="font-size: 1.6rem; color: #795548; margin-bottom: 10px;"></i><br>
                    <strong>Tomar <span style="color: #4a3b35;">2 cápsulas</span></strong> ao dia,<br> ou conforme orientação de um profissional de saúde.
                </div>
            </div>
        </section>
        
        <section class="garantia" style="background: #e0d3be; padding: 70px 0;">
            <div class="container" style="display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 3rem; max-width: 1000px; margin: 0 auto; text-align: center;">
                
                <div class="img-area" style="flex: 0 0 160px;">
                    <img src="imagens/cordyceps-3.png" alt="Selo de Garantia de 30 dias" style="width: 360px; max-width: 100%; height: auto; box-shadow: 0 12px 32px rgba(0,0,0,0.12); border-radius: 18px; transition: transform 0.3s ease;" onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                </div>
                
                <div class="text-area" style="flex: 1 1 500px; color: var(--dark-blue);">
                    <h2 style="font-size: 2rem; font-weight: 700; margin-bottom: 1rem;">Sua Performance Garantida ou seu Dinheiro de Volta</h2>
                    <p style="font-size: 1.15rem; line-height: 1.7; max-width: 600px; margin: 0 auto;">
                        Temos certeza da qualidade do nosso Cordyceps. Se em até <strong>30 dias</strong> você não notar resultados, devolvemos 100% do seu investimento. Produto testado e com qualidade garantida.
                    </p>
                </div>
        
            </div>
        </section>
        
        <section class="faq" style="background: #f7f5f2; padding: 80px 20px;">
            <div class="container" style="max-width: 800px; margin: 0 auto;">
              
              <button class="faq-toggle-button" id="faq-toggle" aria-expanded="false" aria-controls="faq-list">
                  <h2 class="faq-main-title">Perguntas Frequentes</h2>
                  <span class="faq-toggle-icon">+</span>
              </button>
          
              <div id="faq-list" class="faq-content">
                  <div class="faq-item">
                      <h3><i class="fas fa-question-circle"></i> O que é o Cordyceps?</h3>
                      <p>É um gênero de cogumelos adaptógenos, famoso por seus benefícios no aumento da energia, resistência e suporte à imunidade.</p>
                  </div>
                  <div class="faq-item">
                      <h3><i class="fas fa-shield-alt"></i> Tem efeitos colaterais?</h3>
                      <p>É considerado seguro para a maioria das pessoas e não causa dependência. Sempre siga a recomendação de uso.</p>
                  </div>
                  <div class="faq-item">
                      <h3><i class="fas fa-clock"></i> Em quanto tempo sinto os efeitos?</h3>
                      <p>Muitos usuários em {palavra_chave} relatam um aumento na energia e disposição nas primeiras semanas de uso contínuo.</p>
                  </div>
                   <div class="faq-item">
                      <h3><i class="fas fa-coffee"></i> Posso tomar junto com café?</h3>
                      <p>Sim, muitas pessoas combinam o Cordyceps com café para potencializar o foco e a energia sem os efeitos colaterais da cafeína em excesso.</p>
                  </div>
              </div>

            </div>
        </section>
          
        <section class="cta-final">
            <a href="https://wa.me/5521985160897?text=Quero%20comprar%20o%20Cordyceps%20Neuro%20Lions!" class="cta-final-link" target="_blank" rel="noopener">
                <h2 class="cta-final-title">Pronto para Turbinar Sua Energia na localidade {palavra_chave}?</h2>
                <p class="cta-final-text">Transforme sua performance com o poder natural do Cordyceps. Estoque limitado!</p>
                <span class="cta-final-button">
                    <i class="fab fa-whatsapp"></i> Comprar Agora
                </span>
            </a>
        </section>
    </main>
    <footer class="footer" role="contentinfo">
        <div class="container">
            <div class="footer-logo-section">
                <img src="imagens/logo-lions-2.png" alt="Neuro Lions Logo" class="footer-main-logo">
                <h3 class="footer-brand-name">NEURO LIONS</h3>
                <p class="footer-tagline">Nootrópicos naturais para a mente moderna na localidade {palavra_chave}</p>
            </div>
            
            <div class="footer-content new-footer-grid">
                <div class="footer-col">
                    <h4>Sobre</h4>
                    <p class="footer-about-text">Nossos produtos são desenvolvidos com ingredientes 100% naturais, testados em laboratório e selecionados para garantir a máxima pureza e eficácia.</p>
                    <div class="social-links">
                        <a href="https://www.instagram.com/neurolions/" class="social-link" aria-label="Instagram" target="_blank" rel="noopener"><i class="fab fa-instagram"></i></a>
                        <a href="https://www.facebook.com/neurolions" class="social-link" aria-label="Facebook" target="_blank" rel="noopener"><i class="fab fa-facebook"></i></a>
                        <a href="mailto:neurolions2@gmail.com" class="social-link" aria-label="Enviar E-mail"><i class="fas fa-envelope"></i></a>
                    </div>
                </div>

                <div class="footer-col">
                    <h4>Empresa</h4>
                    <ul class="footer-links">
                        <li><a href="index.html">Início</a></li>
                        <li><a href="index.html#produtos">Produtos</a></li>
                        <li><a href="index.html#beneficios">Benefícios</a></li>
                        <li><a href="index.html#depoimentos">Depoimentos</a></li>
                        <li><a href="blog.html">Blog</a></li>
                        <li><a href="index.html#missao-visao-valores">Nossa Filosofia</a></li>
                    </ul>
                </div>

                <div class="footer-col">
                    <h4>Horário de Atendimento</h4>
                    <p>Nosso suporte online está disponível nos horários abaixo.</p>
                    <ul class="footer-schedule">
                        <li><span>Segunda - Sexta:</span>  8h às 20h</li>
                        <li><span>Sábado:</span> 9h às 18h</li>
                    </ul>
                </div>

                <div class="footer-col">
                    <h4>Fale Conosco</h4>
                    <p>Tem dúvidas? Clique no botão abaixo para nos enviar uma mensagem através do nosso formulário de contato.</p>
                    <a href="index.html#contato" class="btn btn-footer-contato">Formulário de Contato</a>
                </div>
            </div>
            <div class="footer-bottom">
                <p>Copyright © 2025 | Neuro Lions. Todos os direitos reservados.</p>
                <div class="footer-legal">
                    <a href="politica-privacidade.html">Política de Privacidade</a>
                    <span class="separator">|</span>
                    <a href="termos-uso.html">Termos de Uso</a>
                </div>
            </div>
        </div>
    </footer>

    <script>
        const menuToggle = document.querySelector('.mobile-menu-toggle');
        const mainNav = document.querySelector('#main-nav');
        
        function closeMenu() {{
            if (mainNav && mainNav.classList.contains('active')) {{
                mainNav.classList.remove('active');
                menuToggle.setAttribute('aria-expanded', 'false');
                if (menuToggle.querySelector('i')) {{
                    menuToggle.querySelector('i').className = 'fas fa-bars';
                }}
            }}
        }}
        
        function openMenu() {{
            if (mainNav && !mainNav.classList.contains('active')) {{
                mainNav.classList.add('active');
                menuToggle.setAttribute('aria-expanded', 'true');
                if (menuToggle.querySelector('i')) {{
                    menuToggle.querySelector('i').className = 'fas fa-times';
                }}
            }}
        }}
        
        if (menuToggle && mainNav) {{
            // Toggle do menu
            menuToggle.addEventListener('click', (e) => {{
                e.stopPropagation();
                const isVisible = mainNav.classList.contains('active');
                if (isVisible) {{
                    closeMenu();
                }} else {{
                    openMenu();
                }}
            }});
            
            // Fechar menu ao clicar em qualquer link (exceto dropdown)
            mainNav.querySelectorAll('a').forEach(link => {{
                link.addEventListener('click', () => {{
                    // Só fecha se for um link normal, não do dropdown
                    if (!link.closest('.menu-contato-dropdown')) {{
                        closeMenu();
                    }}
                }});
            }});
            
            // Fechar menu ao clicar fora dele
            document.addEventListener('click', (e) => {{
                const isClickInsideMenu = mainNav.contains(e.target);
                const isClickOnToggle = menuToggle.contains(e.target);
                
                if (!isClickInsideMenu && !isClickOnToggle && mainNav.classList.contains('active')) {{
                    closeMenu();
                }}
            }});
            
            // Fechar menu com tecla ESC
            document.addEventListener('keydown', (e) => {{
                if (e.key === 'Escape' && mainNav.classList.contains('active')) {{
                    closeMenu();
                }}
            }});
        }}

        // Dropdown de contato
        const contatoToggle = document.querySelector('.contato-dropbtn');
        const contatoSubmenu = document.querySelector('#contato-submenu');
        if (contatoToggle && contatoSubmenu) {{
            contatoToggle.addEventListener('click', (e) => {{
                e.stopPropagation();
                const isExpanded = contatoSubmenu.classList.toggle('active');
                contatoToggle.setAttribute('aria-expanded', isExpanded);
                contatoToggle.classList.toggle('active');
            }});
            
            // Fechar dropdown ao clicar em um link dele
            contatoSubmenu.querySelectorAll('a').forEach(link => {{
                link.addEventListener('click', () => {{
                    contatoSubmenu.classList.remove('active');
                    contatoToggle.setAttribute('aria-expanded', 'false');
                    contatoToggle.classList.remove('active');
                    closeMenu(); // Também fecha o menu principal
                }});
            }});
        }}

        const faqToggle = document.getElementById('faq-toggle');
        const faqList = document.getElementById('faq-list');
        if (faqToggle && faqList) {{
            faqToggle.addEventListener('click', () => {{
                const isExpanded = faqToggle.getAttribute('aria-expanded') === 'true';
                faqToggle.setAttribute('aria-expanded', !isExpanded);
                faqList.classList.toggle('open');
                faqToggle.classList.toggle('open');
            }});
        }}
    </script>
    
    <!-- Preloader Script -->
    <script>
        // Esconde o preloader quando a página carregar completamente
        window.addEventListener('load', function() {{
            const loadingSpinner = document.getElementById('loading-spinner');
            if (loadingSpinner) {{
                loadingSpinner.classList.add('hidden');
                // Remove o preloader do DOM após a animação
                setTimeout(() => {{
                    loadingSpinner.style.display = 'none';
                }}, 500);
            }}
        }});
    </script>
    
    <a href="https://wa.me/5521985160897?text=Ol%C3%A1!%20Tenho%20interesse%20no%20Cordyceps%20da%20Neuro%20Lions." class="whatsapp-flutuante" target="_blank" rel="noopener" aria-label="Fale conosco pelo WhatsApp">
        <i class="fab fa-whatsapp"></i>
    </a>
</body>
</html>"""

def salvar_html(nome_arquivo, conteudo_html):
    with open(f"cordyceps-{nome_arquivo}.html", "w", encoding="utf-8") as f:
        f.write(conteudo_html)

# === AUTENTICAÇÃO COM GOOGLE SHEETS ===
escopo = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
credenciais = ServiceAccountCredentials.from_json_keyfile_name("credenciais.json", escopo)
cliente = gspread.authorize(credenciais)

planilha = cliente.open("automacao-sistema")
aba = planilha.worksheet("Página1")

# === LOOP PRINCIPAL ===
palavras = aba.col_values(1)[0:]  # Ignora o cabeçalho

for palavra in palavras:
    try:
        print(f"\n📄 Gerando página para: {palavra}")

        nome_arquivo = formatar_nome_arquivo(palavra)
        conteudo_html = criar_pagina_html(palavra, nome_arquivo)
        salvar_html(nome_arquivo, conteudo_html)

        print(f"✅ Página gerada: cordyceps-{nome_arquivo}.html")
    except Exception as e:
        print(f"❌ Erro ao processar '{palavra}': {e}") 