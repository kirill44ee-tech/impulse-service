document.addEventListener('DOMContentLoaded', () => {
    // 1. Умная шапка при скролле
    const header = document.getElementById('header');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) { header.classList.add('scrolled'); } 
        else { header.classList.remove('scrolled'); }
    });

    // 2. Анимация появления элементов
    const reveals = document.querySelectorAll('.reveal');
    const revealOptions = { threshold: 0.15, rootMargin: "0px 0px -50px 0px" };
    const revealOnScroll = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                observer.unobserve(entry.target);
            }
        });
    }, revealOptions);
    reveals.forEach(reveal => revealOnScroll.observe(reveal));

    // 3. Мобильное меню
    const mobileBtn = document.getElementById('mobile-menu-btn');
    const navLinks = document.getElementById('nav-links');

    // Функция открытия/закрытия
    mobileBtn.addEventListener('click', (e) => {
        e.stopPropagation(); // Останавливаем всплытие, чтобы клик по кнопке не закрывал меню сразу же
        
        if(navLinks.style.display === 'flex') { 
            navLinks.style.display = 'none'; 
        } 
        else {
            navLinks.style.display = 'flex'; 
            navLinks.style.flexDirection = 'column';
            navLinks.style.position = 'absolute'; 
            navLinks.style.top = '80px';
            navLinks.style.left = '0'; 
            navLinks.style.width = '100%';
            navLinks.style.background = '#fff'; 
            navLinks.style.padding = '20px';
            navLinks.style.boxShadow = '0 10px 10px rgba(0,0,0,0.1)';
            navLinks.style.zIndex = '99'; // Чтобы меню было поверх контента
        }
    });

    // Закрытие меню при клике на свободную область (вне меню и кнопки)
    document.addEventListener('click', (e) => {
        if (navLinks.style.display === 'flex') {
            // Если клик был НЕ по меню и НЕ по кнопке
            if (!navLinks.contains(e.target) && !mobileBtn.contains(e.target)) {
                navLinks.style.display = 'none';
            }
        }
    });

    // Закрытие меню при клике на любую ссылку внутри него
    const navLinksItems = navLinks.querySelectorAll('a');
    navLinksItems.forEach(link => {
        link.addEventListener('click', () => {
            navLinks.style.display = 'none';
        });
    });
});