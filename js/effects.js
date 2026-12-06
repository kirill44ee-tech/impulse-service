document.addEventListener('DOMContentLoaded', () => {
    // 1. Печатная машинка
    const typingElement = document.getElementById('typing-text');
    const words = ["быстрый ремонт", "точную диагностику", "честные цены"];
    let wordIndex = 0, charIndex = 0, isDeleting = false;

    function type() {
        const currentWord = words[wordIndex];
        if (isDeleting) {
            typingElement.textContent = currentWord.substring(0, charIndex - 1);
            charIndex--;
        } else {
            typingElement.textContent = currentWord.substring(0, charIndex + 1);
            charIndex++;
        }
        let typeSpeed = isDeleting ? 30 : 70;
        if (!isDeleting && charIndex === currentWord.length) { typeSpeed = 2000; isDeleting = true; } 
        else if (isDeleting && charIndex === 0) { isDeleting = false; wordIndex = (wordIndex + 1) % words.length; typeSpeed = 500; }
        setTimeout(type, typeSpeed);
    }
    if(typingElement) type();

    // 2. Счетчики
    const counters = document.querySelectorAll('.counter');
    const animateCounter = (counter) => {
        const target = +counter.getAttribute('data-target');
        const suffix = counter.getAttribute('data-suffix') || '';
        const speed = 200;
        const updateCount = () => {
            const current = +counter.innerText.replace(suffix, '');
            const inc = target / speed;
            if (current < target) { 
                counter.innerText = Math.ceil(current + inc) + suffix; 
                setTimeout(updateCount, 20); 
            } 
            else { counter.innerText = target + suffix; }
        };
        updateCount();
    };
    const counterObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) { animateCounter(entry.target); observer.unobserve(entry.target); }
        });
    }, { threshold: 0.5 });
    counters.forEach(counter => counterObserver.observe(counter));

    // 3. Параллакс
    const parallaxElements = document.querySelectorAll('.parallax');
    document.addEventListener('mousemove', (e) => {
        const x = (window.innerWidth - e.pageX * 2) / 100;
        const y = (window.innerHeight - e.pageY * 2) / 100;
        parallaxElements.forEach(el => {
            const speed = el.getAttribute('data-speed');
            el.style.transform = `translate(${x * speed}px, ${y * speed}px)`;
        });
    });

    // 4. 3D карточки
    const tiltCards = document.querySelectorAll('.tilt-card');
    tiltCards.forEach(card => {
        card.addEventListener('mousemove', (e) => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;
            const rotateX = ((y - centerY) / centerY) * -10;
            const rotateY = ((x - centerX) / centerX) * 10;
            card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale(1.02)`;
        });
        card.addEventListener('mouseleave', () => {
            card.style.transform = `perspective(1000px) rotateX(0) rotateY(0) scale(1)`;
        });
    });

    // 5. ИДЕАЛЬНАЯ КАРУСЕЛЬ (ПО ОДНОЙ КАРТИНКЕ)
    const track = document.getElementById('carouselTrack');
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    
    if(track && prevBtn && nextBtn) {
        let currentIndex = 0;
        
        function updateCarousel() {
            const items = document.querySelectorAll('.gallery-item');
            if(items.length === 0) return;
            
            // Берем точную ширину карточки и добавляем отступ (gap: 20px)
            const itemWidth = items[0].offsetWidth;
            const gap = 20; 
            const offset = -(itemWidth + gap) * currentIndex;
            
            // Определяем, сколько карточек влезает на экран
            let itemsToShow = 2; // На ПК
            if (window.innerWidth <= 768) itemsToShow = 1; // На телефоне
            
            const maxIndex = items.length - itemsToShow;
            
            // Блокируем кнопки, если мы в начале или в конце
            if (currentIndex <= 0) {
                prevBtn.classList.add('disabled');
            } else {
                prevBtn.classList.remove('disabled');
            }

            if (currentIndex >= maxIndex) {
                nextBtn.classList.add('disabled');
            } else {
                nextBtn.classList.remove('disabled');
            }

            // Не даем уехать за пределы
            if (currentIndex > maxIndex) currentIndex = maxIndex;
            if (currentIndex < 0) currentIndex = 0;

            track.style.transform = `translateX(${offset}px)`;
        }

        nextBtn.addEventListener('click', () => {
            if(!nextBtn.classList.contains('disabled')) {
                currentIndex++;
                updateCarousel();
            }
        });

        prevBtn.addEventListener('click', () => {
            if(!prevBtn.classList.contains('disabled')) {
                currentIndex--;
                updateCarousel();
            }
        });

        // При ресайзе окна возвращаем все в исходное состояние
        window.addEventListener('resize', () => {
            currentIndex = 0;
            updateCarousel();
        });

        // Запускаем после полной загрузки, чтобы ширина карточек была точной
        setTimeout(updateCarousel, 100);
    }
});