// Service Worker para Zero Grau Refrigeração
// Versão otimizada para performance e SEO

const CACHE_NAME = 'zero-grau-v1.2';
const STATIC_CACHE_NAME = 'zero-grau-static-v1.2';
const DYNAMIC_CACHE_NAME = 'zero-grau-dynamic-v1.2';

// Recursos para cache estático (sempre em cache)
const STATIC_ASSETS = [
    '/',
    '/index.html',
    '/style.css',
    '/subpaginas.css',
    '/script.new.js',
    '/imagens/logo-zero-grau.webp',
    '/imagens/banner-inicial.webp',
    '/site.webmanifest'
];

// Recursos para cache dinâmico (páginas de serviços)
const DYNAMIC_ASSETS_PATTERNS = [
    /\/servico-.+\.html$/,
    /\/imagens\/.+\.(webp|png|jpg|jpeg)$/,
    /fonts\.googleapis\.com/,
    /fonts\.gstatic\.com/
];

// Install Event - Cache recursos estáticos
self.addEventListener('install', event => {
    console.log('[SW] Installing Service Worker');
    
    event.waitUntil(
        caches.open(STATIC_CACHE_NAME)
            .then(cache => {
                console.log('[SW] Caching static assets');
                return cache.addAll(STATIC_ASSETS);
            })
            .then(() => {
                return self.skipWaiting();
            })
    );
});

// Activate Event - Limpar caches antigos
self.addEventListener('activate', event => {
    console.log('[SW] Activating Service Worker');
    
    event.waitUntil(
        caches.keys().then(cacheNames => {
            return Promise.all(
                cacheNames.map(cacheName => {
                    if (cacheName !== STATIC_CACHE_NAME && 
                        cacheName !== DYNAMIC_CACHE_NAME &&
                        cacheName !== CACHE_NAME) {
                        console.log('[SW] Deleting old cache:', cacheName);
                        return caches.delete(cacheName);
                    }
                })
            );
        }).then(() => {
            return self.clients.claim();
        })
    );
});

// Fetch Event - Estratégia de cache
self.addEventListener('fetch', event => {
    const { request } = event;
    const url = new URL(request.url);
    
    // Ignorar requests não GET
    if (request.method !== 'GET') {
        return;
    }
    
    // Ignorar requests para analytics, WhatsApp, etc.
    if (url.hostname.includes('google-analytics.com') ||
        url.hostname.includes('googletagmanager.com') ||
        url.hostname.includes('wa.me') ||
        url.hostname.includes('api.whatsapp.com')) {
        return;
    }
    
    // Estratégia Cache First para recursos estáticos
    if (isStaticAsset(request.url)) {
        event.respondWith(cacheFirst(request));
    }
    // Estratégia Network First para páginas HTML
    else if (request.destination === 'document') {
        event.respondWith(networkFirst(request));
    }
    // Estratégia Stale While Revalidate para outros recursos
    else {
        event.respondWith(staleWhileRevalidate(request));
    }
});

// Verificar se é recurso estático
function isStaticAsset(url) {
    return STATIC_ASSETS.some(asset => url.includes(asset)) ||
           url.includes('/imagens/logo-zero-grau.webp') ||
           url.includes('/style.css') ||
           url.includes('/script.new.js');
}

// Estratégia Cache First
async function cacheFirst(request) {
    try {
        const cachedResponse = await caches.match(request);
        if (cachedResponse) {
            return cachedResponse;
        }
        
        const networkResponse = await fetch(request);
        
        if (networkResponse.ok) {
            const cache = await caches.open(STATIC_CACHE_NAME);
            cache.put(request, networkResponse.clone());
        }
        
        return networkResponse;
    } catch (error) {
        console.log('[SW] Cache First failed:', error);
        
        // Fallback para página offline se disponível
        if (request.destination === 'document') {
            return caches.match('/offline.html') || 
                   new Response('Offline - Verifique sua conexão', { 
                       status: 503,
                       headers: { 'Content-Type': 'text/plain' }
                   });
        }
        
        throw error;
    }
}

// Estratégia Network First
async function networkFirst(request) {
    try {
        const networkResponse = await fetch(request);
        
        if (networkResponse.ok) {
            const cache = await caches.open(DYNAMIC_CACHE_NAME);
            cache.put(request, networkResponse.clone());
        }
        
        return networkResponse;
    } catch (error) {
        console.log('[SW] Network First failed, trying cache:', error);
        
        const cachedResponse = await caches.match(request);
        if (cachedResponse) {
            return cachedResponse;
        }
        
        // Fallback para página principal
        return caches.match('/') || 
               new Response('Página não disponível offline', { 
                   status: 503,
                   headers: { 'Content-Type': 'text/plain' }
               });
    }
}

// Estratégia Stale While Revalidate
async function staleWhileRevalidate(request) {
    const cache = await caches.open(DYNAMIC_CACHE_NAME);
    const cachedResponse = await cache.match(request);
    
    const fetchPromise = fetch(request).then(networkResponse => {
        if (networkResponse.ok) {
            cache.put(request, networkResponse.clone());
        }
        return networkResponse;
    }).catch(error => {
        console.log('[SW] Stale While Revalidate fetch failed:', error);
        return cachedResponse;
    });
    
    return cachedResponse || fetchPromise;
}

// Message handling para controle manual do cache
self.addEventListener('message', event => {
    if (event.data && event.data.type) {
        switch (event.data.type) {
            case 'SKIP_WAITING':
                self.skipWaiting();
                break;
            case 'CLEAR_CACHE':
                clearAllCaches();
                break;
            case 'CACHE_URLS':
                if (event.data.urls) {
                    cacheUrls(event.data.urls);
                }
                break;
        }
    }
});

// Limpar todos os caches
async function clearAllCaches() {
    const cacheNames = await caches.keys();
    await Promise.all(
        cacheNames.map(cacheName => caches.delete(cacheName))
    );
    console.log('[SW] All caches cleared');
}

// Cache URLs específicas
async function cacheUrls(urls) {
    const cache = await caches.open(DYNAMIC_CACHE_NAME);
    await cache.addAll(urls);
    console.log('[SW] URLs cached:', urls);
}

// Background Sync para melhor UX
self.addEventListener('sync', event => {
    if (event.tag === 'contact-form') {
        event.waitUntil(syncContactForm());
    }
});

async function syncContactForm() {
    // Implementar sincronização de formulários quando voltar online
    console.log('[SW] Syncing contact form submissions');
}

// Push notifications (se necessário no futuro)
self.addEventListener('push', event => {
    if (event.data) {
        const options = {
            body: event.data.text(),
            icon: '/imagens/icon-192x192.png',
            badge: '/imagens/icon-72x72.png',
            tag: 'zero-grau-notification',
            actions: [
                {
                    action: 'open',
                    title: 'Abrir Site'
                },
                {
                    action: 'close',
                    title: 'Fechar'
                }
            ]
        };
        
        event.waitUntil(
            self.registration.showNotification('Zero Grau Refrigeração', options)
        );
    }
});

// Notification click handling
self.addEventListener('notificationclick', event => {
    event.notification.close();
    
    if (event.action === 'open') {
        event.waitUntil(
            clients.openWindow('/')
        );
    }
});

console.log('[SW] Service Worker loaded successfully'); 