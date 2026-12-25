// Shared behavior: menu drawer, current section and the dark/light switch.
(() => {
  const root = document.documentElement;
  const menu_button = document.querySelector('.menu_button');
  const title = document.querySelector('.topbar_title');
  const links = [...document.querySelectorAll('.menu a[href^="#"]')];
  const sections = links.map(link => document.querySelector(link.hash));
  const light_query = matchMedia('(prefers-color-scheme: light)');

  const set_menu = is_open => {
    root.classList.toggle('menu_open', is_open);
    menu_button.setAttribute('aria-expanded', is_open);
  };
  menu_button.addEventListener('click', event => {
    event.stopPropagation();
    set_menu(!root.classList.contains('menu_open'));
  });
  document.addEventListener('click', event => {
    if (!event.target.closest('.sidebar') || event.target.closest('a')) set_menu(false);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && root.classList.contains('menu_open')) {
      set_menu(false);
      menu_button.focus();
    }
  });

  const mark_current = () => {
    const is_at_end = innerHeight + scrollY >= root.scrollHeight - 4;
    const passed = sections.filter(section => section.getBoundingClientRect().top < innerHeight * 0.35).length;
    const current = is_at_end && scrollY > 0 ? links.length - 1 : Math.max(0, passed - 1);
    links.forEach((link, index) => {
      if (index === current) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
    title.textContent = links[current].textContent.trim();
  };
  addEventListener('scroll', mark_current, { passive: true });
  addEventListener('resize', mark_current);

  const switches = [...document.querySelectorAll('.switch [data-mode]')];
  const mark_mode = () => {
    const mode = root.dataset.theme || (light_query.matches ? 'light' : 'dark');
    switches.forEach(button => button.setAttribute('aria-pressed', button.dataset.mode === mode));
  };
  switches.forEach(button => button.addEventListener('click', () => { root.dataset.theme = button.dataset.mode; }));
  new MutationObserver(mark_mode).observe(root, { attributes: true, attributeFilter: ['data-theme'] });
  light_query.addEventListener('change', mark_mode);

  mark_current();
  mark_mode();
})();
