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
    
    <title>Dicas de Climatização Comercial em {palavra_chave} | Zero Grau Refrigeração</title>
    <meta name="description" content="Dicas essenciais de climatização comercial em {palavra_chave}. Como escolher o sistema ideal, manutenção preventiva e economia de energia. Especialistas em climatização comercial.">
    <meta name="keywords" content="dicas climatização comercial {palavra_chave}, climatização comercial {palavra_chave}, ar condicionado comercial {palavra_chave}, economia energia {palavra_chave}, manutenção climatização {palavra_chave}">
    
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
        <img src="imagens/logo-zero-grau.webp" alt="Logo Zero Grau Refrigeração - Especialistas em climatização comercial em {palavra_chave}" class="preloader-logo">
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
                <img src="imagens/logo-zero-grau.webp" alt="Zero Grau Refrigeração - Especialistas em climatização comercial em {palavra_chave}" class="logo" width="150" height="40" loading="eager">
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
                    <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20saber%20mais%20sobre%20climatização%20comercial%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-call" aria-label="Contato via WhatsApp para climatização comercial em {palavra_chave}" style="background: #25D366; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
                        <i class="fab fa-whatsapp" style="margin-right: 8px;"></i> WhatsApp
                    </a>
                    <a href="tel:+5543991869631" class="phone-number" aria-label="Ligar para (43) 99186-9631 - Climatização comercial em {palavra_chave}" style="background: #2156e6; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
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
                        <h1>Dicas de Climatização Comercial em {palavra_chave}</h1>
                        
                        <p class="texto-destaque">
                            <strong>Dicas essenciais para climatização comercial em {palavra_chave}!</strong> A climatização comercial é fundamental para o conforto dos clientes e funcionários, além de ser essencial para a conservação de produtos. Conheça as melhores práticas para otimizar seu sistema de climatização.
                        </p>
                        
                        <div class="alerta-importante">
                            <i class="fas fa-lightbulb"></i>
                            <div>
                                <h4>Quer otimizar sua climatização comercial em {palavra_chave}?</h4>
                                <p>A climatização adequada aumenta a produtividade e satisfação dos clientes. <strong>Não deixe o conforto térmico comprometer seu negócio!</strong> Siga nossas dicas e garanta o melhor ambiente.</p>
                            </div>
                        </div>
                        
                        <h3>Principais Dicas para Climatização Comercial em {palavra_chave}</h3>
                        <div class="problemas-grid">
                            <div class="problema-item">
                                <i class="fas fa-search"></i>
                                <div>
                                    <strong>Dimensionamento Correto</strong>
                                    <p>Escolha equipamentos adequados ao tamanho do ambiente</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-thermometer-half"></i>
                                <div>
                                    <strong>Temperatura Ideal</strong>
                                    <p>Mantenha temperatura entre 22°C e 24°C para conforto</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-broom"></i>
                                <div>
                                    <strong>Manutenção Regular</strong>
                                    <p>Faça limpeza e manutenção preventiva mensal</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-leaf"></i>
                                <div>
                                    <strong>Economia de Energia</strong>
                                    <p>Use equipamentos com alta eficiência energética</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-shield-alt"></i>
                                <div>
                                    <strong>Qualidade do Ar</strong>
                                    <p>Mantenha filtros limpos para melhor qualidade do ar</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-clock"></i>
                                <div>
                                    <strong>Programação Inteligente</strong>
                                    <p>Use termostatos programáveis para economia</p>
                                </div>
                            </div>
                        </div>

                        <div class="secao-vantagens">
                            <h3>Benefícios da Climatização Adequada em {palavra_chave}</h3>
                            <div class="vantagens-grid">
                                <div class="vantagem-item">
                                    <i class="fas fa-users"></i>
                                    <h4>Conforto dos Clientes</h4>
                                    <p>Ambiente agradável aumenta a satisfação e permanência</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-chart-line"></i>
                                    <h4>Maior Produtividade</h4>
                                    <p>Funcionários mais confortáveis trabalham melhor</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-leaf"></i>
                                    <h4>Economia de Energia</h4>
                                    <p>Sistemas otimizados reduzem custos operacionais</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-shield-alt"></i>
                                    <h4>Conservação de Produtos</h4>
                                    <p>Temperatura adequada preserva mercadorias</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-heart"></i>
                                    <h4>Saúde e Bem-estar</h4>
                                    <p>Qualidade do ar melhora a saúde de todos</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-tags"></i>
                                    <h4>Valorização do Imóvel</h4>
                                    <p>Sistema bem mantido valoriza o estabelecimento</p>
                                </div>
                            </div>
                        </div>
                        
                        <h3>Dicas Específicas para {palavra_chave}:</h3>
                        <div class="servicos-inclusos">
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Análise do Clima Local</strong>
                                    <p>Considere as características climáticas de {palavra_chave} na escolha do sistema</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Dimensionamento Preciso</strong>
                                    <p>Calcule a capacidade necessária baseada no tamanho e uso do ambiente</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Instalação Profissional</strong>
                                    <p>Sempre contrate técnicos especializados para instalação</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Manutenção Preventiva</strong>
                                    <p>Agende manutenções regulares para evitar problemas</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Monitoramento Contínuo</strong>
                                    <p>Acompanhe o funcionamento e consumo de energia</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Atualização Tecnológica</strong>
                                    <p>Considere equipamentos modernos para maior eficiência</p>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="servico-imagem">
                        <img src="imagens/ambiente-climatizado.webp" alt="Dicas de climatização comercial em {palavra_chave} - Zero Grau Refrigeração" loading="lazy">
                        <div class="cta-overlay">
                            <h3>Precisa de Ajuda com Climatização em {palavra_chave}?</h3>
                            <p>Entre em contato conosco para uma consultoria gratuita!</p>
                            <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20saber%20mais%20sobre%20climatização%20comercial%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-whatsapp">
                                <i class="fab fa-whatsapp"></i> Solicitar Consultoria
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
                    <p>Especialistas em climatização comercial em {palavra_chave} há mais de 10 anos. Qualidade, confiança e garantia em todos os nossos serviços.</p>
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
    with open(f"dica-climatizacao-comercial-{nome_arquivo}.html", "w", encoding="utf-8") as f:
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

        print(f"✅ Página gerada: dica-climatizacao-comercial-{{nome_arquivo}}.html")
    except Exception as e:
        print(f"❌ Erro ao processar '{{palavra}}': {{e}}") 