// Funções extraídas de script.new.js e exportadas individualmente

export function initMobileMenu() {
    const menuToggle = document.getElementById('menu-toggle');
    const navMenu = document.getElementById('nav-menu');
    if (!menuToggle || !navMenu) return;
    let isMenuOpen = false;
    addMobileContactButtons();
    menuToggle.addEventListener('click', e => {
        e.preventDefault(); e.stopPropagation();
        isMenuOpen = !isMenuOpen;
        isMenuOpen ? openMobileMenu() : closeMobileMenu();
    });
    function openMobileMenu() {
        menuToggle.classList.add('active');
        navMenu.classList.add('active');
        menuToggle.setAttribute('aria-expanded','true');
        document.body.style.overflow='hidden';
        setTimeout(()=>navMenu.classList.add('menu-animations-active'),100);
    }
    function closeMobileMenu(){
        isMenuOpen=false;
        menuToggle.classList.remove('active');
        navMenu.classList.remove('active','menu-animations-active');
        menuToggle.setAttribute('aria-expanded','false');
        document.body.style.overflow='';
    }
    navMenu.querySelectorAll('.nav-link').forEach(link=>{
        link.addEventListener('click',function(e){
            const href=this.getAttribute('href');
            if(href && href.startsWith('#')){e.preventDefault();const target=document.querySelector(href);if(target){closeMobileMenu();setTimeout(()=>target.scrollIntoView({behavior:'smooth',block:'start'}),400);}}
            else if(isMenuOpen){closeMobileMenu();}
        });
    });
    document.addEventListener('click',e=>{if(isMenuOpen&&!navMenu.contains(e.target)&&!menuToggle.contains(e.target))closeMobileMenu();});
    document.addEventListener('keydown',e=>{if(e.key==='Escape'&&isMenuOpen)closeMobileMenu();});
    window.addEventListener('resize',()=>{if(window.innerWidth>=992&&isMenuOpen)closeMobileMenu();});
    function addMobileContactButtons(){if(navMenu.querySelector('.mobile-contact-buttons'))return;const div=document.createElement('div');div.className='mobile-contact-buttons';div.innerHTML=`<a href="tel:+5543991869631" class="mobile-btn-call" aria-label="Ligar para (43) 99186-9631"><i class="fas fa-phone" aria-hidden="true"></i><span>(43) 99186-9631</span></a><a href="https://wa.me/5543991869631" target="_blank" rel="noopener" class="mobile-btn-whatsapp" aria-label="Entrar em contato via WhatsApp"><i class="fab fa-whatsapp" aria-hidden="true"></i><span>WhatsApp</span></a>`;navMenu.appendChild(div);}
}

export function initFAQ(){const items=document.querySelectorAll('.faq-item');items.forEach(item=>{const q=item.querySelector('.faq-question');if(q){q.addEventListener('click',()=>{const active=item.classList.contains('active');items.forEach(o=>o!==item&&o.classList.remove('active'));item.classList.toggle('active',!active);});}});}

export function initContactForm(){const form=document.getElementById('contact-form');if(!form)return;form.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(form);const msg=`Olá! Vim do site da Zero Grau Refrigeração.%0A%0A*Nome:* ${d.get('nome')}%0A*Email:* ${d.get('email')}%0A*Telefone:* ${d.get('telefone')}%0A*Mensagem:* ${d.get('mensagem')}`;window.open(`https://wa.me/5543991869631?text=${msg}`,'_blank');form.reset();alert('Mensagem enviada! Você será redirecionado para o WhatsApp.');});}

export function initSmoothScroll(){document.querySelectorAll('a[href^="#"]').forEach(link=>{link.addEventListener('click',e=>{e.preventDefault();const id=link.getAttribute('href');const target=document.querySelector(id);if(target){window.scrollTo({top:target.offsetTop-120,behavior:'smooth'});}});});}

export function initActiveNavigation(){const sections=document.querySelectorAll('section[id]');const links=document.querySelectorAll('.nav-link');let ticking=false;function update(){if(!ticking){requestAnimationFrame(()=>{let current='';const pos=window.scrollY+120;sections.forEach(s=>{const top=s.offsetTop;const h=s.offsetHeight;if(pos>=top&&pos<top+h)current=s.id;});if(window.scrollY<100)current='inicio';links.forEach(l=>{l.classList.remove('active');const href=l.getAttribute('href');if(href&&href.includes(`#${current}`))l.classList.add('active');});ticking=false;});ticking=true;}}
window.addEventListener('scroll',update,{passive:true});update();}

export function initServicesToggle(){
  const btn=document.getElementById('toggle-services');
  const add=document.getElementById('additional-services');
  const main=document.querySelector('.services-grid');
  const allCards = add ? add.querySelectorAll('.service-card') : [];
  if(!btn||!add)return;
  if(main){Object.assign(main.style,{display:'grid',opacity:'1',visibility:'visible'});}
  let expanded=false;
  Object.assign(add.style,{maxHeight:'0px',opacity:'0',overflow:'hidden',visibility:'hidden'});
  add.setAttribute('aria-hidden','true');
  btn.addEventListener('click',()=>{
    expanded=!expanded;
    btn.setAttribute('aria-expanded',expanded);
    add.setAttribute('aria-hidden',!expanded);
    if(expanded){
      // Calcula a altura real dos cards adicionais
      let totalHeight = 0;
      allCards.forEach(card => {
        totalHeight += card.offsetHeight + parseInt(window.getComputedStyle(card).marginBottom || 0);
      });
      totalHeight += 50; // buffer extra
      add.style.maxHeight=totalHeight+'px';
      add.style.opacity='1';
      add.style.visibility='visible';
      add.style.overflow='hidden';
      btn.querySelector('.toggle-text').textContent='Ver Menos Serviços Especializados';
    }else{
      add.style.maxHeight='0px';
      add.style.opacity='0';
      add.style.visibility='hidden';
      add.style.overflow='hidden';
      btn.querySelector('.toggle-text').textContent='Ver Todos os Nossos 15 Serviços Especializados';
    }
  });
}

export function initCounterAnimation(){const counters=document.querySelectorAll('[data-count]');const obsOptions={threshold:0.5,rootMargin:'0px 0px -50px 0px'};const observer=new IntersectionObserver(entries=>{entries.forEach(entry=>{if(entry.isIntersecting&&!entry.target.classList.contains('counted')){entry.target.classList.add('counted');animateCounter(entry.target);} });},obsOptions);counters.forEach(c=>observer.observe(c));}
function animateCounter(el){const target=parseInt(el.getAttribute('data-count'));const increment=target<=50?1:Math.ceil(target/100);let current=0;const timer=setInterval(()=>{current+=increment;if(current>=target){current=target;clearInterval(timer);}el.textContent=target>=1000?Math.floor(current).toLocaleString('pt-BR')+'+':Math.floor(current)+'+';},20);}

export function initScrollEffects(){const opts={threshold:0.1,rootMargin:'0px 0px -50px 0px'};const observer=new IntersectionObserver(entries=>{entries.forEach(entry=>{if(entry.isIntersecting){entry.target.style.opacity='1';entry.target.style.transform='translateY(0)';}});},opts);document.querySelectorAll('.service-card, .feature, .faq-item, .problema-item, .vantagem-item').forEach(el=>{Object.assign(el.style,{opacity:'0',transform:'translateY(30px)',transition:'opacity 0.6s ease, transform 0.6s ease'});observer.observe(el);});} 