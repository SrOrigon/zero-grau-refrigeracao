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
    
    <title>Sinais de que seu Ar Condicionado Precisa de Manutenção em {palavra_chave} | Zero Grau Refrigeração</title>
    <meta name="description" content="Sinais de que seu ar condicionado precisa de manutenção em {palavra_chave}. Como identificar problemas, quando chamar um técnico e manutenção preventiva. Especialistas em ar condicionado.">
    <meta name="keywords" content="sinais ar condicionado {palavra_chave}, manutenção ar condicionado {palavra_chave}, problemas ar condicionado {palavra_chave}, conserto ar condicionado {palavra_chave}, técnico ar condicionado {palavra_chave}">
    
    <link rel="stylesheet" href="style.css">
    <link rel="stylesheet" href="subpaginas.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="icon" type="image/png" href="imagens/favicon.png">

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
        </head>
<body>
    <!-- Pré-loader -->
    <div id="preloader">
        <div class="spinner"></div>
        <img src="imagens/logo-zero-grau.webp" alt="Logo Zero Grau Refrigeração - Especialistas em manutenção de ar condicionado em {palavra_chave}" class="preloader-logo">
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
                        Atendimento 24h em {palavra_chave}
                    </span>
                </div>
            </div>
        </div>
    </div>

    <!-- Header -->
    <header class="header" role="banner">
        <nav class="navbar" role="navigation" aria-label="Navegação principal">
            <div class="nav-brand">
                <img src="imagens/logo-zero-grau.webp" alt="Zero Grau Refrigeração - Especialistas em manutenção de ar condicionado em {palavra_chave}" class="logo" width="150" height="40" loading="eager">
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
                    <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20saber%20mais%20sobre%20manutenção%20de%20ar%20condicionado%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-call" aria-label="Contato via WhatsApp para manutenção de ar condicionado em {palavra_chave}" style="background: #25D366; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
                        <i class="fab fa-whatsapp" style="margin-right: 8px;"></i> WhatsApp
                    </a>
                    <a href="tel:+5543991869631" class="phone-number" aria-label="Ligar para (43) 99186-9631 - Manutenção de ar condicionado em {palavra_chave}" style="background: #2156e6; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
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
                        <h1>Sinais de que seu Ar Condicionado Precisa de Manutenção em {palavra_chave}</h1>
                        
                        <p class="texto-destaque">
                            <strong>Identifique os sinais de que seu ar condicionado precisa de manutenção em {palavra_chave}!</strong> O ar condicionado é essencial para o conforto, especialmente no clima de {palavra_chave}. Conheça os sinais de alerta e quando chamar um técnico especializado.
                        </p>
                        
                        <div class="alerta-importante">
                            <i class="fas fa-exclamation-triangle"></i>
                            <div>
                                <h4>Seu ar condicionado está apresentando problemas em {palavra_chave}?</h4>
                                <p>Problemas no ar condicionado podem comprometer o conforto e aumentar o consumo de energia. <strong>Não ignore os sinais!</strong> A manutenção preventiva evita problemas maiores.</p>
                            </div>
                        </div>
                        
                        <h3>Principais Sinais de Problemas em {palavra_chave}</h3>
                        <div class="problemas-grid">
                            <div class="problema-item">
                                <i class="fas fa-thermometer-half"></i>
                                <div>
                                    <strong>Ar Quente</strong>
                                    <p>O ar condicionado não está resfriando adequadamente</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-volume-up"></i>
                                <div>
                                    <strong>Barulhos Estranhos</strong>
                                    <p>Ruídos incomuns durante o funcionamento</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-tint"></i>
                                <div>
                                    <strong>Vazamento de Água</strong>
                                    <p>Gotejamento ou vazamento de água do equipamento</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-wind"></i>
                                <div>
                                    <strong>Mau Cheiro</strong>
                                    <p>Odor desagradável no ar que sai do equipamento</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-bolt"></i>
                                <div>
                                    <strong>Alto Consumo</strong>
                                    <p>Aumento significativo no consumo de energia</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-exclamation-circle"></i>
                                <div>
                                    <strong>Luzes de Alerta</strong>
                                    <p>Indicadores de erro ou luzes piscando</p>
                                </div>
                            </div>
                        </div>

                        <div class="secao-vantagens">
                            <h3>Por que Fazer Manutenção Preventiva em {palavra_chave}?</h3>
                            <div class="vantagens-grid">
                                <div class="vantagem-item">
                                    <i class="fas fa-dollar-sign"></i>
                                    <h4>Economia de Energia</h4>
                                    <p>Equipamento bem mantido consome menos energia</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-clock"></i>
                                    <h4>Maior Durabilidade</h4>
                                    <p>Previne desgaste prematuro dos componentes</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-shield-alt"></i>
                                    <h4>Melhor Qualidade do Ar</h4>
                                    <p>Filtros limpos garantem ar mais saudável</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-snowflake"></i>
                                    <h4>Refrigeração Eficiente</h4>
                                    <p>Mantém a capacidade de resfriamento ideal</p>
                                </div>
                                <div class="fas fa-heart"></i>
                                    <h4>Prevenção de Problemas</h4>
                                    <p>Evita quebras e reparos caros</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-star"></i>
                                    <h4>Conforto Garantido</h4>
                                    <p>Funcionamento perfeito para seu conforto</p>
                                </div>
                            </div>
                        </div>
                        
                        <h3>Quando Chamar um Técnico em {palavra_chave}:</h3>
                        <div class="servicos-inclusos">
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Manutenção Preventiva</strong>
                                    <p>Agende manutenção a cada 6 meses para evitar problemas</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Problemas de Refrigeração</strong>
                                    <p>Quando o ar não está resfriando adequadamente</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Vazamentos</strong>
                                    <p>Se houver vazamento de água ou gás refrigerante</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Barulhos Estranhos</strong>
                                    <p>Quando o equipamento faz ruídos incomuns</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Mau Cheiro</strong>
                                    <p>Se o ar que sai tem odor desagradável</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Alto Consumo</strong>
                                    <p>Quando o consumo de energia aumenta significativamente</p>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="servico-imagem">
                        <img src="imagens/ar-condicionado.webp" alt="Sinais de que seu ar condicionado precisa de manutenção em {palavra_chave} - Zero Grau Refrigeração" loading="lazy">
                        <div class="cta-overlay">
                            <h3>Precisa de Manutenção de Ar Condicionado em {palavra_chave}?</h3>
                            <p>Entre em contato conosco para uma avaliação gratuita!</p>
                            <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20saber%20mais%20sobre%20manutenção%20de%20ar%20condicionado%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-whatsapp">
                                <i class="fab fa-whatsapp"></i> Solicitar Avaliação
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
                    <p>Especialistas em manutenção de ar condicionado em {palavra_chave} há mais de 10 anos. Qualidade, confiança e garantia em todos os nossos serviços.</p>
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
    with open(f"dica-sinais-ar-condicionado-{nome_arquivo}.html", "w", encoding="utf-8") as f:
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

        print(f"✅ Página gerada: dica-sinais-ar-condicionado-{{nome_arquivo}}.html")
    except Exception as e:
        print(f"❌ Erro ao processar '{{palavra}}': {{e}}") 