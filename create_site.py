html_content = """<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Импульс Сервис | Ремонт бытовой техники</title>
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
                <a href="#services">Услуги</a>
                <a href="#gallery">Работы</a>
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

    <section id="services" class="section">
        <div class="container">
            <h2 class="section-title reveal">Популярные услуги</h2>
            <div class="services-grid">
                <div class="service-card reveal tilt-card">
                    <div class="service-icon"><i class="fa-solid fa-microchip"></i></div>
                    <h3>Диагностика модулей</h3>
                    <p>Выявление неисправностей плат управления стиральных машин, холодильников и другой техники.</p>
                    <div class="price">от 700 ₽</div>
                </div>
                <div class="service-card reveal tilt-card" style="transition-delay: 0.1s;">
                    <div class="service-icon"><i class="fa-solid fa-fire-burner"></i></div>
                    <h3>Ремонт варочных панелей</h3>
                    <p>Замена нагревательных элементов и восстановление сенсорного управления.</p>
                    <div class="price">от 1000 ₽</div>
                </div>
                <div class="service-card reveal tilt-card" style="transition-delay: 0.2s;">
                    <div class="service-icon"><i class="fa-solid fa-jug-detergent"></i></div>
                    <h3>Ремонт стиральных машин</h3>
                    <p>Устранение протечек, замена подшипников, насосов и других изнашиваемых деталей.</p>
                    <div class="price">от 800 ₽</div>
                </div>
            </div>

            <div class="extended-services reveal">
                <h3>Мы также ремонтируем:</h3>
                <ul class="extended-list">
                    <li><i class="fa-solid fa-snowflake"></i> Холодильники</li>
                    <li><i class="fa-solid fa-box"></i> Микроволновые печи</li>
                    <li><i class="fa-solid fa-fire"></i> Духовые шкафы</li>
                    <li><i class="fa-solid fa-sink"></i> Посудомоечные машины</li>
                    <li><i class="fa-solid fa-mug-hot"></i> Кофемашины</li>
                    <li><i class="fa-solid fa-wind"></i> Пылесосы</li>
                    <li><i class="fa-solid fa-temperature-arrow-down"></i> Морозильные камеры</li>
                    <li><i class="fa-solid fa-plug"></i> Мелкая бытовая техника</li>
                </ul>
            </div>
        </div>
    </section>

    <section id="gallery" class="section gallery-bg">
        <div class="container">
            <h2 class="section-title reveal">Наши работы</h2>
            <div class="carousel-wrapper reveal">
                <button class="carousel-btn prev" id="prevBtn"><i class="fa-solid fa-chevron-left"></i></button>
                
                <div class="carousel-container">
                    <div class="carousel-track" id="carouselTrack">
                        <!-- ОСТАВЛЕНЫ ТОЛЬКО 3 ОРИГИНАЛЬНЫЕ КАРТОЧКИ -->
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
            <div class="footer-bottom">&copy; 2024 Импульс Сервис. Ремонт бытовой техники.</div>
        </div>
    </section>
    <script src="js/main.js"></script>
    <script src="js/effects.js"></script>
</body>
</html>"""

with open("impulse-service/index.html", "w", encoding="utf-8") as file:
    file.write(html_content)

print("Готово! Лишние карточки удалены, остались только ваши 3 фото.")