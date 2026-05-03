(function () {
  var STORAGE_KEY = 'registro-nascita-v1';

  function loadState() {
    try { return JSON.parse(localStorage.getItem(STORAGE_KEY)) || {}; }
    catch (e) { return {}; }
  }

  function saveState(state) {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); }
    catch (e) {}
  }

  function applyDocChecklist() {
    var state = loadState();
    var items = document.querySelectorAll('#docChecklist li');
    items.forEach(function (li) {
      var id = li.dataset.id;
      var cb = li.querySelector('input[type=checkbox]');
      if (!cb) return;
      cb.checked = !!state[id];
      li.classList.toggle('checked', cb.checked);
      cb.addEventListener('change', function () {
        var s = loadState();
        s[id] = cb.checked;
        saveState(s);
        li.classList.toggle('checked', cb.checked);
      });
    });
  }

  function applyStepChecks() {
    var state = loadState();
    var checks = document.querySelectorAll('.step-check input[type=checkbox]');
    checks.forEach(function (cb) {
      var key = 'step-' + cb.id;
      cb.checked = !!state[key];
      var step = cb.closest('.step');
      var label = cb.closest('.step-check');
      if (step) step.classList.toggle('done', cb.checked);
      if (label) label.classList.toggle('checked', cb.checked);
      cb.addEventListener('change', function () {
        var s = loadState();
        s[key] = cb.checked;
        saveState(s);
        if (step) step.classList.toggle('done', cb.checked);
        if (label) label.classList.toggle('checked', cb.checked);
      });
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    applyDocChecklist();
    applyStepChecks();
  });
})();
