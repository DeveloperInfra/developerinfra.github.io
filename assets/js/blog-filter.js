// Blogger page: filter the full post list by category and show it 10 posts per page.
// State lives in the query string (?category=organizer&page=2) so every view has a
// shareable address and Back/Forward work. Markup mirrors the theme's paginator.
(function () {
  var PER_PAGE = 10;
  var list = document.getElementById('blog-entries');
  if (!list) return;
  var entries = Array.prototype.slice.call(list.querySelectorAll('.blog-entry'));
  var filterNav = document.querySelector('.blog-filter');
  var filterLinks = Array.prototype.slice.call(filterNav.querySelectorAll('a[data-category]'));
  var pager = document.querySelector('.blog-pagination');
  var pagerList = pager.querySelector('ul');
  var heading = document.getElementById('all-posts');
  var headingLabel = heading.querySelector('.blog-heading__label');
  var headingPage = heading.querySelector('.blog-heading__page');
  var base = filterLinks[0].getAttribute('href');
  var known = {};
  filterLinks.forEach(function (a) { known[a.dataset.category] = a.dataset.label || ''; });

  function readState() {
    var q = new URLSearchParams(location.search);
    var cat = (q.get('category') || '').toLowerCase();
    if (!(cat in known)) cat = '';
    var page = parseInt(q.get('page'), 10);
    return { category: cat, page: page > 0 ? page : 1 };
  }

  function urlFor(cat, page) {
    var q = new URLSearchParams();
    if (cat) q.set('category', cat);
    if (page > 1) q.set('page', page);
    var s = q.toString();
    return base + (s ? '?' + s : '');
  }

  function pageItem(label, page, state, opts) {
    opts = opts || {};
    var li = document.createElement('li');
    var a = document.createElement('a');
    if (opts.disabled) {
      a.href = '#';
      a.className = 'disabled' + (opts.current ? ' current' : '');
      if (opts.current) a.setAttribute('aria-current', 'page');
      else a.setAttribute('aria-hidden', 'true');
      a.tabIndex = -1;
    } else {
      a.href = urlFor(state.category, page);
      a.dataset.page = page;
    }
    a.textContent = label;
    li.appendChild(a);
    return li;
  }

  // Same windowing as the theme: 1 … (current ±2) … last
  function renderPager(state, total) {
    pagerList.innerHTML = '';
    pager.hidden = total < 2;
    if (total < 2) return;
    var p = state.page;
    pagerList.appendChild(p > 1 ? pageItem('Previous', p - 1, state) : pageItem('Previous', 0, state, { disabled: true }));
    pagerList.appendChild(pageItem('1', 1, state, p === 1 ? { disabled: true, current: true } : null));
    var start = 2, end = total - 1;
    if (p > 4) { start = p - 2; pagerList.appendChild(pageItem('…', 0, state, { disabled: true })); }
    if (total - p > 4) end = p + 2;
    for (var i = start; i <= end; i++) {
      pagerList.appendChild(pageItem(String(i), i, state, i === p ? { disabled: true, current: true } : null));
    }
    if (total - p > 3) pagerList.appendChild(pageItem('…', 0, state, { disabled: true }));
    pagerList.appendChild(pageItem(String(total), total, state, p === total ? { disabled: true, current: true } : null));
    pagerList.appendChild(p < total ? pageItem('Next', p + 1, state) : pageItem('Next', 0, state, { disabled: true }));
  }

  function render(state) {
    var matches = entries.filter(function (el) {
      return !state.category || (' ' + el.dataset.categories + ' ').indexOf(' ' + state.category + ' ') !== -1;
    });
    var total = Math.max(1, Math.ceil(matches.length / PER_PAGE));
    if (state.page > total) state.page = total;
    var first = (state.page - 1) * PER_PAGE;
    entries.forEach(function (el) { el.hidden = true; });
    matches.slice(first, first + PER_PAGE).forEach(function (el) { el.hidden = false; });

    filterLinks.forEach(function (a) {
      if (a.dataset.category === state.category) a.setAttribute('aria-current', 'true');
      else a.removeAttribute('aria-current');
    });
    headingLabel.textContent = state.category ? known[state.category] + ' posts' : 'All posts';
    headingPage.hidden = total < 2 || state.page < 2;
    headingPage.textContent = '(page ' + state.page + ' of ' + total + ')';
    renderPager(state, total);
  }

  function go(state, scroll) {
    history.pushState(state, '', urlFor(state.category, state.page));
    render(state);
    if (scroll) heading.scrollIntoView({ block: 'start' });
  }

  filterNav.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-category]');
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
    e.preventDefault();
    go({ category: a.dataset.category, page: 1 }, false);
  });

  pager.addEventListener('click', function (e) {
    var a = e.target.closest('a');
    if (!a) return;
    if (!a.dataset.page) { e.preventDefault(); return; }
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
    e.preventDefault();
    go({ category: readState().category, page: parseInt(a.dataset.page, 10) }, true);
  });

  window.addEventListener('popstate', function () { render(readState()); });

  filterNav.hidden = false;
  var initial = readState();
  render(initial);
  history.replaceState(initial, '', urlFor(initial.category, initial.page));
})();
