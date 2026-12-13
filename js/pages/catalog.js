/* 單元目錄：17 個稽核單元（故事名稱、稽核題號數、分鏡數、通過狀態）。單元之間彼此獨立，可以照需要挑著學。 */
(function (global) {
  'use strict';
  const { h } = global.UI;
  const C = global.Course;

  global.App.register('catalog', {
    async render(main) {
      const pr = await global.Store.progress();
      const prog = pr.progress || {};
      const pc = global.App.percent(prog);
      const q = h('input', { type: 'search', placeholder: '🔍 搜尋單元、故事或稽核關鍵字（例如：冰枕、翻身、鼻胃管）', class: 'wide' });
      const grid = h('div', { class: 'ugrid' });
      main.append(h('section', { class: 'card' },
        h('h2', {}, '單元目錄（共 ' + pc.total + ' 個稽核單元）'),
        h('div', { class: 'prog-bar' }, h('i', { style: { width: pc.pct + '%' } })),
        h('p', {}, '已通過 ' + pc.passed + ' 個，進度 ' + pc.pct + '%。單元彼此獨立，可以依工作需要挑著學。'), q), grid);
      const draw = () => {
        const kw = q.value.trim();
        grid.innerHTML = '';
        for (const L of C.lessons) {
          if (kw && !(L.title + L.story_title + L.summary).includes(kw)) continue;
          const p = prog[L.id] || {};
          const label = p.status === 'passed' ? '✅ 已通過' : p.status === 'learning' ? '📖 學習中' : '▶ 開始學習';
          grid.append(h('button', { class: 'ucard ' + (p.status || ''), onclick: () => global.App.go('classroom', L.id) },
            h('div', { class: 'ucover' }, h('img', { src: L.cover || 'assets/bg/' + 'ward_toon.webp', alt: '', onerror: (e) => { e.target.style.visibility = 'hidden'; } }),
              h('div', { class: 'ufaces' }, (L.cast || []).slice(0, 4).map((k) => h('img', { src: 'assets/cast/' + k + '_face.png', alt: '' }))),
              h('span', { class: 'uno' }, L.id)),
            h('div', { class: 'ubody' }, h('small', {}, L.title), h('b', {}, L.story_title), h('p', {}, L.summary),
              h('span', { class: 'meta' }, '稽核 ' + L.items + ' 項・' + L.chapters + ' 章・' + L.scenes + ' 個分鏡・' + L.quiz + ' 題'),
              h('span', { class: 'st' }, label + (p.attempts ? '・測驗 ' + p.attempts + ' 次' : '')))));
        }
        if (!grid.childNodes.length) grid.append(h('p', { class: 'muted' }, '找不到符合的單元。'));
      };
      q.addEventListener('input', draw);
      draw();
      main.append(h('p', { class: 'muted small' }, '稽核項目來源：臺北市立聯合醫院照顧服務技術稽核表。故事、分鏡、測驗題由本系統依稽核表改寫；人物依使用者提供的人物設定分鏡圖製作，非真實人物。'));
    },
  });
})(window);
