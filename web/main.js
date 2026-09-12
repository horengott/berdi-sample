document.addEventListener('DOMContentLoaded', () => {

    // 1. Navbar con efecto transparente a sólido al hacer scroll
    const header = document.getElementById('header');

    window.addEventListener('scroll', () => {
        if (window.scrollY > 80) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    });

    // 2. Sistema de pestañas del Menú
    const tabButtons = document.querySelectorAll('.tab-btn');
    const menuCategories = document.querySelectorAll('.menu-category');

    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            const targetCategory = button.getAttribute('data-tab');

            // Quitar clase active de todos los botones y categorías
            tabButtons.forEach(btn => btn.classList.remove('active'));
            menuCategories.forEach(cat => cat.classList.remove('active'));

            // Activar la categoría correspondiente
            button.classList.add('active');
            document.getElementById(targetCategory).classList.add('active');
        });
    });

    // 3. Control del Modal de Reservas
    const modal = document.getElementById('reservationModal');
    const openModalBtns = document.querySelectorAll('.open-modal');
    const closeModalBtn = document.querySelector('.close-modal');
    const bookingForm = document.getElementById('bookingForm');

    // Abrir Modal
    openModalBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            modal.classList.add('active');
        });
    });

    // Cerrar Modal con la 'X'
    closeModalBtn.addEventListener('click', () => {
        modal.classList.remove('active');
    });

    // Cerrar Modal al hacer clic fuera del contenido
    window.addEventListener('click', (e) => {
        if (e.target === modal) {
            modal.classList.remove('active');
        }
    });

    // 4. Interacción con el Formulario de Reserva
    bookingForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        // Simulación de respuesta interactiva
        alert('¡Gracias por tu reserva en Berdi! Te hemos enviado un correo de confirmación.');
        modal.classList.remove('active');
        bookingForm.reset();
    });

    // 5. Suavizado extra para efecto Parallax en Scroll (opcional para dar dinamismo)
    window.addEventListener('scroll', () => {
        const parallaxBg = document.querySelectorAll('.parallax');
        let scrollPosition = window.pageYOffset;

        parallaxBg.forEach(bg => {
            // Ajustar ligero desplazamiento
            let speed = 0.3;
            bg.style.backgroundPositionY = (scrollPosition * speed) + 'px';
        });
    });
});