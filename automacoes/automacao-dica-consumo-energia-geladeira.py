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
    
    <title>Dicas para Reduzir Consumo de Energia da Geladeira em {palavra_chave} | Zero Grau Refrigeração</title>
    <meta name="description" content="Dicas essenciais para reduzir o consumo de energia da geladeira em {palavra_chave}. Como economizar energia, manutenção preventiva e dicas de uso eficiente. Especialistas em refrigeração.">
    <meta name="keywords" content="consumo energia geladeira {palavra_chave}, economia energia geladeira {palavra_chave}, dicas geladeira {palavra_chave}, manutenção geladeira {palavra_chave}, eficiência energética {palavra_chave}">
    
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
        <img src="imagens/logo-zero-grau.webp" alt="Logo Zero Grau Refrigeração - Especialistas em economia de energia de geladeiras em {palavra_chave}" class="preloader-logo">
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
                        Atendimento Rápido em {palavra_chave}
                    </span>
                </div>
            </div>
        </div>
    </div>

    <!-- Header -->
    <header class="header" role="banner">
        <nav class="navbar" role="navigation" aria-label="Navegação principal">
            <div class="nav-brand">
                <img src="imagens/logo-zero-grau.webp" alt="Zero Grau Refrigeração - Especialistas em economia de energia de geladeiras em {palavra_chave}" class="logo" width="150" height="40" loading="eager">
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
                    <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20saber%20mais%20sobre%20economia%20de%20energia%20de%20geladeiras%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-call" aria-label="Contato via WhatsApp para economia de energia de geladeiras em {palavra_chave}" style="background: #25D366; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
                        <i class="fab fa-whatsapp" style="margin-right: 8px;"></i> WhatsApp
                    </a>
                    <a href="tel:+5543991869631" class="phone-number" aria-label="Ligar para (43) 99186-9631 - Economia de energia de geladeiras em {palavra_chave}" style="background: #2156e6; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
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
                        <h1>Dicas para Reduzir Consumo de Energia da Geladeira em {palavra_chave}</h1>
                        
                        <p class="texto-destaque">
                            <strong>Dicas essenciais para economizar energia com sua geladeira em {palavra_chave}!</strong> A geladeira é um dos eletrodomésticos que mais consome energia em casa. Com algumas dicas simples, você pode reduzir significativamente o consumo e economizar na conta de luz.
                        </p>
                        
                        <div class="alerta-importante">
                            <i class="fas fa-lightbulb"></i>
                            <div>
                                <h4>Quer reduzir o consumo de energia da sua geladeira em {palavra_chave}?</h4>
                                <p>A geladeira representa até 30% do consumo de energia residencial. <strong>Não desperdice energia desnecessariamente!</strong> Siga nossas dicas e economize na conta de luz.</p>
                            </div>
                        </div>
                        
                        <h3>Principais Dicas para Economizar Energia em {palavra_chave}</h3>
                        <div class="problemas-grid">
                            <div class="problema-item">
                                <i class="fas fa-thermometer-half"></i>
                                <div>
                                    <strong>Temperatura Adequada</strong>
                                    <p>Mantenha a geladeira entre 2°C e 4°C e o freezer em -18°C</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-door-open"></i>
                                <div>
                                    <strong>Evite Abrir Demais</strong>
                                    <p>Abra a porta apenas quando necessário e feche rapidamente</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-broom"></i>
                                <div>
                                    <strong>Limpeza Regular</strong>
                                    <p>Mantenha as borrachas de vedação limpas e em bom estado</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-snowflake"></i>
                                <div>
                                    <strong>Descongele Regularmente</strong>
                                    <p>Evite acúmulo de gelo que aumenta o consumo</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-sun"></i>
                                <div>
                                    <strong>Localização Adequada</strong>
                                    <p>Mantenha longe de fontes de calor como fogão e sol</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-tools"></i>
                                <div>
                                    <strong>Manutenção Preventiva</strong>
                                    <p>Faça manutenção regular para manter a eficiência</p>
                                </div>
                            </div>
                        </div>

                        <div class="secao-vantagens">
                            <h3>Benefícios da Economia de Energia em {palavra_chave}</h3>
                            <div class="vantagens-grid">
                                <div class="vantagem-item">
                                    <i class="fas fa-dollar-sign"></i>
                                    <h4>Redução de Custos</h4>
                                    <p>Economia significativa na conta de energia elétrica</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-leaf"></i>
                                    <h4>Sustentabilidade</h4>
                                    <p>Contribuição para a preservação do meio ambiente</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-clock"></i>
                                    <h4>Maior Durabilidade</h4>
                                    <p>Equipamento dura mais tempo com uso eficiente</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-shield-alt"></i>
                                    <h4>Melhor Conservação</h4>
                                    <p>Alimentos conservados por mais tempo</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-heart"></i>
                                    <h4>Menos Manutenção</h4>
                                    <p>Reduz a necessidade de reparos frequentes</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-star"></i>
                                    <h4>Eficiência Energética</h4>
                                    <p>Melhor aproveitamento da energia consumida</p>
                                </div>
                            </div>
                        </div>
                        
                        <h3>Dicas Específicas para {palavra_chave}:</h3>
                        <div class="servicos-inclusos">
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Análise do Clima Local</strong>
                                    <p>Considere as características climáticas de {palavra_chave} no uso da geladeira</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Organização Adequada</strong>
                                    <p>Organize os alimentos para facilitar o acesso e reduzir tempo com a porta aberta</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Verificação de Vazamentos</strong>
                                    <p>Verifique regularmente se há vazamentos de gás refrigerante</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Limpeza dos Condensadores</strong>
                                    <p>Mantenha os condensadores limpos para melhor eficiência</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Monitoramento de Temperatura</strong>
                                    <p>Use termômetros para monitorar a temperatura interna</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Manutenção Profissional</strong>
                                    <p>Agende manutenções preventivas com técnicos especializados</p>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="servico-imagem">
                        <img src="imagens/geladeira.webp" alt="Dicas para reduzir consumo de energia da geladeira em {palavra_chave} - Zero Grau Refrigeração" loading="lazy">
                        <div class="cta-overlay">
                            <h3>Precisa de Ajuda com sua Geladeira em {palavra_chave}?</h3>
                            <p>Entre em contato conosco para uma manutenção preventiva!</p>
                            <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20saber%20mais%20sobre%20economia%20de%20energia%20de%20geladeiras%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-whatsapp">
                                <i class="fab fa-whatsapp"></i> Solicitar Manutenção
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
                    <p>Especialistas em economia de energia de geladeiras em {palavra_chave} há mais de 10 anos. Qualidade, confiança e garantia em todos os nossos serviços.</p>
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
    with open(f"dica-consumo-energia-geladeira-{nome_arquivo}.html", "w", encoding="utf-8") as f:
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

        print(f"✅ Página gerada: dica-consumo-energia-geladeira-{{nome_arquivo}}.html")
    except Exception as e:
        print(f"❌ Erro ao processar '{{palavra}}': {{e}}") 