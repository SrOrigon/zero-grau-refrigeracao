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
    
    <title>Consultoria em Eficiência Energética em {palavra_chave} | Zero Grau Refrigeração</title>
    <meta name="description" content="Consultoria em eficiência energética em {palavra_chave} para empresas e indústrias. Análise de consumo, otimização de sistemas e redução de custos. Especialistas certificados e garantia de resultados.">
    <meta name="keywords" content="consultoria eficiência energética {palavra_chave}, otimização energia {palavra_chave}, redução custos energia {palavra_chave}, análise consumo {palavra_chave}, eficiência energética {palavra_chave}">
    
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
        <img src="imagens/logo-zero-grau.webp" alt="Logo Zero Grau Refrigeração - Especialistas em consultoria de eficiência energética em {palavra_chave}" class="preloader-logo">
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
                <img src="imagens/logo-zero-grau.webp" alt="Zero Grau Refrigeração - Especialistas em consultoria de eficiência energética em {palavra_chave}" class="logo" width="150" height="40" loading="eager">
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
                    <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20solicitar%20um%20orçamento%20para%20consultoria%20em%20eficiência%20energética%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-call" aria-label="Contato via WhatsApp para consultoria em eficiência energética em {palavra_chave}" style="background: #25D366; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
                        <i class="fab fa-whatsapp" style="margin-right: 8px;"></i> WhatsApp
                    </a>
                    <a href="tel:+5543991869631" class="phone-number" aria-label="Ligar para (43) 99186-9631 - Consultoria em eficiência energética em {palavra_chave}" style="background: #2156e6; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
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
                        <h1>Consultoria em Eficiência Energética em {palavra_chave}</h1>
                        
                        <p class="texto-destaque">
                            <strong>Consultoria especializada em eficiência energética para empresas em {palavra_chave}!</strong> Realizamos consultoria em eficiência energética há mais de 10 anos, garantindo redução significativa nos custos de energia, otimização de sistemas e sustentabilidade. Especialistas certificados com garantia de resultados.
                        </p>
                        
                        <div class="alerta-importante">
                            <i class="fas fa-exclamation-triangle"></i>
                            <div>
                                <h4>Sua empresa precisa reduzir custos de energia em {palavra_chave}?</h4>
                                <p>A eficiência energética é essencial para redução de custos. <strong>Não perca dinheiro desnecessariamente!</strong> A consultoria correta garante economia e sustentabilidade.</p>
                            </div>
                        </div>
                        
                        <h3>Nossos Serviços de Consultoria em {palavra_chave}</h3>
                        <div class="problemas-grid">
                            <div class="problema-item">
                                <i class="fas fa-search"></i>
                                <div>
                                    <strong>Auditoria Energética</strong>
                                    <p>Análise completa do consumo de energia da empresa</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-chart-line"></i>
                                <div>
                                    <strong>Análise de Consumo</strong>
                                    <p>Identificação de pontos de alto consumo energético</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-lightbulb"></i>
                                <div>
                                    <strong>Otimização de Sistemas</strong>
                                    <p>Recomendações para otimização de equipamentos</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-calculator"></i>
                                <div>
                                    <strong>Projeção de Economia</strong>
                                    <p>Cálculo da economia esperada com as melhorias</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-clipboard-list"></i>
                                <div>
                                    <strong>Relatório Detalhado</strong>
                                    <p>Documentação completa com recomendações</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-shield-alt"></i>
                                <div>
                                    <strong>Garantia de Resultados</strong>
                                    <p>Compromisso com a redução de custos energéticos</p>
                                </div>
                            </div>
                        </div>

                        <div class="secao-vantagens">
                            <h3>Por que Escolher a Zero Grau para Eficiência Energética em {palavra_chave}?</h3>
                            <div class="vantagens-grid">
                                <div class="vantagem-item">
                                    <i class="fas fa-search-plus"></i>
                                    <h4>Auditoria Completa</h4>
                                    <p>Análise detalhada de todos os sistemas energéticos</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-certificate"></i>
                                    <h4>Especialistas Certificados</h4>
                                    <p>Equipe certificada em eficiência energética</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-clock"></i>
                                    <h4>Atendimento Rápido</h4>
                                    <p>Consultoria em até 7 dias após a solicitação</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-shield-alt"></i>
                                    <h4>Garantia de Resultados</h4>
                                    <p>Compromisso com a redução de custos energéticos</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-leaf"></i>
                                    <h4>Sustentabilidade</h4>
                                    <p>Foco em soluções sustentáveis e eco-friendly</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-tags"></i>
                                    <h4>Preço Justo</h4>
                                    <p>Consultoria com os melhores preços da região de {palavra_chave}</p>
                                </div>
                            </div>
                        </div>
                        
                        <h3>Nossos Serviços Incluem:</h3>
                        <div class="servicos-inclusos">
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Visita Técnica</strong>
                                    <p>Avaliação completa das instalações da empresa</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Análise de Consumo</strong>
                                    <p>Estudo detalhado do histórico de consumo energético</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Identificação de Oportunidades</strong>
                                    <p>Detecção de pontos de melhoria e economia</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Recomendações Técnicas</strong>
                                    <p>Sugestões específicas para otimização energética</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Projeção de Economia</strong>
                                    <p>Cálculo da economia esperada com as implementações</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Relatório Executivo</strong>
                                    <p>Documentação completa com plano de ação</p>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="servico-imagem">
                        <img src="imagens/consultoria-em-eficiencia-energetica.webp" alt="Consultoria profissional em eficiência energética em {palavra_chave} - Zero Grau Refrigeração" loading="lazy">
                        <div class="cta-overlay">
                            <h3>Precisa de Consultoria em Eficiência Energética em {palavra_chave}?</h3>
                            <p>Solicite um orçamento gratuito agora mesmo!</p>
                            <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20solicitar%20um%20orçamento%20para%20consultoria%20em%20eficiência%20energética%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-whatsapp">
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
                    <p>Especialistas em consultoria de eficiência energética em {palavra_chave} há mais de 10 anos. Qualidade, confiança e garantia em todos os nossos serviços.</p>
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
    with open(f"consultoria-eficiencia-energetica-{nome_arquivo}.html", "w", encoding="utf-8") as f:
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

        print(f"✅ Página gerada: consultoria-eficiencia-energetica-{{nome_arquivo}}.html")
    except Exception as e:
        print(f"❌ Erro ao processar '{{palavra}}': {{e}}") 