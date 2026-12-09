const header = document.querySelector('header');

if (header) {
    window.addEventListener('scroll', function() {
        header.classList.toggle('sticky', window.scrollY > 0);
    });
}

const imagenes = window.HERO_IMAGES || [
        "{% static 'platillos/img/receta1.jpg' %}",
        "{% static 'platillos/img/receta2.jpg' %}",
        "{% static 'platillos/img/receta3.jpg' %}",
        "{% static 'platillos/img/receta4.jpg' %}"
    ];

const heroSection = document.querySelector('.hero');
const intervalo = 5000;
let indiceImagen = 0;

function cambiarImagen() {
    if (!heroSection || imagenes.length === 0) return;

    heroSection.style.backgroundImage = `linear-gradient(
        rgba(137, 41, 73, 0.6),
        rgba(67, 106, 130, 0.6),
        rgba(67, 183, 184, 0.6)
    ), url(${imagenes[indiceImagen]})`;

    indiceImagen = (indiceImagen + 1) % imagenes.length;
}

if (heroSection) {
    setInterval(cambiarImagen, intervalo);
    cambiarImagen();
}

const menu = document.querySelector('#menu-icon');
const navbar = document.querySelector('.menu');
const enlaces = document.querySelectorAll('.menu a');

if (menu && navbar) {
    menu.addEventListener('click', () => {
        const menuAbierto = navbar.classList.toggle('open');
        menu.classList.toggle('bx-x', menuAbierto);
        menu.setAttribute('aria-expanded', String(menuAbierto));
        menu.setAttribute('aria-label', menuAbierto ? 'Cerrar menú' : 'Abrir menú');
    });
}

enlaces.forEach(link => {
    link.addEventListener('click', () => {
        if (navbar) {
            navbar.classList.remove('open');
        }
        if (menu) {
            menu.classList.remove('bx-x');
            menu.setAttribute('aria-expanded', 'false');
            menu.setAttribute('aria-label', 'Abrir menú');
        }
    });
});

const formContacto = document.getElementById('form-contacto');

if (formContacto) {
    formContacto.addEventListener('submit', function(e) {
        e.preventDefault();

        const nombre = document.getElementById('nombre').value.trim();
        const email = document.getElementById('email').value.trim();
        const mensaje = document.getElementById('mensaje').value.trim();
        const alerta = document.getElementById('mensaje-alerta');

        if (nombre === '') {
            alerta.style.color = 'red';
            alerta.textContent = 'Por favor, ingresa tu nombre.';
            return;
        }

        const regexEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!regexEmail.test(email)) {
            alerta.style.color = 'red';
            alerta.textContent = 'Por favor, ingresa un correo electrónico válido.';
            return;
        }

        if (mensaje === '') {
            alerta.style.color = 'red';
            alerta.textContent = 'Por favor, escribe un mensaje.';
            return;
        }

        alerta.style.color = 'green';
        alerta.textContent = '¡Mensaje enviado con éxito!';
        formContacto.reset();
    });
}

if (typeof Typed !== 'undefined') {
    new Typed('#typed', {
        strings: [
            'Encuentra recetas deliciosas cada dia',
            'Cocina fácil, sabroso y en casa',
            'Tu recetario digital favorito',
            'Inspírate y cocina como un chef'
        ],
        typeSpeed: 50,
        backSpeed: 50,
        loop: true,
        cursorChar: ''
    });
}

if (typeof Swiper !== 'undefined') {
    const swiper = new Swiper('.swiper', {
        direction: 'horizontal',
        loop: true,
        pagination: {
            el: '.swiper-pagination',
        },
        navigation: {
            nextEl: '.swiper-button-next',
            prevEl: '.swiper-button-prev',
        },
        scrollbar: {
            el: '.swiper-scrollbar',
        },
    });
}
