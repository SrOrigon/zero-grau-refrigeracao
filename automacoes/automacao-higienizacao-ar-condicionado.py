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
    
    <title>Higienização de Ar Condicionado Profissional em {palavra_chave} | Zero Grau Refrigeração</title>
    <meta name="description" content="Higienização de ar condicionado em {palavra_chave} com produtos profissionais. Limpeza completa de filtros, evaporador e sistema de drenagem. Técnicos certificados e garantia.">
    <meta name="keywords" content="higienização ar condicionado {palavra_chave}, limpeza ar condicionado {palavra_chave}, limpeza filtros ar condicionado {palavra_chave}, desinfecção ar condicionado {palavra_chave}, limpeza evaporador {palavra_chave}">
    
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
        <img src="imagens/logo-zero-grau.webp" alt="Logo Zero Grau Refrigeração - Especialistas em higienização de ar condicionado em {palavra_chave}" class="preloader-logo">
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
                <img src="imagens/logo-zero-grau.webp" alt="Zero Grau Refrigeração - Especialistas em higienização de ar condicionado em {palavra_chave}" class="logo" width="150" height="40" loading="eager">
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
                    <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20solicitar%20um%20orçamento%20para%20higienização%20de%20ar%20condicionado%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-call" aria-label="Contato via WhatsApp para higienização de ar condicionado em {palavra_chave}" style="background: #25D366; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
                        <i class="fab fa-whatsapp" style="margin-right: 8px;"></i> WhatsApp
                    </a>
                    <a href="tel:+5543991869631" class="phone-number" aria-label="Ligar para (43) 99186-9631 - Higienização de ar condicionado em {palavra_chave}" style="background: #2156e6; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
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
                        <h1>Higienização de Ar Condicionado Profissional em {palavra_chave}</h1>
                        
                        <p class="texto-destaque">
                            <strong>Higienização profissional de ar condicionado em {palavra_chave} para sua saúde e bem-estar!</strong> Realizamos limpeza completa e desinfecção de ar condicionado há mais de 10 anos, garantindo ar limpo, equipamento eficiente e ambiente saudável. Atendemos residências e empresas.
                        </p>
                        
                        <div class="alerta-importante">
                            <i class="fas fa-exclamation-triangle"></i>
                            <div>
                                <h4>Seu ar condicionado precisa de higienização em {palavra_chave}?</h4>
                                <p>Ar condicionado sujo pode causar problemas respiratórios e alergias. <strong>Não arrisque sua saúde!</strong> A higienização regular garante ar limpo e equipamento eficiente.</p>
                            </div>
                        </div>
                        
                        <h3>Nossos Serviços de Higienização em {palavra_chave}</h3>
                        <div class="problemas-grid">
                            <div class="problema-item">
                                <i class="fas fa-broom"></i>
                                <div>
                                    <strong>Limpeza de Filtros</strong>
                                    <p>Limpeza completa dos filtros de ar e verificação de vedação</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-spray-can"></i>
                                <div>
                                    <strong>Desinfecção do Evaporador</strong>
                                    <p>Limpeza e desinfecção completa do evaporador interno</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-tint"></i>
                                <div>
                                    <strong>Sistema de Drenagem</strong>
                                    <p>Limpeza do sistema de drenagem e verificação de vazamentos</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-wind"></i>
                                <div>
                                    <strong>Condensador</strong>
                                    <p>Limpeza do condensador externo para melhor eficiência</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-shield-virus"></i>
                                <div>
                                    <strong>Tratamento Bactericida</strong>
                                    <p>Aplicação de produtos bactericidas e fungicidas</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-clipboard-check"></i>
                                <div>
                                    <strong>Relatório Completo</strong>
                                    <p>Relatório detalhado dos serviços realizados</p>
                                </div>
                            </div>
                        </div>

                        <div class="secao-vantagens">
                            <h3>Por que Escolher a Zero Grau para Higienização em {palavra_chave}?</h3>
                            <div class="vantagens-grid">
                                <div class="vantagem-item">
                                    <i class="fas fa-search-plus"></i>
                                    <h4>Inspeção Completa</h4>
                                    <p>Avaliação detalhada do estado do equipamento antes da higienização</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-certificate"></i>
                                    <h4>Produtos Profissionais</h4>
                                    <p>Utilizamos produtos certificados e aprovados pela ANVISA</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-clock"></i>
                                    <h4>Atendimento Rápido</h4>
                                    <p>Higienização completa em até 2 horas, dependendo do equipamento</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-shield-alt"></i>
                                    <h4>Garantia de Qualidade</h4>
                                    <p>Garantia de 30 dias em todos os serviços de higienização</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-leaf"></i>
                                    <h4>Produtos Ecológicos</h4>
                                    <p>Produtos biodegradáveis que não prejudicam o meio ambiente</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-tags"></i>
                                    <h4>Preço Justo</h4>
                                    <p>Orçamento transparente com os melhores preços da região de {palavra_chave}</p>
                                </div>
                            </div>
                        </div>
                        
                        <h3>Nossos Serviços de Higienização Incluem:</h3>
                        <div class="servicos-inclusos">
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Inspeção Inicial</strong>
                                    <p>Avaliação completa do estado do equipamento</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Desmontagem Segura</strong>
                                    <p>Desmontagem cuidadosa de todas as partes necessárias</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Limpeza Profunda</strong>
                                    <p>Limpeza completa com produtos profissionais</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Desinfecção</strong>
                                    <p>Aplicação de produtos bactericidas e fungicidas</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Montagem e Testes</strong>
                                    <p>Remontagem e testes de funcionamento</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Garantia de 30 Dias</strong>
                                    <p>Cobertura completa em todos os serviços realizados</p>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="servico-imagem">
                        <img src="imagens/higienizacao-ar-condicionado.webp" alt="Higienização profissional de ar condicionado em {palavra_chave} - Zero Grau Refrigeração" loading="lazy">
                        <div class="cta-overlay">
                            <h3>Precisa de Higienização em {palavra_chave}?</h3>
                            <p>Solicite um orçamento gratuito agora mesmo!</p>
                            <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20solicitar%20um%20orçamento%20para%20higienização%20de%20ar%20condicionado%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-whatsapp">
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
                    <p>Especialistas em higienização de ar condicionado em {palavra_chave} há mais de 10 anos. Qualidade, confiança e garantia em todos os nossos serviços.</p>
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
    with open(f"higienizacao-ar-condicionado-{nome_arquivo}.html", "w", encoding="utf-8") as f:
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

        print(f"✅ Página gerada: higienizacao-ar-condicionado-{{nome_arquivo}}.html")
    except Exception as e:
        print(f"❌ Erro ao processar '{{palavra}}': {{e}}") 