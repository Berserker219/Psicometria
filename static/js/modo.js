
// funcion para poner el modo oscuro 
function toggleDarkMode() {
  document.body.classList.toggle('dark-mode');
  localStorage.setItem('modoOscuro', document.body.classList.contains('dark-mode'));

  const toggleBtn = document.getElementById('modo-toggle');
  toggleBtn.textContent = document.body.classList.contains('dark-mode') ? '🌞' : '🌓';
}

window.addEventListener('DOMContentLoaded', () => {
  if (localStorage.getItem('modoOscuro') === 'true') {
    document.body.classList.add('dark-mode');
    const toggleBtn = document.getElementById('modo-toggle');
    if (toggleBtn) toggleBtn.textContent = '🌞';
  }
});


// Funcion para  scroll hacia arriba
// Mostrar u ocultar el botón al hacer scroll
window.addEventListener('scroll', function () {
  const scrollBtn = document.getElementById('volver-arriba');
  if (window.scrollY > 300) {
    scrollBtn.classList.add('show');
  } else {
    scrollBtn.classList.remove('show');
  }
});

// Volver arriba al hacer clic
document.getElementById('volver-arriba').addEventListener('click', function () {
  window.scrollTo({ top: 0, behavior: 'smooth' });
});


// funcion para el calendario de talleres
document.addEventListener('DOMContentLoaded', function () {
  const calendarEl = document.getElementById('calendario-talleres');
  if (calendarEl) {
    const calendar = new FullCalendar.Calendar(calendarEl, {
      initialView: 'dayGridMonth',
      locale: 'es',
      headerToolbar: {
        left: 'prev,next today',
        center: 'title',
        right: 'dayGridMonth,listWeek'
      },
      events: '/eventos-json/',
      eventColor: '#3498db',
      eventTextColor: 'white',

      eventClick: function(info) {
        if (info.event.url) {
          window.location.href = info.event.url;
          info.jsEvent.preventDefault();  // evita comportamiento por defecto
        }
      }
    });
    calendar.render();
  }
});
