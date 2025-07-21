

document.addEventListener('DOMContentLoaded', function () {
  // 🔘 Modo oscuro
  if (localStorage.getItem('modoOscuro') === 'true') {
    document.body.classList.add('dark-mode');
    const toggleBtn = document.getElementById('modo-toggle');
    if (toggleBtn) toggleBtn.textContent = '🌞';
  }

  const toggleBtn = document.getElementById('modo-toggle');
  toggleBtn?.addEventListener('click', function () {
    document.body.classList.toggle('dark-mode');
    localStorage.setItem('modoOscuro', document.body.classList.contains('dark-mode'));
    toggleBtn.textContent = document.body.classList.contains('dark-mode') ? '🌞' : '🌓';
  });

  // ⬆️ Scroll hacia arriba
  const scrollBtn = document.getElementById('volver-arriba');
  window.addEventListener('scroll', function () {
    scrollBtn.classList.toggle('show', window.scrollY > 300);
  });

  scrollBtn?.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  // 📅 Calendario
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
          info.jsEvent.preventDefault();
        }
      }
    });
    calendar.render();
  }

  // 🔔 Notificaciones flotantes
  const btn = document.getElementById('notificaciones-btn');
  const panel = document.getElementById('notificaciones-panel');

  btn?.addEventListener('click', function () {
    const abierto = panel.style.display === 'block';
    panel.style.display = abierto ? 'none' : 'block';

    // Marcar como vistas al abrir
    if (!abierto) {
      fetch('/usuarios/notificaciones-marcar/')
        .then(res => res.json())
        .then(data => {
          if (data.status === 'ok') {
            document.querySelectorAll('#notificaciones-lista li.no-vista').forEach(el => {
              el.classList.remove('no-vista');
            });
            const contador = btn.querySelector('.contador');
            if (contador) contador.remove();
          }
        });
    }
  });

  // Ocultar el panel si se hace clic fuera
  document.addEventListener('click', function (e) {
    if (!btn.contains(e.target) && !panel.contains(e.target)) {
      panel.style.display = 'none';
    }
  });

  // 🔃 Polling para contador de notificaciones
  setInterval(() => {
    fetch('/usuarios/notificaciones-contador/')
      .then(res => res.json())
      .then(data => {
        let contador = btn?.querySelector('.contador');
        if (data.no_vistas > 0) {
          if (!contador) {
            contador = document.createElement('span');
            contador.classList.add('contador');
            btn.appendChild(contador);
          }
          contador.textContent = data.no_vistas;
        } else {
          if (contador) contador.remove();
        }
      });
  }, 5000); // cada 5 segundos
});
