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
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0, user-scalable=yes">
    <meta name="theme-color" content="#0F172A">
    <meta name="format-detection" content="telephone=yes">
    <meta name="mobile-web-app-capable" content="yes">
    <meta name="mobile-web-app-status-bar-style" content="default">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-status-bar-style" content="default">
    <meta name="apple-mobile-web-app-title" content="Zero Grau">
    <meta name="application-name" content="Zero Grau">
    <meta name="msapplication-TileColor" content="#0F172A">
    <meta name="msapplication-tap-highlight" content="no">
    
    <title>Instalação de Ar Condicionado Profissional em {palavra_chave} | Zero Grau Refrigeração</title>
    <meta name="description" content="Instalação de ar condicionado residencial e comercial em {palavra_chave}. Técnicos certificados, garantia de 2 anos e atendimento rápido. Todas as marcas e modelos.">
    <meta name="keywords" content="instalação ar condicionado {palavra_chave}, instalação split {palavra_chave}, instalação ar condicionado residencial {palavra_chave}, instalação ar condicionado comercial {palavra_chave}, técnico ar condicionado {palavra_chave}">
    
    <!-- Preload de recursos críticos otimizado -->
    <link rel="preload" href="style.css" as="style" fetchpriority="high">
    <link rel="preload" href="subpaginas.css" as="style">
    <link rel="preload" href="js/main.js" as="script">
    <link rel="preload" href="imagens/logo-zero-grau.webp" as="image" fetchpriority="high">
    <link rel="preload" href="imagens/instalacao-ar-condicionado.webp" as="image">
    <link rel="preload" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" as="style">
    
    <!-- DNS Prefetch -->
    <link rel="dns-prefetch" href="//fonts.googleapis.com">
    <link rel="dns-prefetch" href="//fonts.gstatic.com">
    <link rel="dns-prefetch" href="//cdnjs.cloudflare.com">
    <link rel="dns-prefetch" href="//wa.me">
    
    <!-- Preconnect -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link rel="preconnect" href="https://cdnjs.cloudflare.com">
    
    <!-- CSS -->
    <link rel="stylesheet" href="style.css">
    <link rel="stylesheet" href="subpaginas.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    
    <style>
    /* Mobile Critical CSS */
    @media (max-width: 767px) {{
        .container {{ padding: 0 1rem; }}
        .section-header h2 {{ font-size: 1.8rem; line-height: 1.2; }}
        .section-header p {{ font-size: 0.95rem; margin-bottom: 1.5rem; }}
        img {{ max-width: 100%; height: auto; object-fit: contain; }}
    }}
    @media (max-width: 480px) {{
        .container {{ padding: 0 0.75rem; }}
        .section-header h2 {{ font-size: 1.6rem; }}
        .section-header p {{ font-size: 0.9rem; }}
    }}
    /* Smooth scrolling */
    html {{ scroll-behavior: smooth; }}
    /* Touch improvements */
    a, button {{ -webkit-tap-highlight-color: rgba(59, 130, 246, 0.2); }}
    </style>
    
    <style>
    /* Touch device optimizations */
    @media (hover: none) and (pointer: coarse) {{
        .service-card:hover {{ transform: none; }}
        .service-card:active {{ transform: scale(0.98); }}
        .btn:hover {{ transform: none; }}
        .btn:active {{ transform: scale(0.96); }}
    }}
    
    /* High DPI displays */
    @media (-webkit-min-device-pixel-ratio: 2), (min-resolution: 192dpi) {{
        .logo, .service-image img {{ image-rendering: -webkit-optimize-contrast; }}
    }}
    </style>
    <link rel="icon" type="image/png" href="imagens/favicon.png">
</head>
<body>
    <!-- Pré-loader -->
    <div id="preloader">
        <div class="spinner"></div>
        <img src="imagens/logo-zero-grau.webp" alt="Logo Zero Grau Refrigeração - Especialistas em instalação de ar condicionado em {palavra_chave}" class="preloader-logo">
    </div>

    <!-- Skip Link para Acessibilidade -->
    <a href="#main-content" class="skip-link">Pular para o conteúdo principal</a>

    <!-- Top Bar -->
    <div class="top-bar">
        <div class="container">
            <div class="top-bar-content">
                <div class="top-bar-left">
                    <span class="top-bar-text">
                        <i class="fas fa-star" aria-hidden="true"></i>
                        Especialistas em Refrigeração há mais de 10 anos em {palavra_chave}!
                    </span>
                </div>
                <div class="top-bar-right">
                    <span class="top-bar-text">
                        <i class="fas fa-clock" aria-hidden="true"></i>
                        Chegamos em 30 minutos em {palavra_chave}
                    </span>
                </div>
            </div>
        </div>
    </div>

    <!-- Header -->
    <header class="header" role="banner">
        <nav class="navbar" role="navigation" aria-label="Navegação principal">
            <div class="nav-brand">
                <img src="imagens/logo-zero-grau.webp" alt="Zero Grau Refrigeração - Especialistas em instalação de ar condicionado em {palavra_chave}" class="logo" width="150" height="40" loading="eager">
                <span class="brand-text">Zero Grau</span>
            </div>
            
            <ul class="nav-menu" id="nav-menu" role="menubar">
                <li role="none"><a href="index.html#inicio" class="nav-link" role="menuitem">Início</a></li>
                <li role="none"><a href="index.html#servicos" class="nav-link" role="menuitem">Serviços</a></li>
                <li role="none"><a href="index.html#sobre" class="nav-link" role="menuitem">Sobre</a></li>
                <li role="none"><a href="index.html#contato" class="nav-link" role="menuitem">Contato</a></li>
            </ul>
            
            <div class="nav-actions">
                <div class="contact-section desktop-contact-buttons" style="display: flex; align-items: center; gap: 1rem;">
                    <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20solicitar%20um%20orçamento%20para%20instalação%20de%20ar%20condicionado%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-call" aria-label="Contato via WhatsApp para instalação de ar condicionado em {palavra_chave}" style="background: #25D366; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
                        <i class="fab fa-whatsapp" style="margin-right: 8px;"></i> WhatsApp
                    </a>
                    <a href="tel:+5543991869631" class="phone-number" aria-label="Ligar para (43) 99186-9631 - Instalação de ar condicionado em {palavra_chave}" style="background: #2156e6; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
                        <i class="fas fa-phone" style="margin-right: 8px;"></i> (43) 99186-9631
                    </a>
                </div>
                <button class="menu-toggle" id="menu-toggle" aria-label="Abrir menu de navegação" aria-expanded="false" aria-controls="nav-menu">
                    <span></span>
                    <span></span>
                    <span></span>
                </button>
            </div>
        </nav>
    </header>

    <main id="main-content" class="pagina-servico">
        <!-- Conteúdo Principal -->
        <section class="servico-conteudo" id="servicos">
            <div class="container">
                <div class="servico-grid-layout">
                    <div class="servico-descricao">
                        <h1>Instalação de Ar Condicionado Profissional em {palavra_chave}</h1>
                        
                        <p class="texto-destaque">
                            <strong>Instalação profissional de ar condicionado em {palavra_chave} com qualidade garantida!</strong> Realizamos instalação de ar condicionado residencial e comercial há mais de 10 anos, garantindo máxima eficiência energética, conforto térmico e durabilidade do equipamento. Atendemos todos os tipos: split, multi-split, cassete, piso-teto e centrais.
                        </p>
                        
                        <div class="alerta-importante">
                            <i class="fas fa-exclamation-triangle"></i>
                            <div>
                                <h4>Precisa instalar ar condicionado em {palavra_chave}?</h4>
                                <p>Instalação profissional garante economia de energia, conforto e durabilidade. <strong>Não arrisque com amadores!</strong> A instalação correta evita problemas futuros e garante o funcionamento perfeito.</p>
                            </div>
                        </div>
                        
                        <h3>Nossos Serviços de Instalação em {palavra_chave}</h3>
                        <div class="problemas-grid">
                            <div class="problema-item">
                                <i class="fas fa-home"></i>
                                <div>
                                    <strong>Instalação Residencial</strong>
                                    <p>Split, multi-split e sistemas residenciais com projeto personalizado para sua casa em {palavra_chave}</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-building"></i>
                                <div>
                                    <strong>Instalação Comercial</strong>
                                    <p>Sistemas comerciais, cassete, piso-teto e centrais para empresas em {palavra_chave}</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-tools"></i>
                                <div>
                                    <strong>Projeto e Dimensionamento</strong>
                                    <p>Cálculo preciso da capacidade necessária para seu ambiente em {palavra_chave}</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-bolt"></i>
                                <div>
                                    <strong>Instalação Elétrica</strong>
                                    <p>Dimensionamento e instalação da parte elétrica conforme normas técnicas</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-thermometer-half"></i>
                                <div>
                                    <strong>Teste e Comissionamento</strong>
                                    <p>Testes completos para garantir funcionamento perfeito do sistema</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-shield-alt"></i>
                                <div>
                                    <strong>Garantia de 2 Anos</strong>
                                    <p>Cobertura completa em instalação e funcionamento do equipamento</p>
                                </div>
                            </div>
                        </div>

                        <div class="secao-vantagens">
                            <h3>Por que Escolher a Zero Grau para Instalação em {palavra_chave}?</h3>
                            <div class="vantagens-grid">
                                <div class="vantagem-item">
                                    <i class="fas fa-search-plus"></i>
                                    <h4>Projeto Personalizado</h4>
                                    <p>Análise completa do ambiente para dimensionamento correto do sistema em {palavra_chave}</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-certificate"></i>
                                    <h4>Técnicos Certificados</h4>
                                    <p>Equipe especializada com certificações das principais marcas do mercado</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-clock"></i>
                                    <h4>Atendimento Rápido</h4>
                                    <p>Instalação em até 24h após a aprovação do projeto em {palavra_chave}</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-shield-alt"></i>
                                    <h4>Garantia Estendida</h4>
                                    <p>2 anos de garantia em instalação e funcionamento do equipamento</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-leaf"></i>
                                    <h4>Eficiência Energética</h4>
                                    <p>Instalação otimizada para máxima economia de energia em {palavra_chave}</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-tags"></i>
                                    <h4>Preço Justo</h4>
                                    <p>Orçamento transparente com os melhores preços da região de {palavra_chave}</p>
                                </div>
                            </div>
                        </div>
                        
                        <h3>Nossos Serviços de Instalação Incluem:</h3>
                        <div class="servicos-inclusos">
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Visita Técnica Gratuita</strong>
                                    <p>Avaliação completa do local e dimensionamento do sistema</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Projeto Técnico</strong>
                                    <p>Documentação completa com layout e especificações</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Instalação Completa</strong>
                                    <p>Montagem, conexões elétricas e refrigeração</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Testes e Ajustes</strong>
                                    <p>Verificação completa do funcionamento</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Orientações de Uso</strong>
                                    <p>Instruções para uso correto e manutenção</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Garantia de 2 Anos</strong>
                                    <p>Cobertura completa em instalação e funcionamento</p>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="servico-imagem">
                        <img src="imagens/instalacao-ar-condicionado.webp" alt="Instalação profissional de ar condicionado em {palavra_chave} - Zero Grau Refrigeração" loading="lazy">
                        <div class="cta-overlay">
                            <h3>Precisa de Instalação em {palavra_chave}?</h3>
                            <p>Solicite um orçamento gratuito agora mesmo!</p>
                            <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20solicitar%20um%20orçamento%20para%20instalação%20de%20ar%20condicionado%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-whatsapp">
                                <i class="fab fa-whatsapp"></i> Solicitar Orçamento
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>

    <footer class="footer" role="contentinfo">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>Zero Grau Refrigeração</h3>
                    <p>Especialistas em instalação de ar condicionado em {palavra_chave} há mais de 10 anos. Qualidade, confiança e garantia em todos os nossos serviços.</p>
                </div>
                <div class="footer-section">
                    <h4>Contato</h4>
                    <p><i class="fas fa-phone"></i> (43) 99186-9631</p>
                    <p><i class="fas fa-envelope"></i> contato@zerograurefrigeracao.com.br</p>
                    <p><i class="fas fa-map-marker-alt"></i> Atendimento em {palavra_chave} e região</p>
                </div>
                <div class="footer-section">
                    <h4>Serviços</h4>
                    <ul>
                        <li><a href="servico-instalacao-ar-condicionado.html">Instalação de Ar Condicionado</a></li>
                        <li><a href="servico-manutencao-ar-condicionado.html">Manutenção de Ar Condicionado</a></li>
                        <li><a href="servico-conserto-geladeiras.html">Conserto de Geladeiras</a></li>
                        <li><a href="servico-refrigeracao-industrial.html">Refrigeração Industrial</a></li>
                    </ul>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2024 Zero Grau Refrigeração. Todos os direitos reservados.</p>
                <div class="footer-legal">
                    <a href="politica-privacidade.html">Política de Privacidade</a>
                    <span class="separator">|</span>
                    <a href="termos-uso.html">Termos de Uso</a>
                </div>
            </div>
        </div>
    </footer>

    <script src="js/main.js"></script>
    <script>
        // Preloader
        window.addEventListener('load', function() {{
            const preloader = document.getElementById('preloader');
            if (preloader) {{
                preloader.style.opacity = '0';
                preloader.style.visibility = 'hidden';
                setTimeout(() => {{
                    preloader.style.display = 'none';
                }}, 400);
            }}
        }});
    </script>
</body>
</html>"""

def salvar_html(nome_arquivo, conteudo_html):
    with open(f"instalacao-ar-condicionado-{nome_arquivo}.html", "w", encoding="utf-8") as f:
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
        print(f"\\n📄 Gerando página para: {{palavra}}")

        nome_arquivo = formatar_nome_arquivo(palavra)
        conteudo_html = criar_pagina_html(palavra, nome_arquivo)
        salvar_html(nome_arquivo, conteudo_html)

        print(f"✅ Página gerada: instalacao-ar-condicionado-{{nome_arquivo}}.html")
    except Exception as e:
        print(f"❌ Erro ao processar '{{palavra}}': {{e}}") 