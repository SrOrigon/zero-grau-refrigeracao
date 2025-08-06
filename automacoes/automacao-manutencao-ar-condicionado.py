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
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="theme-color" content="#0F172A">
    <meta name="msapplication-tap-highlight" content="no">
    <meta name="application-name" content="Zero Grau">
    <meta name="apple-mobile-web-app-title" content="Zero Grau">
    <meta name="apple-mobile-web-app-status-bar-style" content="default">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="mobile-web-app-status-bar-style" content="default">
    <meta name="mobile-web-app-capable" content="yes">
    <meta name="format-detection" content="telephone=yes">
    <meta name="color-scheme" content="light">
    
    <!-- SEO Meta Tags Ultra-Otimizadas para Manutenção de Ar Condicionado -->
    <title>🔧 Manutenção de Ar Condicionado 24h em {palavra_chave} | Zero Grau Refrigeração</title>
    <meta name="description" content="⚡ Manutenção de ar condicionado em {palavra_chave} com técnicos certificados. Limpeza, reparo, instalação e recarga de gás. Atendimento 24h, garantia 90 dias. Orçamento grátis!">
    <meta name="keywords" content="manutenção ar condicionado {palavra_chave}, limpeza ar condicionado {palavra_chave}, reparo ar condicionado {palavra_chave}, instalação ar condicionado {palavra_chave}, recarga gás ar condicionado {palavra_chave}, técnico ar condicionado {palavra_chave}, conserto ar condicionado {palavra_chave}, higienização ar condicionado {palavra_chave}, manutenção preventiva ar condicionado {palavra_chave}, ar condicionado 24h {palavra_chave}">
    <meta name="author" content="Zero Grau Refrigeração">
    <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
    <meta name="language" content="Portuguese">
    <meta name="geo.region" content="BR-SP">
    <meta name="geo.placename" content="{palavra_chave}">
    <meta name="geo.position" content="-23.3000;-51.1800">
    <meta name="ICBM" content="-23.3000, -51.1800">
    <meta name="distribution" content="global">
    <meta name="rating" content="general">
    <meta name="revisit-after" content="1 days">
    
    <!-- Canonical URL -->
    <link rel="canonical" href="https://zerograurefrigeracao.com.br/servico-manutencao-ar-condicionado-{nome_arquivo}.html">
    
    <!-- Hreflang -->
    <link rel="alternate" hreflang="pt-br" href="https://zerograurefrigeracao.com.br/servico-manutencao-ar-condicionado-{nome_arquivo}.html">
    <link rel="alternate" hreflang="x-default" href="https://zerograurefrigeracao.com.br/servico-manutencao-ar-condicionado-{nome_arquivo}.html">
    
    <!-- Favicon Otimizado -->
    <link rel="icon" type="image/png" sizes="32x32" href="imagens/favicon-32x32.png">
    <link rel="icon" type="image/png" sizes="16x16" href="imagens/favicon-16x16.png">
    <link rel="apple-touch-icon" sizes="180x180" href="imagens/apple-touch-icon.png">
    <link rel="manifest" href="site.webmanifest">
    <link rel="mask-icon" href="imagens/safari-pinned-tab.svg" color="#0F172A">
    <meta name="msapplication-TileColor" content="#0F172A">
    <link rel="icon" type="image/png" href="imagens/favicon.png">
    
    <!-- Open Graph Ultra-Otimizado -->
    <meta property="og:type" content="service">
    <meta property="og:url" content="https://zerograurefrigeracao.com.br/servico-manutencao-ar-condicionado-{nome_arquivo}.html">
    <meta property="og:site_name" content="Zero Grau Refrigeração">
    <meta property="og:title" content="🔧 Manutenção de Ar Condicionado 24h em {palavra_chave} | Zero Grau">
    <meta property="og:description" content="Especialistas em manutenção de ar condicionado em {palavra_chave}. Técnicos certificados, atendimento 24h e garantia de 90 dias. Limpeza, reparo e instalação profissional.">
    <meta property="og:image" content="https://zerograurefrigeracao.com.br/imagens/manutencao-ar-condicionado-og.jpg">
    <meta property="og:image:secure_url" content="https://zerograurefrigeracao.com.br/imagens/manutencao-ar-condicionado-og.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="Técnico da Zero Grau realizando manutenção em ar condicionado em {palavra_chave}">
    <meta property="og:locale" content="pt_BR">
    <meta property="og:updated_time" content="2024-12-27T10:00:00+00:00">
    
    <!-- Twitter Cards -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@zerograurefrigeracao">
    <meta name="twitter:creator" content="@zerograurefrigeracao">
    <meta name="twitter:title" content="🔧 Manutenção de Ar Condicionado 24h em {palavra_chave} | Zero Grau">
    <meta name="twitter:description" content="Manutenção especializada de ar condicionado em {palavra_chave}. Técnicos certificados, garantia 90 dias.">
    <meta name="twitter:image" content="https://zerograurefrigeracao.com.br/imagens/manutencao-ar-condicionado-twitter.jpg">
    <meta name="twitter:image:alt" content="Manutenção profissional de ar condicionado em {palavra_chave}">
    
    <!-- Business/Contact Info -->
    <meta property="business:contact_data:street_address" content="Rua das Indústrias, 500">
    <meta property="business:contact_data:locality" content="{palavra_chave}">
    <meta property="business:contact_data:region" content="SP">
    <meta property="business:contact_data:postal_code" content="04000-000">
    <meta property="business:contact_data:country_name" content="Brasil">
    <meta property="business:contact_data:phone_number" content="+5543991869631">
    
    <!-- Resource Hints Otimizados -->
    <link rel="preconnect" href="https://fonts.googleapis.com" crossorigin>
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link rel="preconnect" href="https://cdnjs.cloudflare.com" crossorigin>
    <link rel="preconnect" href="https://wa.me" crossorigin>
    <link rel="dns-prefetch" href="//fonts.googleapis.com">
    <link rel="dns-prefetch" href="//fonts.gstatic.com">
    <link rel="dns-prefetch" href="//cdnjs.cloudflare.com">
    <link rel="dns-prefetch" href="//wa.me">
    
    <!-- Preload de recursos críticos -->
    <link rel="preload" href="style.css" as="style" importance="high">
    <link rel="preload" href="subpaginas.css" as="style" importance="high">
    <link rel="preload" href="js/main.js" as="script" importance="high">
    <link rel="preload" href="imagens/manutencao-ar-condicionado.webp" as="image" fetchpriority="high" importance="high">
    <link rel="preload" href="imagens/logo-zero-grau.webp" as="image" fetchpriority="high" importance="high">
    <link rel="preload" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" as="style" importance="high">
    
    <!-- Critical CSS Inline -->
    <style>
        /* Critical CSS para renderização rápida */
        :root{{--primary:#0F172A;--secondary:#3B82F6;--white:#FFFFFF;--gray-700:#334155}}
        *{{margin:0;padding:0;box-sizing:border-box}}
        html{{scroll-behavior:smooth}}
        body{{font-family:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;line-height:1.6;color:var(--gray-700);background:var(--white);overflow-x:hidden}}
        body.loading{{overflow:hidden;height:100vh}}
        body.loaded{{overflow-y:auto}}
        .container{{max-width:1200px;margin:0 auto;padding:0 1rem}}
        #preloader{{position:fixed;top:0;left:0;width:100%;height:100%;background:linear-gradient(135deg,var(--primary) 0%,#1E293B 100%);display:flex;flex-direction:column;justify-content:center;align-items:center;z-index:10000;opacity:1;visibility:visible;transition:opacity 0.4s cubic-bezier(0.4,0,0.2,1),visibility 0.4s cubic-bezier(0.4,0,0.2,1),transform 0.4s cubic-bezier(0.4,0,0.2,1);transform:scale(1)}}
        #preloader.hidden{{opacity:0;visibility:hidden;transform:scale(0.95);pointer-events:none}}
        .spinner{{border:6px solid rgba(255,255,255,0.1);border-top:6px solid var(--secondary);border-right:6px solid #60A5FA;border-radius:50%;width:70px;height:70px;animation:spin 0.8s cubic-bezier(0.68,-0.55,0.265,1.55) infinite,pulseGlow 2s ease-in-out infinite;margin-bottom:1.5rem}}
        .preloader-logo{{max-width:140px;height:auto;filter:drop-shadow(0 8px 16px rgba(0,0,0,0.3)) drop-shadow(0 0 10px rgba(255,255,255,0.1));animation:logoFloat 2s ease-in-out infinite alternate}}
        @keyframes spin{{0%{{transform:rotate(0deg)}}100%{{transform:rotate(360deg)}}}}
        @keyframes pulseGlow{{0%,100%{{box-shadow:0 0 20px rgba(59,130,246,0.3)}}50%{{box-shadow:0 0 30px rgba(59,130,246,0.6)}}}}
        @keyframes logoFloat{{0%{{transform:translateY(0px)}}100%{{transform:translateY(-10px)}}}}
        .top-bar{{background:linear-gradient(90deg,#87CEEB 0%,#4682B4 25%,#1E90FF 50%,#0066CC 75%,#003366 100%);color:var(--white);font-size:0.875rem;position:fixed;top:0;left:0;right:0;height:40px;z-index:1001;transition:transform 0.3s ease}}
        .header{{position:fixed;top:40px;left:0;right:0;height:80px;background:rgba(255,255,255,0.95);backdrop-filter:blur(10px);border-bottom:1px solid #E2E8F0;z-index:1000;transition:all 0.3s cubic-bezier(0.4,0,0.2,1),top 0.3s ease}}
        main.pagina-servico{{padding-top:120px;margin-top:0!important}}
        .skip-link{{position:absolute;top:-40px;left:0;background:var(--primary);color:var(--white);padding:8px;text-decoration:none;z-index:10001}}
        .skip-link:focus{{top:0}}
    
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
    
    <!-- CSS -->
    <link rel="stylesheet" href="style.css" media="print" onload="this.media='all'">
    <link rel="stylesheet" href="subpaginas.css" media="print" onload="this.media='all'">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" media="print" onload="this.media='all'">
    <noscript>
        <link rel="stylesheet" href="style.css">
        <link rel="stylesheet" href="subpaginas.css">
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    </noscript>
    
    <!-- Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <!-- Schema.org JSON-LD para Serviço Específico -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@graph": [
            {{
                "@type": "Service",
                "@id": "https://zerograurefrigeracao.com.br/servico-manutencao-ar-condicionado-{nome_arquivo}.html#service",
                "name": "Manutenção de Ar Condicionado em {palavra_chave}",
                "description": "Serviço especializado de manutenção, limpeza, reparo e instalação de ar condicionado em {palavra_chave}. Técnicos certificados, atendimento 24h e garantia de 90 dias.",
                "url": "https://zerograurefrigeracao.com.br/servico-manutencao-ar-condicionado-{nome_arquivo}.html",
                "image": [
                    "https://zerograurefrigeracao.com.br/imagens/manutencao-ar-condicionado.webp",
                    "https://zerograurefrigeracao.com.br/imagens/instalacao-ar-condicionado.webp",
                    "https://zerograurefrigeracao.com.br/imagens/higienizacao-ar-condicionado.webp"
                ],
                "serviceType": "Manutenção e Reparo de Ar Condicionado",
                "category": ["Refrigeração", "Climatização", "HVAC"],
                "provider": {{
                    "@type": "LocalBusiness",
                    "@id": "https://zerograurefrigeracao.com.br/#business",
                    "name": "Zero Grau Refrigeração",
                    "telephone": "+5543991869631",
                    "address": {{
                        "@type": "PostalAddress",
                        "streetAddress": "Rua das Indústrias, 500",
                        "addressLocality": "{palavra_chave}",
                        "addressRegion": "SP",
                        "postalCode": "04000-000",
                        "addressCountry": "BR"
                    }}
                }},
                "areaServed": {{
                    "@type": "GeoCircle",
                    "geoMidpoint": {{
                        "@type": "GeoCoordinates",
                        "latitude": "-23.3000",
                        "longitude": "-51.1800"
                    }},
                    "geoRadius": "50000"
                }},
                "availableChannel": [
                    {{
                        "@type": "ServiceChannel",
                        "serviceUrl": "https://zerograurefrigeracao.com.br/servico-manutencao-ar-condicionado-{nome_arquivo}.html",
                        "servicePhone": "+5543991869631",
                        "serviceSmsNumber": "+5543991869631"
                    }}
                ],
                "hasOfferCatalog": {{
                    "@type": "OfferCatalog",
                    "name": "Serviços de Manutenção de Ar Condicionado",
                    "itemListElement": [
                        {{
                            "@type": "Offer",
                            "itemOffered": {{
                                "@type": "Service",
                                "name": "Limpeza de Ar Condicionado"
                            }},
                            "price": "150.00",
                            "priceCurrency": "BRL",
                            "description": "Limpeza completa do sistema de ar condicionado"
                        }},
                        {{
                            "@type": "Offer",
                            "itemOffered": {{
                                "@type": "Service",
                                "name": "Recarga de Gás"
                            }},
                            "price": "200.00",
                            "priceCurrency": "BRL",
                            "description": "Recarga de gás refrigerante"
                        }},
                        {{
                            "@type": "Offer",
                            "itemOffered": {{
                                "@type": "Service",
                                "name": "Manutenção Preventiva"
                            }},
                            "price": "180.00",
                            "priceCurrency": "BRL",
                            "description": "Manutenção preventiva completa"
                        }}
                    ]
                }}
            }},
            {{
                "@type": "LocalBusiness",
                "@id": "https://zerograurefrigeracao.com.br/#business",
                "name": "Zero Grau Refrigeração",
                "description": "Especialistas em manutenção de ar condicionado em {palavra_chave} há mais de 10 anos. Técnicos certificados, atendimento 24h e garantia de 90 dias.",
                "url": "https://zerograurefrigeracao.com.br",
                "telephone": "+5543991869631",
                "email": "contato@zerograurefrigeracao.com.br",
                "address": {{
                    "@type": "PostalAddress",
                    "streetAddress": "Rua das Indústrias, 500",
                    "addressLocality": "{palavra_chave}",
                    "addressRegion": "SP",
                    "postalCode": "04000-000",
                    "addressCountry": "BR"
                }},
                "geo": {{
                    "@type": "GeoCoordinates",
                    "latitude": "-23.3000",
                    "longitude": "-51.1800"
                }},
                "openingHoursSpecification": [
                    {{
                        "@type": "OpeningHoursSpecification",
                        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                        "opens": "08:00",
                        "closes": "20:00"
                    }},
                    {{
                        "@type": "OpeningHoursSpecification",
                        "dayOfWeek": ["Saturday"],
                        "opens": "09:00",
                        "closes": "18:00"
                    }},
                    {{
                        "@type": "OpeningHoursSpecification",
                        "dayOfWeek": ["Sunday"],
                        "opens": "00:00",
                        "closes": "23:59",
                        "description": "Atendimento de emergência 24h"
                    }}
                ],
                "priceRange": "$$",
                "paymentAccepted": ["Cash", "Credit Card", "Debit Card", "Bank Transfer"],
                "currenciesAccepted": "BRL",
                "areaServed": {{
                    "@type": "GeoCircle",
                    "geoMidpoint": {{
                        "@type": "GeoCoordinates",
                        "latitude": "-23.3000",
                        "longitude": "-51.1800"
                    }},
                    "geoRadius": "50000"
                }},
                "serviceArea": {{
                    "@type": "GeoCircle",
                    "geoMidpoint": {{
                        "@type": "GeoCoordinates",
                        "latitude": "-23.3000",
                        "longitude": "-51.1800"
                    }},
                    "geoRadius": "50000"
                }},
                "hasOfferCatalog": {{
                    "@type": "OfferCatalog",
                    "name": "Catálogo de Serviços",
                    "itemListElement": [
                        {{
                            "@type": "Offer",
                            "itemOffered": {{
                                "@type": "Service",
                                "name": "Manutenção de Ar Condicionado"
                            }}
                        }},
                        {{
                            "@type": "Offer",
                            "itemOffered": {{
                                "@type": "Service",
                                "name": "Instalação de Ar Condicionado"
                            }}
                        }},
                        {{
                            "@type": "Offer",
                            "itemOffered": {{
                                "@type": "Service",
                                "name": "Conserto de Geladeiras"
                            }}
                        }}
                    ]
                }},
                "sameAs": [
                    "https://www.facebook.com/zerograurefrigeracao",
                    "https://www.instagram.com/zerograurefrigeracao",
                    "https://wa.me/5543991869631"
                ]
            }}
        ]
    }}
    </script>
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
                    <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20solicitar%20um%20orçamento%20para%20manutenção%20de%20ar%20condicionado%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-call" aria-label="Contato via WhatsApp para manutenção de ar condicionado em {palavra_chave}" style="background: #25D366; color: #fff; padding: 12px 24px; border-radius: 8px; display: flex; align-items: center; font-weight: bold; text-decoration: none; font-size: 18px;">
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
                        <h1>🔧 Manutenção de Ar Condicionado 24h em {palavra_chave}</h1>
                        
                        <p class="texto-destaque">
                            <strong>Manutenção profissional de ar condicionado em {palavra_chave} com qualidade garantida!</strong> Realizamos manutenção, limpeza e reparo de ar condicionado há mais de 10 anos, garantindo máxima eficiência energética, conforto térmico e durabilidade do equipamento. Atendemos todos os tipos: split, multi-split, cassete, piso-teto e centrais.
                        </p>
                        
                        <div class="alerta-importante">
                            <i class="fas fa-exclamation-triangle"></i>
                            <div>
                                <h4>Seu ar condicionado precisa de manutenção em {palavra_chave}?</h4>
                                <p>Não gela direito, faz ruído, vaza água ou consome muita energia? <strong>Não ignore os sinais!</strong> A manutenção preventiva evita problemas maiores e garante economia de energia.</p>
                            </div>
                        </div>
                        
                        <h3>Principais Serviços de Manutenção em {palavra_chave}</h3>
                        <div class="problemas-grid">
                            <div class="problema-item">
                                <i class="fas fa-broom"></i>
                                <div>
                                    <strong>Limpeza Completa</strong>
                                    <p>Limpeza de filtros, evaporador, condensador e sistema de drenagem</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-thermometer-half"></i>
                                <div>
                                    <strong>Recarga de Gás</strong>
                                    <p>Recarga de gás refrigerante e verificação de vazamentos</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-tools"></i>
                                <div>
                                    <strong>Reparo de Componentes</strong>
                                    <p>Reparo de compressor, ventilador, termostato e sistema elétrico</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-shield-alt"></i>
                                <div>
                                    <strong>Manutenção Preventiva</strong>
                                    <p>Inspeção completa e ajustes para prevenir problemas futuros</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-bolt"></i>
                                <div>
                                    <strong>Instalação e Remoção</strong>
                                    <p>Instalação de novos equipamentos e remoção de antigos</p>
                                </div>
                            </div>
                            <div class="problema-item">
                                <i class="fas fa-clock"></i>
                                <div>
                                    <strong>Atendimento 24h</strong>
                                    <p>Serviços de emergência disponíveis 24 horas por dia em {palavra_chave}</p>
                                </div>
                            </div>
                        </div>

                        <div class="secao-vantagens">
                            <h3>Por que Escolher a Zero Grau para Manutenção em {palavra_chave}?</h3>
                            <div class="vantagens-grid">
                                <div class="vantagem-item">
                                    <i class="fas fa-search-plus"></i>
                                    <h4>Diagnóstico Preciso e Gratuito</h4>
                                    <p>Utilizamos equipamentos modernos para identificar exatamente o problema sem custos adicionais</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-certificate"></i>
                                    <h4>Técnicos Certificados</h4>
                                    <p>Equipe especializada com certificações das principais marcas do mercado</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-clock"></i>
                                    <h4>Atendimento 24h</h4>
                                    <p>Serviços de emergência disponíveis 24 horas por dia em {palavra_chave}</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-shield-alt"></i>
                                    <h4>Garantia de 90 Dias</h4>
                                    <p>Cobertura completa em serviços e peças substituídas</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-leaf"></i>
                                    <h4>Eficiência Energética</h4>
                                    <p>Manutenção otimizada para máxima economia de energia</p>
                                </div>
                                <div class="vantagem-item">
                                    <i class="fas fa-tags"></i>
                                    <h4>Preço Justo</h4>
                                    <p>Orçamento transparente com os melhores preços da região de {palavra_chave}</p>
                                </div>
                            </div>
                        </div>
                        
                        <h3>Nossos Serviços de Manutenção Incluem:</h3>
                        <div class="servicos-inclusos">
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Visita Técnica Gratuita</strong>
                                    <p>Avaliação completa do equipamento e diagnóstico preciso</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Limpeza Completa</strong>
                                    <p>Limpeza de todos os componentes internos e externos</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Verificação de Gás</strong>
                                    <p>Teste de pressão e recarga de gás refrigerante se necessário</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Testes de Funcionamento</strong>
                                    <p>Verificação completa do funcionamento após a manutenção</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Relatório Técnico</strong>
                                    <p>Documentação completa dos serviços realizados</p>
                                </div>
                            </div>
                            <div class="servico-incluso">
                                <i class="fas fa-check-circle"></i>
                                <div>
                                    <strong>Garantia de 90 Dias</strong>
                                    <p>Cobertura completa em serviços e peças substituídas</p>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="servico-imagem">
                        <img src="imagens/manutencao-ar-condicionado.webp" alt="Manutenção profissional de ar condicionado em {palavra_chave} - Zero Grau Refrigeração" loading="lazy">
                        <div class="cta-overlay">
                            <h3>Precisa de Manutenção em {palavra_chave}?</h3>
                            <p>Solicite um orçamento gratuito agora mesmo!</p>
                            <a href="https://wa.me/5543991869631?text=Olá!%20Gostaria%20de%20solicitar%20um%20orçamento%20para%20manutenção%20de%20ar%20condicionado%20em%20{palavra_chave}." target="_blank" rel="noopener" class="btn-whatsapp">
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
    with open(f"manutencao-ar-condicionado-{nome_arquivo}.html", "w", encoding="utf-8") as f:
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

        print(f"✅ Página gerada: manutencao-ar-condicionado-{{nome_arquivo}}.html")
    except Exception as e:
        print(f"❌ Erro ao processar '{{palavra}}': {{e}}") 