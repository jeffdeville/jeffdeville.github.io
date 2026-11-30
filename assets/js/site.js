// Homepage project filter. Cards carry data-filters="education ios ..."; chips carry data-filter.
// Without JS every project simply stays visible.
(function () {
  var group = document.querySelector('[data-filter-group]');
  if (!group) return;
  var chips = group.querySelectorAll('[data-filter]');
  var cards = document.querySelectorAll('[data-filters]');

  group.addEventListener('click', function (event) {
    var chip = event.target.closest('[data-filter]');
    if (!chip) return;
    var wanted = chip.getAttribute('data-filter');
    chips.forEach(function (c) { c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'); });
    cards.forEach(function (card) {
      var tags = (card.getAttribute('data-filters') || '').split(' ');
      card.hidden = wanted !== 'all' && tags.indexOf(wanted) === -1;
    });
  });
})();
