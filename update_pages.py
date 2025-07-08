#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para atualizar todas as páginas de serviço com a estrutura otimizada
baseada na página servico-recarga-gas-ar-condicionado.html
"""

import os
import re
from pathlib import Path

def get_service_pages():
    """Retorna lista de todas as páginas de serviço"""
    service_files = []
    for file in os.listdir('.'):
        if file.startswith('servico-') and file.endswith('.html'):
            service_files.append(file)
    return service_files

def update_head_section(content, page_info):
    """Atualiza a seção head com meta tags otimizadas"""
    
    # Extrai o nome do serviço do nome do arquivo
    filename = page_info['filename']
    service_name = filename.replace('servico-', '').replace('.html', '').replace('-', ' ')
    service_name = service_name.title()
    
    # Mapeamento de informações específicas para cada página
    page_specifics = {
        'servico-manutencao-ar-condicionado.html': {
            'title': 'Manutenção de Ar Condicionado | Zero Grau',
            'description': 'Serviço especializado de manutenção, limpeza, reparo e instalação de ar condicionado em São Paulo. Técnicos certificados, atendimento 24h e garantia de 90 dias.',
            'keywords': 'manutenção ar condicionado são paulo, limpeza ar condicionado, reparo ar condicionado, instalação ar condicionado, recarga gás ar condicionado, técnico ar condicionado são paulo, conserto ar condicionado, higienização ar condicionado, manutenção preventiva ar condicionado, ar condicionado 24h',
            'og_title': 'Manutenção de Ar Condicionado | Zero Grau',
            'og_description': 'Serviço especializado de manutenção de ar condicionado em São Paulo. Técnicos certificados, atendimento 24h e garantia de 90 dias.',
            'og_image': 'manutencao-ar-condicionado-og.webp',
            'twitter_image': 'manutencao-ar-condicionado-twitter.webp',
            'preload_image': 'manutencao-ar-condicionado.webp'
        },
        'servico-instalacao-ar-condicionado.html': {
            'title': 'Instalação de Ar Condicionado | Zero Grau',
            'description': 'Instalação profissional de ar condicionado em São Paulo. Técnicos certificados, garantia de 90 dias e orçamento gratuito. Splits, centrais e sistemas VRF.',
            'keywords': 'instalação ar condicionado são paulo, instalar ar condicionado, técnico instalação ar condicionado, ar condicionado split, ar condicionado central, instalação ar condicionado residencial, instalação ar condicionado comercial',
            'og_title': 'Instalação de Ar Condicionado | Zero Grau',
            'og_description': 'Instalação profissional de ar condicionado em São Paulo. Técnicos certificados, garantia de 90 dias e orçamento gratuito.',
            'og_image': 'instalacao-ar-condicionado-og.webp',
            'twitter_image': 'instalacao-ar-condicionado-twitter.webp',
            'preload_image': 'instalacao-ar-condicionado.webp'
        },
        'servico-higienizacao-ar-condicionado.html': {
            'title': 'Higienização de Ar Condicionado | Zero Grau',
            'description': 'Higienização profissional de ar condicionado em São Paulo. Eliminação de fungos, bactérias e mau cheiro. Produtos certificados ANVISA e garantia de 90 dias.',
            'keywords': 'higienização ar condicionado, limpeza ar condicionado, eliminação fungos ar condicionado, mau cheiro ar condicionado, alergias ar condicionado, produtos anvisa ar condicionado',
            'og_title': 'Higienização de Ar Condicionado | Zero Grau',
            'og_description': 'Higienização profissional de ar condicionado em São Paulo. Eliminação de fungos, bactérias e mau cheiro.',
            'og_image': 'higienizacao-ar-condicionado-og.webp',
            'twitter_image': 'higienizacao-ar-condicionado-twitter.webp',
            'preload_image': 'higienizacao-ar-condicionado.webp'
        },
        'servico-conserto-geladeiras.html': {
            'title': 'Conserto de Geladeira em SP | Atendimento Rápido | Zero Grau',
            'description': 'Conserto de geladeira em São Paulo. Técnicos certificados para reparo de todas as marcas: Brastemp, Consul, Electrolux. Atendimento rápido e garantia de 90 dias.',
            'keywords': 'conserto de geladeira, reparo de geladeira, técnico de geladeira, assistência técnica geladeira, geladeira não gela, consertar geladeira brastemp, consertar geladeira electrolux',
            'og_title': 'Conserto de Geladeira em SP | Atendimento Rápido | Zero Grau',
            'og_description': 'Conserto de geladeira em São Paulo. Técnicos certificados para reparo de todas as marcas: Brastemp, Consul, Electrolux. Atendimento rápido e garantia de 90 dias.',
            'og_image': 'concerto-de-geladeiras-og.webp',
            'twitter_image': 'concerto-de-geladeiras-twitter.webp',
            'preload_image': 'concerto-de-geladeiras.webp'
        },
        'servico-instalacao-camaras-frias.html': {
            'title': 'Instalação de Câmaras Frias | Zero Grau',
            'description': 'Instalação profissional de câmaras frias em São Paulo. Projetos personalizados para restaurantes, supermercados e indústrias. Garantia de 2 anos.',
            'keywords': 'instalação câmaras frias, câmaras frias são paulo, câmaras frigoríficas, instalação câmaras frigoríficas, câmaras frias comerciais',
            'og_title': 'Instalação de Câmaras Frias | Zero Grau',
            'og_description': 'Instalação profissional de câmaras frias em São Paulo. Projetos personalizados para restaurantes, supermercados e indústrias.',
            'og_image': 'servico-de-camera-fria-og.webp',
            'twitter_image': 'servico-de-camera-fria-twitter.webp',
            'preload_image': 'servico-de-camera-fria.webp'
        },
        'servico-manutencao-vrf-vrv.html': {
            'title': 'Manutenção VRF/VRV | Zero Grau',
            'description': 'Manutenção especializada de sistemas VRF/VRV em São Paulo. Técnicos certificados para equipamentos de climatização central. Garantia de 90 dias.',
            'keywords': 'manutenção vrf, manutenção vrv, sistemas vrf vrv, climatização central, ar condicionado vrf, ar condicionado vrv',
            'og_title': 'Manutenção VRF/VRV | Zero Grau',
            'og_description': 'Manutenção especializada de sistemas VRF/VRV em São Paulo. Técnicos certificados para equipamentos de climatização central.',
            'og_image': 'manutencao-vrf-og.webp',
            'twitter_image': 'manutencao-vrf-twitter.webp',
            'preload_image': 'manutencao-vrf.webp'
        },
        'servico-refrigeracao-industrial.html': {
            'title': 'Refrigeração Industrial | Zero Grau',
            'description': 'Soluções completas em refrigeração industrial em São Paulo. Sistemas de refrigeração para indústrias, frigoríficos e armazéns. Projetos personalizados.',
            'keywords': 'refrigeração industrial, sistemas refrigeração industrial, frigoríficos, armazéns frigoríficos, refrigeração comercial',
            'og_title': 'Refrigeração Industrial | Zero Grau',
            'og_description': 'Soluções completas em refrigeração industrial em São Paulo. Sistemas de refrigeração para indústrias, frigoríficos e armazéns.',
            'og_image': 'refrigeracao-industrial-og.webp',
            'twitter_image': 'refrigeracao-industrial-twitter.webp',
            'preload_image': 'refrigeracao-industrial.webp'
        },
        'servico-projetos-climatizacao.html': {
            'title': 'Projetos de Climatização | Zero Grau',
            'description': 'Projetos de climatização personalizados em São Paulo. Soluções para residências, comércios e indústrias. Engenharia especializada e garantia de 2 anos.',
            'keywords': 'projetos climatização, climatização residencial, climatização comercial, projetos ar condicionado, engenharia climatização',
            'og_title': 'Projetos de Climatização | Zero Grau',
            'og_description': 'Projetos de climatização personalizados em São Paulo. Soluções para residências, comércios e indústrias.',
            'og_image': 'projetos-de-climatizacao-og.webp',
            'twitter_image': 'projetos-de-climatizacao-twitter.webp',
            'preload_image': 'projetos-de-climatizacao.webp'
        },
        'servico-instalacao-cortina-ar.html': {
            'title': 'Instalação de Cortina de Ar | Zero Grau',
            'description': 'Instalação de cortinas de ar em São Paulo. Soluções para controle de temperatura e insetos em estabelecimentos comerciais. Garantia de 2 anos.',
            'keywords': 'instalação cortina ar, cortinas ar são paulo, controle temperatura, controle insetos, cortinas ar comerciais',
            'og_title': 'Instalação de Cortina de Ar | Zero Grau',
            'og_description': 'Instalação de cortinas de ar em São Paulo. Soluções para controle de temperatura e insetos em estabelecimentos comerciais.',
            'og_image': 'cortina-de-ar-og.webp',
            'twitter_image': 'cortina-de-ar-twitter.webp',
            'preload_image': 'cortina-de-ar.webp'
        },
        'servico-instalacao-gondolas-refrigeradas.html': {
            'title': 'Instalação de Gondolas Refrigeradas | Zero Grau',
            'description': 'Instalação de gôndolas refrigeradas em São Paulo. Soluções para supermercados, padarias e estabelecimentos comerciais. Garantia de 2 anos.',
            'keywords': 'instalação gôndolas refrigeradas, gôndolas refrigeradas são paulo, balcões refrigerados, supermercados, padarias',
            'og_title': 'Instalação de Gondolas Refrigeradas | Zero Grau',
            'og_description': 'Instalação de gôndolas refrigeradas em São Paulo. Soluções para supermercados, padarias e estabelecimentos comerciais.',
            'og_image': 'gandola-refrigerada-og.webp',
            'twitter_image': 'gandola-refrigerada-twitter.webp',
            'preload_image': 'gandola-refrigerada.webp'
        },
        'servico-manutencao-preventiva-geladeiras.html': {
            'title': 'Manutenção Preventiva de Geladeiras | Zero Grau',
            'description': 'Manutenção preventiva de geladeiras em São Paulo. Serviços para restaurantes, supermercados e estabelecimentos comerciais. Garantia de 90 dias.',
            'keywords': 'manutenção preventiva geladeiras, manutenção geladeiras comerciais, geladeiras restaurantes, geladeiras supermercados',
            'og_title': 'Manutenção Preventiva de Geladeiras | Zero Grau',
            'og_description': 'Manutenção preventiva de geladeiras em São Paulo. Serviços para restaurantes, supermercados e estabelecimentos comerciais.',
            'og_image': 'manutencao-preventiva-de-geladeiras-og.webp',
            'twitter_image': 'manutencao-preventiva-de-geladeiras-twitter.webp',
            'preload_image': 'manutencao-preventiva-de-geladeiras.webp'
        },
        'servico-manutencao-freezers-comerciais.html': {
            'title': 'Manutenção de Freezers Comerciais | Zero Grau',
            'description': 'Manutenção de freezers comerciais em São Paulo. Serviços para restaurantes, sorveterias e estabelecimentos comerciais. Garantia de 90 dias.',
            'keywords': 'manutenção freezers comerciais, freezers restaurantes, freezers sorveterias, conserto freezers',
            'og_title': 'Manutenção de Freezers Comerciais | Zero Grau',
            'og_description': 'Manutenção de freezers comerciais em São Paulo. Serviços para restaurantes, sorveterias e estabelecimentos comerciais.',
            'og_image': 'mamutencao-de-freezer-og.webp',
            'twitter_image': 'mamutencao-de-freezer-twitter.webp',
            'preload_image': 'mamutencao-de-freezer.webp'
        },
        'servico-manutencao-bebedouros-industriais.html': {
            'title': 'Manutenção de Bebedouros Industriais | Zero Grau',
            'description': 'Manutenção de bebedouros industriais em São Paulo. Serviços para empresas, escolas e estabelecimentos comerciais. Garantia de 90 dias.',
            'keywords': 'manutenção bebedouros industriais, bebedouros empresas, bebedouros escolas, conserto bebedouros',
            'og_title': 'Manutenção de Bebedouros Industriais | Zero Grau',
            'og_description': 'Manutenção de bebedouros industriais em São Paulo. Serviços para empresas, escolas e estabelecimentos comerciais.',
            'og_image': 'manutencao-de-bebedouro-og.webp',
            'twitter_image': 'manutencao-de-bebedouro-twitter.webp',
            'preload_image': 'manutencao-de-bebedouro.png'
        },
        'servico-conversao-geladeiras.html': {
            'title': 'Conversão de Geladeiras | Zero Grau',
            'description': 'Conversão de geladeiras em São Paulo. Transformação de geladeiras domésticas em comerciais. Soluções personalizadas e garantia de 90 dias.',
            'keywords': 'conversão geladeiras, transformação geladeiras, geladeiras domésticas comerciais, adaptação geladeiras',
            'og_title': 'Conversão de Geladeiras | Zero Grau',
            'og_description': 'Conversão de geladeiras em São Paulo. Transformação de geladeiras domésticas em comerciais.',
            'og_image': 'conversao-de-geladeiras-og.webp',
            'twitter_image': 'conversao-de-geladeiras-twitter.webp',
            'preload_image': 'conversao-de-geladeiras.webp'
        },
        'servico-consultoria-eficiencia-energetica.html': {
            'title': 'Consultoria em Eficiência Energética | Zero Grau',
            'description': 'Consultoria em eficiência energética em São Paulo. Otimização de sistemas de refrigeração e climatização. Redução de custos energéticos.',
            'keywords': 'consultoria eficiência energética, otimização refrigeração, redução custos energia, eficiência energética',
            'og_title': 'Consultoria em Eficiência Energética | Zero Grau',
            'og_description': 'Consultoria em eficiência energética em São Paulo. Otimização de sistemas de refrigeração e climatização.',
            'og_image': 'consultoria-em-eficiencia-energetica-og.webp',
            'twitter_image': 'consultoria-em-eficiencia-energetica-twitter.webp',
            'preload_image': 'consultoria-em-eficiencia-energetica.webp'
        },
        'servico-conserto-balcoes-refrigerados.html': {
            'title': 'Conserto de Balcões Refrigerados | Zero Grau',
            'description': 'Conserto de balcões refrigerados em São Paulo. Reparo de balcões para restaurantes, padarias e estabelecimentos comerciais. Garantia de 90 dias.',
            'keywords': 'conserto balcões refrigerados, balcões restaurantes, balcões padarias, reparo balcões',
            'og_title': 'Conserto de Balcões Refrigerados | Zero Grau',
            'og_description': 'Conserto de balcões refrigerados em São Paulo. Reparo de balcões para restaurantes, padarias e estabelecimentos comerciais.',
            'og_image': 'balcao-refrigerado-og.webp',
            'twitter_image': 'balcao-refrigerado-twitter.webp',
            'preload_image': 'balcao-refrigerado.webp'
        },
        'servico-descarte-ecologico.html': {
            'title': 'Descarte Ecológico de Refrigerantes | Zero Grau',
            'description': 'Descarte ecológico de gases refrigerantes em São Paulo. Serviços ambientais certificados para empresas e estabelecimentos comerciais.',
            'keywords': 'descarte ecológico, gases refrigerantes, meio ambiente, reciclagem refrigerantes',
            'og_title': 'Descarte Ecológico de Refrigerantes | Zero Grau',
            'og_description': 'Descarte ecológico de gases refrigerantes em São Paulo. Serviços ambientais certificados para empresas e estabelecimentos comerciais.',
            'og_image': 'descarte-ecologico-og.webp',
            'twitter_image': 'descarte-ecologico-twitter.webp',
            'preload_image': 'descarte-ecologico.webp'
        }
    }
    
    # Obtém as informações específicas da página
    page_data = page_specifics.get(filename, {
        'title': f'{service_name} | Zero Grau',
        'description': f'Serviço de {service_name.lower()} em São Paulo. Técnicos certificados e garantia de qualidade.',
        'keywords': f'{service_name.lower()}, são paulo, técnicos certificados',
        'og_title': f'{service_name} | Zero Grau',
        'og_description': f'Serviço de {service_name.lower()} em São Paulo. Técnicos certificados e garantia de qualidade.',
        'og_image': f'{filename.replace(".html", "")}-og.webp',
        'twitter_image': f'{filename.replace(".html", "")}-twitter.webp',
        'preload_image': f'{filename.replace(".html", "").replace("servico-", "")}.webp'
    })
    
    # Atualiza as meta tags
    content = re.sub(
        r'<title>.*?</title>',
        f'<title>{page_data["title"]}</title>',
        content
    )
    
    content = re.sub(
        r'<meta name="description" content=".*?">',
        f'<meta name="description" content="{page_data["description"]}">',
        content
    )
    
    content = re.sub(
        r'<meta name="keywords" content=".*?">',
        f'<meta name="keywords" content="{page_data["keywords"]}">',
        content
    )
    
    # Atualiza Open Graph
    content = re.sub(
        r'<meta property="og:title" content=".*?">',
        f'<meta property="og:title" content="{page_data["og_title"]}">',
        content
    )
    
    content = re.sub(
        r'<meta property="og:description" content=".*?">',
        f'<meta property="og:description" content="{page_data["og_description"]}">',
        content
    )
    
    content = re.sub(
        r'<meta property="og:image" content=".*?">',
        f'<meta property="og:image" content="https://zerograurefrigeracao.com.br/imagens/{page_data["og_image"]}">',
        content
    )
    
    content = re.sub(
        r'<meta property="og:image:secure_url" content=".*?">',
        f'<meta property="og:image:secure_url" content="https://zerograurefrigeracao.com.br/imagens/{page_data["og_image"]}">',
        content
    )
    
    # Atualiza Twitter Cards
    content = re.sub(
        r'<meta name="twitter:title" content=".*?">',
        f'<meta name="twitter:title" content="{page_data["og_title"]}">',
        content
    )
    
    content = re.sub(
        r'<meta name="twitter:description" content=".*?">',
        f'<meta name="twitter:description" content="{page_data["og_description"]}">',
        content
    )
    
    content = re.sub(
        r'<meta name="twitter:image" content=".*?">',
        f'<meta name="twitter:image" content="https://zerograurefrigeracao.com.br/imagens/{page_data["twitter_image"]}">',
        content
    )
    
    # Atualiza preload de imagem
    content = re.sub(
        r'<link rel="preload" href="imagens/.*?\.webp" as="image" fetchpriority="high" importance="high">',
        f'<link rel="preload" href="imagens/{page_data["preload_image"]}" as="image" fetchpriority="high" importance="high">',
        content
    )
    
    # Remove CSS desnecessários e mantém apenas os essenciais
    content = re.sub(
        r'<link rel="stylesheet" href="subpaginas\.css".*?>',
        '',
        content
    )
    
    content = re.sub(
        r'<link rel="stylesheet" href="css/header-unified\.css".*?>',
        '',
        content
    )
    
    content = re.sub(
        r'<link rel="stylesheet" href="subpaginas-visual\.css".*?>',
        '',
        content
    )
    
    content = re.sub(
        r'<link rel="preload" href="subpaginas\.css".*?>',
        '',
        content
    )
    
    content = re.sub(
        r'<link rel="preload" href="script\.new\.js".*?>',
        '<link rel="preload" href="js/main.js" as="script" importance="high">',
        content
    )
    
    # Remove noscript desnecessário
    content = re.sub(
        r'<noscript>.*?</noscript>',
        '',
        content, flags=re.DOTALL
    )
    
    return content

def update_body_structure(content):
    """Atualiza a estrutura do body com preloader, top bar e header otimizados"""
    
    # Verifica se já tem a estrutura otimizada
    if '<!-- Pré-loader -->' in content and 'class="top-bar"' in content:
        return content
    
    # Remove header antigo se existir
    content = re.sub(
        r'<!-- NOVO HEADER FIXO E RESPONSIVO -->.*?</header>',
        '',
        content, flags=re.DOTALL
    )
    
    # Adiciona estrutura otimizada após o skip-link
    optimized_structure = '''    <!-- Top Bar -->
    <div class="top-bar">
        <div class="container">
            <div class="top-bar-content">
                <div class="top-bar-left">
                    <span class="top-bar-text">
                        <i class="fas fa-star" aria-hidden="true"></i>
                        Especialistas em Refrigeração há mais de 10 anos!
                    </span>
                </div>
                <div class="top-bar-right">
                    <span class="top-bar-text">
                        <i class="fas fa-clock" aria-hidden="true"></i>
                        Chegamos em 30 minutos
                    </span>
                </div>
            </div>
        </div>
    </div>

    <!-- Header -->
    <header class="header" role="banner">
        <nav class="navbar" role="navigation" aria-label="Navegação principal">
            <div class="nav-brand">
                <img src="imagens/logo-zero-grau.webp" alt="Zero Grau Refrigeração - Logotipo" class="logo" width="150" height="40" loading="eager">
                <span class="brand-text">Zero Grau</span>
            </div>
            
            <ul class="nav-menu" id="nav-menu" role="menubar">
                <li role="none"><a href="index.html#inicio" class="nav-link" role="menuitem">Início</a></li>
                <li role="none"><a href="index.html#servicos" class="nav-link" role="menuitem">Serviços</a></li>
                <li role="none"><a href="index.html#sobre" class="nav-link" role="menuitem">Sobre</a></li>
                <li role="none"><a href="index.html#contato" class="nav-link" role="menuitem">Contato</a></li>
            </ul>
            
            <button class="menu-toggle" id="menu-toggle" aria-label="Abrir menu de navegação" aria-expanded="false" aria-controls="nav-menu">
                <span></span>
                <span></span>
                <span></span>
            </button>
            <div class="nav-actions">
                <a href="https://wa.me/5543991869631" target="_blank" rel="noopener noreferrer" class="btn-call" aria-label="Contato via WhatsApp">
                    <i class="fab fa-whatsapp" aria-hidden="true"></i>
                    <span>(43) 99186-9631</span>
                </a>
            </div>
        </nav>
    </header>'''
    
    # Substitui após o skip-link
    content = re.sub(
        r'(<!-- Skip Link para Acessibilidade -->\s*<a href="#main-content" class="skip-link">.*?</a>)',
        r'\1\n\n' + optimized_structure,
        content
    )
    
    return content

def update_footer(content):
    """Atualiza o footer para o padrão otimizado"""
    
    # Verifica se já tem o footer otimizado
    if '<!-- Footer -->' in content and 'footer-brand' in content:
        return content
    
    optimized_footer = '''    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-brand">
                    <picture>
                        <source srcset="imagens/logo-zero-grau.webp" type="image/webp">
                        <img src="imagens/logo-zero-grau.jpg" alt="Zero Grau Refrigeração" class="footer-logo">
                    </picture>
                    <p>Especialistas em refrigeração e climatização com mais de 10 anos de experiência. Soluções completas para residências, comércios e indústrias.</p>
                </div>
                
                <div class="footer-links">
                    <h4>Navegação</h4>
                    <ul>
                        <li><a href="index.html#inicio">Início</a></li>
                        <li><a href="index.html#servicos">Serviços</a></li>
                        <li><a href="index.html#sobre">Sobre Nós</a></li>
                        <li><a href="index.html#contato">Contato</a></li>
                    </ul>
                </div>
                
                <div class="footer-contact">
                    <h4>Contato Direto</h4>
                    <ul>
                        <li><a href="tel:+5543991869631"><i class="fas fa-phone"></i> (43) 99186-9631</a></li>
                        <li><a href="https://wa.me/5543991869631"><i class="fab fa-whatsapp"></i> WhatsApp</a></li>
                        <li><a href="mailto:zerograuempresarial@gmail.com"><i class="fas fa-envelope"></i> zerograuempresarial@gmail.com</a></li>
                    </ul>
                </div>
            </div>
            
            <div class="footer-bottom">
                <p>&copy; 2024 Zero Grau Refrigeração. Todos os direitos reservados.</p>
            </div>
        </div>
    </footer>'''
    
    # Substitui o footer existente
    content = re.sub(
        r'<!-- Footer -->.*?</footer>',
        optimized_footer,
        content, flags=re.DOTALL
    )
    
    return content

def update_script_tag(content):
    """Atualiza a tag de script para usar js/main.js"""
    
    # Substitui diferentes variações de script
    content = re.sub(
        r'<script src="script\.new\.js"></script>',
        '<script src="js/main.js" type="module"></script>',
        content
    )
    
    content = re.sub(
        r'<script type="module" src="js/main\.js"></script>',
        '<script src="js/main.js" type="module"></script>',
        content
    )
    
    return content

def update_page(filepath):
    """Atualiza uma página específica"""
    
    print(f"Atualizando: {filepath}")
    
    # Lê o arquivo
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Informações da página
    page_info = {
        'filename': os.path.basename(filepath)
    }
    
    # Aplica as atualizações
    content = update_head_section(content, page_info)
    content = update_body_structure(content)
    content = update_footer(content)
    content = update_script_tag(content)
    
    # Salva o arquivo atualizado
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✓ {filepath} atualizado com sucesso!")

def main():
    """Função principal"""
    
    # Lista de páginas de serviço para atualizar
    service_pages = [
        'servico-instalacao-camaras-frias.html',
        'servico-manutencao-vrf-vrv.html',
        'servico-refrigeracao-industrial.html',
        'servico-projetos-climatizacao.html',
        'servico-instalacao-cortina-ar.html',
        'servico-instalacao-gondolas-refrigeradas.html',
        'servico-manutencao-preventiva-geladeiras.html',
        'servico-manutencao-freezers-comerciais.html',
        'servico-manutencao-bebedouros-industriais.html',
        'servico-conversao-geladeiras.html',
        'servico-consultoria-eficiencia-energetica.html',
        'servico-conserto-balcoes-refrigerados.html',
        'servico-descarte-ecologico.html'
    ]
    
    print("🚀 Iniciando atualização das páginas de serviço...")
    print("=" * 50)
    
    for page in service_pages:
        if os.path.exists(page):
            try:
                update_page(page)
            except Exception as e:
                print(f"❌ Erro ao atualizar {page}: {e}")
        else:
            print(f"⚠️  Arquivo não encontrado: {page}")
    
    print("=" * 50)
    print("✅ Atualização concluída!")

if __name__ == "__main__":
    main() 