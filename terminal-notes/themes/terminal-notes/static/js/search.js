(function () {
  var input = document.getElementById('search-input');
  var list = document.getElementById('search-results');
  var hint = document.getElementById('search-hint');
  if (!input || !list) return;

  var index = [];
  fetch('/index.json')
    .then(function (res) { return res.json(); })
    .then(function (data) { index = data || []; })
    .catch(function () {
      hint.textContent = '索引加载失败。';
    });

  function score(item, q) {
    var t = (item.title || '') + ' ' + (item.summary || '') + ' ' + (item.content || '');
    t = t.toLowerCase();
    q = q.toLowerCase();
    if (!q) return 0;
    if (t.indexOf(q) >= 0) return 3;
    var parts = q.split(/\s+/).filter(Boolean);
    var hit = 0;
    for (var i = 0; i < parts.length; i++) {
      if (t.indexOf(parts[i]) >= 0) hit++;
    }
    return hit;
  }

  function render(items) {
    list.innerHTML = '';
    if (!items.length) {
      hint.textContent = '没有匹配结果。';
      return;
    }
    hint.textContent = '共 ' + items.length + ' 条结果。';
    items.forEach(function (item, i) {
      var li = document.createElement('li');
      li.style.setProperty('--i', i);
      var a = document.createElement('a');
      a.href = item.permalink;
      a.textContent = item.title || item.permalink;
      li.appendChild(a);
      list.appendChild(li);
    });
  }

  input.addEventListener('input', function (e) {
    var q = e.target.value.trim();
    if (!q) {
      list.innerHTML = '';
      hint.textContent = '输入关键词，结果会在下方出现。';
      return;
    }
    var scored = index
      .map(function (item) { return { item: item, s: score(item, q) }; })
      .filter(function (x) { return x.s > 0; })
      .sort(function (a, b) { return b.s - a.s; })
      .slice(0, 50)
      .map(function (x) { return x.item; });
    render(scored);
  });
})();
