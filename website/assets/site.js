(() => {
  const $ = selector => document.querySelector(selector);
  const nav = $('#nav'), menu = $('.menu');
  function setMenu(open) {
    menu.setAttribute('aria-expanded', String(open));
    menu.querySelector('use').setAttribute('href', open ? '#i-close' : '#i-menu');
    nav.classList.toggle('open', open);
  }
  menu.hidden = false;
  menu.onclick = () => setMenu(!nav.classList.contains('open'));
  document.addEventListener('click', e => { if (!menu.contains(e.target)) setMenu(false); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && nav.classList.contains('open')) {
      setMenu(false);
      menu.focus();
    }
  });
  const links = Array.from(nav.querySelectorAll('a'));
  function current() {
    const bottom = window.scrollY + innerHeight >= document.documentElement.scrollHeight - 4;
    const active = bottom ? links.at(-1) : links.filter(a => $(a.hash).getBoundingClientRect().top <= 120).at(-1);
    links.forEach(a => a === active ? a.setAttribute('aria-current', 'location') : a.removeAttribute('aria-current'));
  }
  window.addEventListener('scroll', current, {passive: true});
  current();

  const search = $('#search'), author = $('#author'), papers = Array.from(document.querySelectorAll('.paper'));
  const normalize = value => value.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
  function filter() {
    const tokens = normalize(search.value.trim()).split(/\s+/);
    let n = 0;
    for (const paper of papers) {
      const matches = author.value === 'all' || author.value === paper.dataset.author;
      paper.hidden = !matches || !tokens.every(word => normalize(paper.dataset.key).includes(word));
      if (!paper.hidden) ++n;
    }
    $('#count').textContent = n;
    $('#results').textContent = n + (n === 1 ? ' publication' : ' publications');
    $('#empty').hidden = n > 0;
  }
  function clear() { search.value = ''; author.value = 'all'; filter(); }
  search.oninput = author.onchange = filter;
  $('#empty button').onclick = () => {clear(); search.focus()};
  $('.tools').hidden = false;
  filter();
  function reveal() {
    const paper = document.getElementById(location.hash.slice(1));
    if (paper?.classList.contains('paper') && paper.hidden) {
      clear();
      paper.scrollIntoView();
    }
  }
  window.addEventListener('hashchange', reveal);
  document.querySelectorAll('.areas a[href^="#"]').forEach(a => a.addEventListener('click', clear));
  reveal();

  for (const button of document.querySelectorAll('.read')) {
    const abstract = document.getElementById(button.getAttribute('aria-controls'));
    button.hidden = false;
    button.onclick = () => {
      abstract.hidden = !abstract.hidden;
      button.setAttribute('aria-expanded', String(!abstract.hidden));
    };
  }
  for (const button of document.querySelectorAll('.cite')) {
    const dialog = button.closest('.paper').querySelector('dialog');
    const copy = dialog.querySelector('.copy');
    button.hidden = false;
    button.onclick = () => {copy.textContent = 'Copy citation'; dialog.showModal()};
    dialog.onclick = e => {
      const r = dialog.getBoundingClientRect();
      if (e.target === dialog && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)) dialog.close();
    };
    copy.onclick = async () => {
      const reference = dialog.querySelector('.reference');
      try {
        await navigator.clipboard.writeText(reference.textContent);
        copy.textContent = 'Copied';
      } catch {
        const range = document.createRange();
        range.selectNodeContents(reference);
        getSelection().removeAllRanges();
        getSelection().addRange(range);
        copy.textContent = 'Text selected';
      }
    };
  }
})();
