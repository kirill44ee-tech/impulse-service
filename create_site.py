import os

site_files = {
    "index.html": """<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Импульс Сервис | Ремонт и продажа бытовой техники</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="css/style.css">
    <link rel="stylesheet" href="css/animations.css">
</head>
<body>
    <header id="header">
        <div class="container nav-container">
            <div class="logo"><i class="fa-solid fa-bolt"></i> Импульс Сервис</div>
            <nav class="nav-links" id="nav-links">
                <a href="#services">Ремонт</a>
                <a href="#sales">Б/У Техника</a>
                <a href="#features">Особенности</a>
                <a href="#reviews">Отзывы</a>
                <a href="#contacts">Контакты</a>
            </nav>
            <div class="header-contact">
                <a href="tel:+79097140000" class="phone">+7 (909) 714-XX-XX</a>
                <a href="#contacts" class="btn magnetic">Вызвать мастера</a>
            </div>
            <div class="mobile-menu-btn" id="mobile-menu-btn"><i class="fa-solid fa-bars"></i></div>
        </div>
    </header>

    <section class="hero">
        <div class="hero-overlay"></div>
        <div class="blob blob-1 parallax" data-speed="2"></div>
        <div class="blob blob-2 parallax" data-speed="-2"></div>
        
        <img src="assets/images/master.jpg" alt="Мастер по ремонту" class="hero-master-img">

        <div class="container hero-content">
            <div class="rating-badge reveal"><span>4.9</span> 18 отзывов на Яндекс Картах</div>
            <h1 class="reveal">Мы предлагаем <br><span class="typing-text" id="typing-text"></span></h1>
            <p class="reveal">Проводим быструю диагностику, называем честные цены и даем гарантию на все работы. Вернем вашу технику к жизни!</p>
            <div class="reveal"><a href="#contacts" class="btn btn-large magnetic">Заказать звонок</a></div>
        </div>
    </section>

    <section id="stats" class="stats-section">
        <div class="container stats-grid">
            <div class="stat-item reveal">
                <div class="stat-number counter" data-target="1500">0</div>
                <div class="stat-label">Успешных ремонтов</div>
            </div>
            <div class="stat-item reveal" style="transition-delay: 0.1s;">
                <div class="stat-number counter" data-target="10">0</div>
                <div class="stat-label">Лет опыта</div>
            </div>
            <div class="stat-item reveal" style="transition-delay: 0.2s;">
                <div class="stat-number counter" data-target="100" data-suffix="%">0</div>
                <div class="stat-label">гарантия качества</div>
            </div>
        </div>
    </section>

    <!-- РЕМОНТ ТЕХНИКИ (Обновленные цены с Яндекса) -->
    <section id="services" class="section">
        <div class="container">
            <h2 class="section-title reveal">Ремонт бытовой техники</h2>
            <div class="services-grid">
                <div class="service-card reveal tilt-card">
                    <div class="service-icon"><i class="fa-solid fa-jug-detergent"></i></div>
                    <h3>Ремонт стиральных машин</h3>
                    <p>Ремонт стиральных и сушильных машин. Возможен выезд мастера на дом.</p>
                    <div class="price">от 1000 ₽</div>
                </div>
                <div class="service-card reveal tilt-card" style="transition-delay: 0.1s;">
                    <div class="service-icon"><i class="fa-solid fa-sink"></i></div>
                    <h3>Ремонт посудомоечных машин</h3>
                    <p>Ремонт посудомоечных машин на дому или в сервисном центре.</p>
                    <div class="price">от 1000 ₽</div>
                </div>
                <div class="service-card reveal tilt-card" style="transition-delay: 0.2s;">
                    <div class="service-icon"><i class="fa-solid fa-box"></i></div>
                    <h3>Ремонт микроволновых печей</h3>
                    <p>Ремонт СВЧ-печей любой сложности. Замена магнетронов и плат.</p>
                    <div class="price">от 500 ₽</div>
                </div>
                <div class="service-card reveal tilt-card" style="transition-delay: 0.1s;">
                    <div class="service-icon"><i class="fa-solid fa-fire-burner"></i></div>
                    <h3>Ремонт варочных панелей</h3>
                    <p>Ремонт варочных панелей. Электрические и индукционные поверхности.</p>
                    <div class="price">от 1000 ₽</div>
                </div>
                <div class="service-card reveal tilt-card" style="transition-delay: 0.2s;">
                    <div class="service-icon"><i class="fa-solid fa-microchip"></i></div>
                    <h3>Ремонт модулей и плат</h3>
                    <p>Ремонт любой сложности. Пайка и замена деталей плат управления.</p>
                    <div class="price">от 2500 ₽</div>
                </div>
                <div class="service-card reveal tilt-card" style="transition-delay: 0.3s;">
                    <div class="service-icon"><i class="fa-solid fa-stethoscope"></i></div>
                    <h3>Диагностика электронных модулей</h3>
                    <p>Выявление неисправностей плат управления стиральных машин и холодильников.</p>
                    <div class="price">от 700 ₽</div>
                </div>
            </div>
        </div>
    </section>

    <!-- НОВЫЙ РАЗДЕЛ: ПРОДАЖА Б/У ТЕХНИКИ -->
    <section id="sales" class="section gallery-bg">
        <div class="container">
            <h2 class="section-title reveal">Продажа б/у техники с гарантией</h2>
            <div class="services-grid">
                <div class="service-card reveal tilt-card" style="border-top-color: #22c55e;">
                    <div class="service-icon"><i class="fa-solid fa-jug-detergent" style="color: #22c55e;"></i></div>
                    <h3>Стиральные машины б/у</h3>
                    <p>Полностью проверенные стиральные машины с гарантией. Возможна доставка и установка.</p>
                    <div class="price">от 7000 ₽</div>
                </div>
                <div class="service-card reveal tilt-card" style="border-top-color: #22c55e; transition-delay: 0.1s;">
                    <div class="service-icon"><i class="fa-solid fa-box" style="color: #22c55e;"></i></div>
                    <h3>Микроволновые печи б/у</h3>
                    <p>Микроволновые печи (СВЧ) в отличном состоянии с проверкой и гарантией.</p>
                    <div class="price">от 3000 ₽</div>
                </div>
            </div>
        </div>
    </section>

    <!-- НОВЫЙ РАЗДЕЛ: ОСОБЕННОСТИ И СЕРВИС -->
    <section id="features" class="section">
        <div class="container">
            <h2 class="section-title reveal">Наши особенности</h2>
            <div class="features-grid reveal">
                <div class="feature-item"><i class="fa-solid fa-shield-halved"></i> Гарантия на все работы</div>
                <div class="feature-item"><i class="fa-solid fa-truck-fast"></i> Выезд на дом и доставка</div>
                <div class="feature-item"><i class="fa-solid fa-screwdriver-wrench"></i> Установка и настройка</div>
                <div class="feature-item"><i class="fa-solid fa-credit-card"></i> Оплата картой и СБП</div>
                <div class="feature-item"><i class="fa-solid fa-wifi"></i> Wi-Fi в сервисе</div>
                <div class="feature-item"><i class="fa-solid fa-dog"></i> Можно с собакой</div>
                <div class="feature-item"><i class="fa-solid fa-gears"></i> Сервисное обслуживание</div>
            </div>
        </div>
    </section>

    <!-- ГАЛЕРЕЯ (Ваши фото) -->
    <section id="gallery" class="section gallery-bg">
        <div class="container">
            <h2 class="section-title reveal">Примеры наших работ</h2>
            <div class="carousel-wrapper reveal">
                <button class="carousel-btn prev" id="prevBtn"><i class="fa-solid fa-chevron-left"></i></button>
                
                <div class="carousel-container">
                    <div class="carousel-track" id="carouselTrack">
                        <div class="gallery-item">
                            <img src="assets/images/1.webp" alt="Ремонт духового шкафа">
                            <div class="gallery-overlay"><span>Ремонт духового шкафа</span></div>
                        </div>
                        <div class="gallery-item">
                            <img src="assets/images/2.webp" alt="Ремонт стиральной машины">
                            <div class="gallery-overlay"><span>Ремонт стиральной машины</span></div>
                        </div>
                        <div class="gallery-item">
                            <img src="assets/images/3.webp" alt="Ремонт микроволновой печи">
                            <div class="gallery-overlay"><span>Ремонт микроволновой печи</span></div>
                        </div>
                    </div>
                </div>

                <button class="carousel-btn next" id="nextBtn"><i class="fa-solid fa-chevron-right"></i></button>
            </div>
        </div>
    </section>

    <!-- ДОПОЛНИТЕЛЬНАЯ ИНФОРМАЦИЯ -->
    <section class="section" style="padding-top: 20px;">
        <div class="container">
            <div class="info-grid reveal">
                <div class="info-block">
                    <h3><i class="fa-solid fa-list-check" style="color: var(--accent);"></i> Ремонтируем всё:</h3>
                    <p>Гладильные системы, крупная бытовая техника, микроволновые печи, кофемашины, парогенераторы, стиральные машины, посудомоечные машины, холодильники, телевизоры, духовки, электроплиты, пылесосы, сушильные машины.</p>
                </div>
                <div class="info-block">
                    <h3><i class="fa-solid fa-money-bill-wave" style="color: var(--accent);"></i> Способы оплаты:</h3>
                    <p>QR-код, наличные, банковский перевод, оплата картой, СБП.</p>
                    <h3 style="margin-top: 20px;"><i class="fa-solid fa-tags" style="color: var(--accent);"></i> Акции:</h3>
                    <p>Скидки на ремонт и покупку техники.</p>
                </div>
                <div class="info-block">
                    <h3><i class="fa-solid fa-clock" style="color: var(--accent);"></i> Время доставки:</h3>
                    <p>В течение дня.</p>
                    <h3 style="margin-top: 20px;"><i class="fa-solid fa-paw" style="color: var(--accent);"></i> Посещение с животными:</h3>
                    <p>Разрешено со всеми животными.</p>
                </div>
            </div>
        </div>
    </section>

    <section id="reviews" class="section">
        <div class="container">
            <h2 class="section-title reveal">Что о нас говорят</h2>
            <div class="reviews-grid">
                <div class="review-card reveal">
                    <div class="stars"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i></div>
                    <p class="review-text">Огромное спасибо за быстрый и качественный ремонт! Стиральная машина перестала сливать воду, друзья посоветовали этот сервис.</p>
                    <div class="review-author">Александр Корепанов</div>
                    <a href="https://yandex.ru/profile/204814911703?lang=ru" target="_blank" class="review-link">Читать отзыв на Яндексе <i class="fa-solid fa-arrow-up-right-from-square"></i></a>
                </div>
                <div class="review-card reveal" style="transition-delay: 0.1s;">
                    <div class="stars"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i></div>
                    <p class="review-text">Очень доволен обслуживанием. Приобрёл стиральную машину с подключением. Мастер приехал вовремя, всё быстро установил и настроил.</p>
                    <div class="review-author">Илья</div>
                    <a href="https://yandex.ru/profile/204814911703?lang=ru" target="_blank" class="review-link">Читать отзыв на Яндексе <i class="fa-solid fa-arrow-up-right-from-square"></i></a>
                </div>
            </div>
            <div class="reviews-all-btn-wrapper reveal" style="text-align: center; margin-top: 40px;">
                <a href="https://yandex.ru/maps/org/impuls_servis/204814911703/reviews/" target="_blank" class="btn">Все отзывы на Яндекс Картах</a>
            </div>
        </div>
    </section>

    <section id="contacts" class="contacts-section">
        <div class="container">
            <div class="contacts-grid">
                <div class="contact-info reveal">
                    <h2>Наши контакты</h2>
                    <div class="contact-item">
                        <i class="fa-solid fa-phone"></i>
                        <div><h4>Телефон</h4><a href="tel:+79097140000">+7 (909) 714-XX-XX</a></div>
                    </div>
                    <div class="contact-item">
                        <i class="fa-solid fa-location-dot"></i>
                        <div><h4>Адрес</h4><p>ул. Пушкинская, 116</p></div>
                    </div>
                    <div class="contact-item">
                        <i class="fa-regular fa-clock"></i>
                        <div><h4>Режим работы</h4><p>Пн-Пт: 10:00–18:00<br>Сб-Вс: Выходной</p></div>
                    </div>
                </div>
                <div class="map-container reveal">
                    <iframe src="https://yandex.ru/map-widget/v1/?ll=53.218368%2C56.834506&z=16&pt=53.218368,56.834506,pm2rdm" allowfullscreen="true"></iframe>
                </div>
            </div>
            <div class="footer-bottom">&copy; 2024 Импульс Сервис. Ремонт и продажа бытовой техники.</div>
        </div>
    </section>
    <script src="js/main.js"></script>
    <script src="js/effects.js"></script>
</body>
</html>""",

    "css/style.css": """/* Базовые стили */
:root {
    --primary: #1e3a8a; --accent: #f97316; --bg-light: #f8fafc;
    --text-dark: #1e293b; --text-gray: #64748b; --white: #ffffff;
    --shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1); --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    --transition: all 0.3s ease;
}
* { margin: 0; padding: 0; box-sizing: border-box; }
html { scroll-behavior: smooth; }
body { font-family: 'Inter', sans-serif; color: var(--text-dark); background-color: var(--bg-light); line-height: 1.6; overflow-x: hidden; }
.container { width: 100%; max-width: 1200px; margin: 0 auto; padding: 0 20px; }

header { background-color: rgba(255, 255, 255, 0.9); backdrop-filter: blur(10px); position: fixed; width: 100%; top: 0; z-index: 100; transition: var(--transition); }
header.scrolled { box-shadow: var(--shadow); background-color: rgba(255, 255, 255, 0.98); }
.nav-container { display: flex; justify-content: space-between; align-items: center; height: 80px; }
.logo { font-size: 24px; font-weight: 700; color: var(--primary); display: flex; align-items: center; gap: 10px; }
.logo i { color: var(--accent); }
.nav-links { display: flex; gap: 25px; }
.nav-links a { text-decoration: none; color: var(--text-dark); font-weight: 500; transition: var(--transition); font-size: 15px; }
.nav-links a:hover { color: var(--accent); }
.header-contact { display: flex; align-items: center; gap: 15px; }
.phone { font-weight: 700; font-size: 18px; color: var(--text-dark); text-decoration: none; }
.mobile-menu-btn { display: none; font-size: 24px; cursor: pointer; color: var(--primary); }

.btn { display: inline-block; background-color: var(--accent); color: var(--white); padding: 12px 24px; border-radius: 8px; text-decoration: none; font-weight: 600; border: none; cursor: pointer; transition: var(--transition); }
.btn:hover { background-color: #ea580c; }
.btn-large { font-size: 18px; padding: 16px 32px; }

.hero { padding: 160px 0 100px; position: relative; background: linear-gradient(135deg, #e0f2fe 0%, #bae6fd 100%); overflow: hidden; }
.hero-overlay { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: radial-gradient(circle at top right, rgba(255,255,255,0.4) 0%, transparent 60%); z-index: 1; }
.hero-content { position: relative; z-index: 2; max-width: 700px; }
.hero h1 { font-size: clamp(32px, 5vw, 48px); line-height: 1.2; margin-bottom: 20px; color: var(--primary); }
.rating-badge { display: inline-flex; align-items: center; background: var(--white); padding: 8px 16px; border-radius: 50px; box-shadow: var(--shadow); margin-bottom: 20px; font-weight: 600; }
.rating-badge span { background: #22c55e; color: white; padding: 2px 8px; border-radius: 4px; margin-right: 10px; }
.hero p { font-size: 18px; color: var(--text-dark); font-weight: 500; margin-bottom: 30px; }

.hero-master-img { position: absolute; bottom: 0; right: 0; height: 100%; max-width: 50%; object-fit: contain; object-position: bottom right; z-index: 1; mix-blend-mode: multiply; pointer-events: none; }

.stats-section { padding: 60px 0; background: var(--white); position: relative; z-index: 2; }
.stats-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 30px; text-align: center; }
.stat-number { font-size: 42px; font-weight: 700; color: var(--accent); }
.stat-label { font-size: 16px; color: var(--text-gray); font-weight: 500; }

.section { padding: 80px 0; }
.section-title { text-align: center; font-size: 36px; margin-bottom: 50px; color: var(--primary); }
.gallery-bg { background-color: var(--white); }

/* Карточки услуг */
.services-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px; }
.service-card { background: var(--white); border-radius: 16px; padding: 30px; box-shadow: var(--shadow); border-top: 4px solid var(--accent); transition: box-shadow 0.3s; text-align: center; }
.service-card:hover { box-shadow: var(--shadow-lg); }
.service-icon { font-size: 40px; color: var(--primary); margin-bottom: 20px; display: flex; justify-content: center; align-items: center; }
.service-card h3 { font-size: 20px; margin-bottom: 10px; }
.service-card p { color: var(--text-gray); font-size: 15px; margin-bottom: 20px; }
.price { font-size: 24px; font-weight: 700; color: var(--accent); }

/* Особенности */
.features-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; }
.feature-item { background: var(--white); padding: 20px; border-radius: 12px; box-shadow: var(--shadow); display: flex; align-items: center; gap: 15px; font-weight: 500; }
.feature-item i { color: #22c55e; font-size: 20px; }

/* Доп. Информация */
.info-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px; background: var(--white); padding: 40px; border-radius: 16px; box-shadow: var(--shadow); }
.info-block h3 { margin-bottom: 15px; color: var(--primary); font-size: 18px; display: flex; align-items: center; gap: 10px; }
.info-block p { color: var(--text-gray); font-size: 15px; line-height: 1.7; }

/* Карусель */
.carousel-wrapper { position: relative; display: flex; align-items: center; gap: 15px; width: 100%; }
.carousel-container { overflow: hidden; width: 100%; border-radius: 16px; }
.carousel-track { display: flex; gap: 20px; transition: transform 0.4s ease-in-out; width: 100%; justify-content: flex-start; }
.gallery-item { position: relative; flex: 0 0 calc(50% - 10px); flex-shrink: 0; border-radius: 16px; overflow: hidden; box-shadow: var(--shadow); cursor: pointer; height: 300px; background: #e2e8f0; }
.gallery-item img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.5s ease; }
.gallery-item:hover img { transform: scale(1.1); }
.gallery-overlay { position: absolute; bottom: 0; left: 0; width: 100%; height: 100%; padding: 20px; background: linear-gradient(to top, rgba(0,0,0,0.8), transparent); color: white; font-weight: 600; opacity: 0; transition: opacity 0.3s ease; display: flex; align-items: flex-end; }
.gallery-item:hover .gallery-overlay { opacity: 1; }
.carousel-btn { background: var(--white); border: 1px solid #e2e8f0; color: var(--primary); width: 45px; height: 45px; border-radius: 50%; cursor: pointer; box-shadow: var(--shadow); display: flex; justify-content: center; align-items: center; transition: var(--transition); z-index: 10; flex-shrink: 0; }
.carousel-btn:hover { background: var(--primary); color: var(--white); border-color: var(--primary); }
.carousel-btn.disabled { opacity: 0.5; cursor: not-allowed; }

/* Отзывы */
.reviews-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px; }
.review-card { background: var(--white); padding: 30px; border-radius: 16px; position: relative; box-shadow: var(--shadow); }
.review-card::before { content: '"'; position: absolute; top: 10px; right: 20px; font-size: 80px; color: rgba(30, 58, 138, 0.1); font-family: serif; line-height: 1; }
.stars { color: #fbbf24; margin-bottom: 15px; }
.review-text { font-style: italic; margin-bottom: 20px; }
.review-author { font-weight: 600; font-size: 14px; color: var(--primary); margin-bottom: 15px; }
.review-link { display: inline-block; font-size: 13px; color: var(--text-gray); text-decoration: none; border-bottom: 1px dashed var(--text-gray); transition: var(--transition); }
.review-link:hover { color: var(--accent); border-color: var(--accent); }
.review-link i { font-size: 10px; margin-left: 3px; }

/* Контакты */
.contacts-section { background: var(--primary); color: var(--white); padding: 80px 0 40px; }
.contacts-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 50px; margin-bottom: 50px; }
.contact-info h2 { font-size: 32px; margin-bottom: 30px; }
.contact-item { display: flex; align-items: flex-start; gap: 15px; margin-bottom: 25px; }
.contact-item i { font-size: 24px; color: var(--accent); margin-top: 3px; }
.contact-item h4 { font-size: 18px; margin-bottom: 5px; font-weight: 500; }
.contact-item p, .contact-item a { color: #cbd5e1; text-decoration: none; font-size: 16px; }
.map-container { border-radius: 16px; overflow: hidden; height: 100%; min-height: 300px; }
.map-container iframe { width: 100%; height: 100%; border: none; }
.footer-bottom { text-align: center; padding-top: 30px; border-top: 1px solid rgba(255,255,255,0.1); color: #94a3b8; font-size: 14px; }

/* Адаптив */
@media (max-width: 1024px) {
    .gallery-item { flex: 0 0 calc(50% - 10px); }
    .hero-master-img { right: -10%; opacity: 0.5; }
}
@media (max-width: 900px) { .contacts-grid { grid-template-columns: 1fr; } }
@media (max-width: 768px) {
    .nav-links, .header-contact { display: none; }
    .mobile-menu-btn { display: block; }
    .hero { padding: 120px 0 60px; text-align: center; }
    .hero-content { margin: 0 auto; }
    .hero-master-img { display: none; }
    .section { padding: 50px 0; }
    .stats-grid { grid-template-columns: 1fr; gap: 40px; }
    .gallery-item { flex: 0 0 100%; }
    .carousel-btn { position: absolute; width: 40px; height: 40px; }
    .carousel-btn.prev { left: -10px; }
    .carousel-btn.next { right: -10px; }
}"""
}

base_dir = "." # Сохраняем в текущую папку

for filepath, content in site_files.items():
    full_path = os.path.join(base_dir, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as file:
        file.write(content)
    print(f" -> Обновлен файл: {filepath}")

print("\nГотово! Вся информация с Яндекс.Карт добавлена. Нажмите Ctrl+F5 в браузере.")