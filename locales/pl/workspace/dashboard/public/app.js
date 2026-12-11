const PERIOD_LABELS = {
  today: 'Dziś',
  yesterday: 'Wczoraj',
  '7d': 'Ostatnie 7 dni',
  '30d': 'Ostatnie 30 dni',
  all: 'Cały okres'
};

const QUICK_SEARCH_HINTS = [
  { label: 'Strony i kod', query: 'kod' },
  { label: 'Montaż i wideo', query: 'montaż' },
  { label: 'Grafika', query: 'grafika' },
  { label: 'Teksty i kampanie', query: 'marketing' },
  { label: 'Kontrola jakości', query: 'kontrola' },
  { label: 'Research i SEO', query: 'seo' },
  { label: 'Automatyzacje', query: 'automatyzacje' }
];

const state = {
  data: null,
  view: 'overview',
  period: '7d',
  searchQuery: '',
  teamFilter: 'all',
  activityFilter: 'all',
  activityAgent: 'all',
  openProfileId: null,
  returnFocusEl: null,
  savedScrollY: 0,
  artifactModalOpen: false,
  artifactReturnFocusEl: null
};

const portraitColorCache = new Map();

const els = {
  railTeamName: document.getElementById('rail-team-name'),
  teamTitle: document.getElementById('team-title'),
  teamSubtitle: document.getElementById('team-subtitle'),
  lastSyncTime: document.getElementById('last-sync-time'),
  navTeamCount: document.getElementById('nav-team-count'),
  navActivityCount: document.getElementById('nav-activity-count'),
  statsStrip: document.getElementById('stats-strip'),
  statusBanner: document.getElementById('status-banner'),

  views: {
    overview: document.getElementById('view-overview'),
    team: document.getElementById('view-team'),
    activity: document.getElementById('view-activity')
  },

  overviewSearch: document.getElementById('overview-search'),
  overviewSearchClear: document.getElementById('overview-search-clear'),
  overviewQuickTags: document.getElementById('overview-quick-tags'),
  overviewGallery: document.getElementById('overview-gallery'),
  overviewGalleryCaption: document.getElementById('overview-gallery-caption'),
  overviewChartTitle: document.getElementById('overview-chart-title'),
  overviewChartBadge: document.getElementById('overview-chart-badge'),
  overviewChartBody: document.getElementById('overview-chart-body'),
  overviewFeedTitle: document.getElementById('overview-feed-title'),
  overviewFeedBody: document.getElementById('overview-feed-body'),
  gotoAllActivity: document.getElementById('goto-all-activity'),

  teamSearch: document.getElementById('team-search'),
  teamSearchClear: document.getElementById('team-search-clear'),
  teamFilterPills: document.getElementById('team-filter-pills'),
  teamGallery: document.getElementById('team-gallery'),
  teamViewCaption: document.getElementById('team-view-caption'),

  activityFilterPills: document.getElementById('activity-filter-pills'),
  activityAgentSelect: document.getElementById('activity-agent-select'),
  activityChartPanel: document.getElementById('activity-chart-panel'),
  activityChartBadge: document.getElementById('activity-chart-badge'),
  activityChartBody: document.getElementById('activity-chart-body'),
  activityListBody: document.getElementById('activity-list-body'),
  activityViewCaption: document.getElementById('activity-view-caption'),

  drawerBackdrop: document.getElementById('drawer-backdrop'),
  profileDrawer: document.getElementById('profile-drawer'),
  drawerCloseBtn: document.getElementById('drawer-close-btn'),
  drawerCodeTag: document.getElementById('drawer-code-tag'),
  drawerBody: document.getElementById('drawer-body'),

  artifactModalBackdrop: document.getElementById('artifact-modal-backdrop'),
  artifactModal: document.getElementById('artifact-modal'),
  artifactModalTitle: document.getElementById('artifact-modal-title'),
  artifactModalPath: document.getElementById('artifact-modal-path'),
  artifactRawLink: document.getElementById('artifact-raw-link'),
  artifactModalClose: document.getElementById('artifact-modal-close'),
  artifactModalContent: document.getElementById('artifact-modal-content'),

  refreshBtn: document.getElementById('refresh-btn'),
  mobileRefreshBtn: document.getElementById('mobile-refresh-btn')
};

function escapeHtml(value) {
  return String(value ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function normalizeQuery(str) {
  return String(str || '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/ł/g, 'l')
    .replace(/Ł/g, 'l')
    .toLowerCase()
    .trim();
}

function formatDateTime(iso) {
  if (!iso) return '—';
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return '—';
  return new Intl.DateTimeFormat('pl-PL', {
    day: 'numeric',
    month: 'short',
    hour: '2-digit',
    minute: '2-digit'
  }).format(d);
}

function formatTimeOnly(iso) {
  if (!iso) return '—';
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return '—';
  return new Intl.DateTimeFormat('pl-PL', {
    hour: '2-digit',
    minute: '2-digit'
  }).format(d);
}

function formatBytes(bytes) {
  if (!Number.isFinite(bytes)) return '';
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function getPeriodRange(period, referenceIso) {
  const ref = new Date(referenceIso || Date.now());
  const startOfToday = new Date(ref.getFullYear(), ref.getMonth(), ref.getDate(), 0, 0, 0, 0);
  const endOfToday = new Date(ref.getFullYear(), ref.getMonth(), ref.getDate(), 23, 59, 59, 999);

  if (period === 'today') {
    return { start: startOfToday.getTime(), end: endOfToday.getTime() };
  }
  if (period === 'yesterday') {
    const startY = new Date(startOfToday.getTime() - 24 * 60 * 60 * 1000);
    const endY = new Date(startOfToday.getTime() - 1);
    return { start: startY.getTime(), end: endY.getTime() };
  }
  if (period === '7d') {
    const start = new Date(startOfToday.getTime() - 6 * 24 * 60 * 60 * 1000);
    return { start: start.getTime(), end: endOfToday.getTime() };
  }
  if (period === '30d') {
    const start = new Date(startOfToday.getTime() - 29 * 24 * 60 * 60 * 1000);
    return { start: start.getTime(), end: endOfToday.getTime() };
  }
  return { start: -Infinity, end: Infinity };
}

function getTasksInPeriod() {
  if (!state.data) return [];
  const { start, end } = getPeriodRange(state.period, state.data.generatedAt);
  return state.data.tasks.filter((t) => {
    const ms = new Date(t.timestamp).getTime();
    return Number.isFinite(ms) && ms >= start && ms <= end;
  });
}

function getActiveAgentIdsInPeriod(periodTasks) {
  return new Set(periodTasks.map((t) => t.agentId));
}

function filterAgents(agents, { query = '', filter = 'all', activeIds = new Set() } = {}) {
  const tokens = normalizeQuery(query).split(/\s+/).filter(Boolean);
  return agents.filter((agent) => {
    if (filter === 'active' && !activeIds.has(agent.id)) return false;
    if (filter === 'attention' && agent.status?.state !== 'attention') return false;
    if (tokens.length === 0) return true;
    const haystack = agent.searchText || normalizeQuery(`${agent.name} ${agent.role} ${agent.mission}`);
    return tokens.every((tok) => haystack.includes(tok));
  });
}

function renderPortraitHtml(agent, { large = false } = {}) {
  const styleVars = `--agent-bg:${escapeHtml(agent.palette.bg)};--agent-accent:${escapeHtml(agent.palette.accent)};`;
  if (agent.avatar) {
    const src = large ? agent.avatar.fullUrl : agent.avatar.thumbUrl;
    const fallbackSrc = large ? agent.avatar.thumbUrl : agent.avatar.fullUrl;
    return `
      <img
        class="portrait-img"
        src="${escapeHtml(src)}"
        data-fallback="${escapeHtml(fallbackSrc)}"
        alt="Portret: ${escapeHtml(agent.name)}"
        loading="${large ? 'eager' : 'lazy'}"
        decoding="async"
      />
    `;
  }
  return `
    <div class="portrait-monogram" style="${styleVars}" aria-hidden="true">
      ${escapeHtml(agent.monogram)}
    </div>
  `;
}

function renderAgentCard(agent, periodTasks) {
  const agentPeriodTasks = periodTasks.filter((t) => t.agentId === agent.id);
  const latest = agentPeriodTasks[0] || agent.lastActivity;

  let badgeHtml = '';
  if (agent.isWorkingNow) {
    badgeHtml = `<span class="status-pill is-working"><span class="status-dot" aria-hidden="true"></span>Pracuje teraz</span>`;
  } else if (agent.status?.state === 'attention') {
    badgeHtml = `<span class="status-pill is-attention" title="${escapeHtml(agent.status.note)}"><span class="status-dot" aria-hidden="true"></span>Uwaga</span>`;
  }

  const footerAction = latest
    ? `<span class="agent-last-action"><strong>Ostatnio:</strong> ${escapeHtml(latest.title)}</span><span class="agent-last-time">${escapeHtml(formatDateTime(latest.timestamp))}</span>`
    : `<span class="agent-last-action">${state.data.hasTaskHistory ? 'Brak odnotowanej czynności' : 'Brak historii zadań'}</span><span class="agent-last-time">—</span>`;

  return `
    <button
      type="button"
      class="agent-card"
      data-agent-id="${escapeHtml(agent.id)}"
      aria-label="Otwórz profil: ${escapeHtml(agent.name)}, ${escapeHtml(agent.role)}"
    >
      <div class="agent-card-top">
        <div class="portrait-frame">
          ${renderPortraitHtml(agent)}
        </div>
        <div class="agent-card-info">
          <div class="agent-name-row">
            <h3 class="agent-name">${escapeHtml(agent.name)}</h3>
            ${badgeHtml}
          </div>
          <p class="agent-role">${escapeHtml(agent.role)}</p>
          <p class="agent-help">${escapeHtml(agent.mission)}</p>
        </div>
      </div>
      <div class="agent-card-footer">
        ${footerAction}
      </div>
    </button>
  `;
}

function buildActivityBuckets(tasks) {
  if (tasks.length === 0) return { mode: 'empty', buckets: [] };

  const days = new Set(tasks.map((t) => new Date(t.timestamp).toISOString().slice(0, 10)));

  // Jeśli wszystkie zdarzenia mieszczą się w jednym dniu — pokaż rozkład godzinowy
  if (days.size === 1) {
    const byHour = new Map();
    for (const t of tasks) {
      const d = new Date(t.timestamp);
      const h = d.getHours();
      const key = `${String(h).padStart(2, '0')}:00`;
      byHour.set(key, (byHour.get(key) || 0) + 1);
    }
    const hours = [...byHour.keys()].sort();
    // Jeśli jest tylko jedna godzina, pokaż rozkład w oknach 15-minutowych dla czytelności
    if (hours.length <= 2) {
      const byQuarter = new Map();
      for (const t of tasks) {
        const d = new Date(t.timestamp);
        const q = Math.floor(d.getMinutes() / 15) * 15;
        const label = `${String(d.getHours()).padStart(2, '0')}:${String(q).padStart(2, '0')}`;
        byQuarter.set(label, (byQuarter.get(label) || 0) + 1);
      }
      const buckets = [...byQuarter.entries()]
        .sort((a, b) => a[0].localeCompare(b[0]))
        .map(([label, count]) => ({ label, count }));
      const dayLabel = new Intl.DateTimeFormat('pl-PL', { day: 'numeric', month: 'long', year: 'numeric' }).format(
        new Date(tasks[0].timestamp)
      );
      return { mode: 'intraday', note: `Rozkład w przedziałach 15 min (${dayLabel})`, buckets };
    }
    const buckets = hours.map((label) => ({ label, count: byHour.get(label) }));
    return { mode: 'hourly', note: 'Rozkład godzinowy ukończonych zadań', buckets };
  }

  // Wiele dni — rozkład dzienny
  const byDay = new Map();
  for (const t of tasks) {
    const key = new Date(t.timestamp).toISOString().slice(0, 10);
    byDay.set(key, (byDay.get(key) || 0) + 1);
  }
  const buckets = [...byDay.entries()]
    .sort((a, b) => a[0].localeCompare(b[0]))
    .slice(-10)
    .map(([isoDay, count]) => {
      const d = new Date(`${isoDay}T12:00:00`);
      const label = new Intl.DateTimeFormat('pl-PL', { day: 'numeric', month: 'short' }).format(d);
      return { label, count };
    });
  return { mode: 'daily', note: 'Liczba ukończonych zadań według dni', buckets };
}

function renderActivityChartSvg(tasks, { idPrefix = 'ov', wide = false } = {}) {
  const { buckets, note } = buildActivityBuckets(tasks);
  if (buckets.length === 0) {
    return `
      <div class="empty-state">
        <h3>0 ukończonych zadań</h3>
        <p>W okresie „${escapeHtml(PERIOD_LABELS[state.period])}” nie odnotowano ukończonych zadań.</p>
        <button type="button" class="btn-secondary" data-set-period="all">Pokaż cały okres</button>
      </div>
    `;
  }

  const gradId = `obsidianBarGrad-${idPrefix}`;
  const width = wide ? 760 : 320;
  const height = wide ? 156 : 138;
  const padTop = 24;
  const padBottom = 26;
  const plotH = height - padTop - padBottom;
  const maxVal = Math.max(...buckets.map((b) => b.count), 1);
  const gap = wide ? 18 : 10;
  const maxBarW = wide ? 64 : 44;
  const barW = Math.min(maxBarW, Math.max(18, (width - gap * (buckets.length + 1)) / buckets.length));
  const totalBarsW = buckets.length * barW + (buckets.length - 1) * gap;
  const startX = Math.max(12, (width - totalBarsW) / 2);

  const barsSvg = buckets
    .map((b, i) => {
      const h = Math.max(6, Math.round((b.count / maxVal) * plotH));
      const x = startX + i * (barW + gap);
      const y = padTop + (plotH - h);
      const cx = x + barW / 2;
      return `
        <g>
          <rect class="chart-bar" style="fill:url(#${gradId})" x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${barW.toFixed(1)}" height="${h.toFixed(1)}" rx="6">
            <title>${escapeHtml(b.label)}: ${b.count}</title>
          </rect>
          <text class="chart-bar-label" x="${cx.toFixed(1)}" y="${(y - 6).toFixed(1)}" text-anchor="middle">${b.count}</text>
          <text class="chart-axis-label" x="${cx.toFixed(1)}" y="${height - 6}" text-anchor="middle">${escapeHtml(b.label)}</text>
        </g>
      `;
    })
    .join('');

  return `
    <div class="chart-wrap">
      <svg class="chart-svg" viewBox="0 0 ${width} ${height}" role="img" aria-label="Wykres aktywności zespołu">
        <defs>
          <linearGradient id="${gradId}" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#e2e8f0" stop-opacity="0.92" />
            <stop offset="100%" stop-color="#64748b" stop-opacity="0.45" />
          </linearGradient>
        </defs>
        <line class="chart-grid-line" x1="0" y1="${padTop}" x2="${width}" y2="${padTop}" />
        <line class="chart-grid-line" x1="0" y1="${padTop + plotH / 2}" x2="${width}" y2="${padTop + plotH / 2}" />
        <line class="chart-grid-line" x1="0" y1="${padTop + plotH}" x2="${width}" y2="${padTop + plotH}" />
        ${barsSvg}
      </svg>
      <p class="chart-note">${escapeHtml(note)}</p>
    </div>
  `;
}

function renderCompositionPanel(agents) {
  const roleCounts = new Map();
  const skillCounts = new Map();
  for (const a of agents) {
    roleCounts.set(a.role, (roleCounts.get(a.role) || 0) + 1);
    for (const sk of a.skills.slice(0, 3)) {
      skillCounts.set(sk, (skillCounts.get(sk) || 0) + 1);
    }
  }
  const topRoles = [...roleCounts.entries()].sort((a, b) => b[1] - a[1]).slice(0, 6);
  const maxRole = Math.max(...topRoles.map((r) => r[1]), 1);

  return `
    <div class="composition-list">
      ${topRoles
        .map(
          ([role, count]) => `
        <div class="composition-row">
          <div class="composition-meta">
            <span>${escapeHtml(role)}</span>
            <strong class="num">${count}</strong>
          </div>
          <div class="composition-bar-track">
            <div class="composition-bar-fill" style="width:${Math.round((count / maxRole) * 100)}%"></div>
          </div>
        </div>
      `
        )
        .join('')}
    </div>
    <p class="chart-note">Brak historii zadań — podsumowanie oparte na składzie zespołu i rolach.</p>
  `;
}

function renderStatsStrip(periodTasks, activeIds) {
  const { team, hasTaskHistory, agents } = state.data;
  const doneInPeriod = periodTasks.filter((t) => t.status === 'done');
  const verifiedInPeriod = periodTasks.filter((t) => t.verified);
  const periodLabel = PERIOD_LABELS[state.period];

  const uniqueRoles = new Set(agents.map((a) => a.role)).size;
  const uniqueSkills = new Set(agents.flatMap((a) => a.skills)).size;

  const tiles = [
    {
      action: 'team-all',
      label: 'Agenci w zespole',
      value: String(team.totalAgents),
      isText: false,
      sub: `${uniqueRoles} specjalizacji w ekipie`,
      aria: `Agenci w zespole: ${team.totalAgents}. Kliknij, aby zobaczyć wszystkich agentów.`
    },
    hasTaskHistory
      ? {
          action: 'activity-done',
          label: `Ukończone zadania (${periodLabel})`,
          value: String(doneInPeriod.length),
          isText: false,
          sub: doneInPeriod.length === 0 ? '0 ukończonych zadań w tym okresie' : 'Kliknij, aby zobaczyć źródłowe zadania',
          aria: `Ukończone zadania: ${doneInPeriod.length}. Kliknij, aby przejść do listy zadań.`
        }
      : {
          action: 'activity-all',
          label: 'Historia zadań',
          value: 'Brak historii zadań',
          isText: true,
          sub: 'Brak zapisanych plików zadań w projekcie',
          aria: 'Brak historii zadań w tym projekcie.'
        },
    hasTaskHistory
      ? {
          action: 'team-active',
          label: `Aktywni agenci (${periodLabel})`,
          value: `${activeIds.size} / ${team.totalAgents}`,
          isText: false,
          sub: activeIds.size === 0 ? 'Brak aktywności w tym okresie' : 'Agenci z udokumentowaną pracą',
          aria: `Aktywni agenci: ${activeIds.size} z ${team.totalAgents}. Kliknij, aby przefiltrować zespół.`
        }
      : {
          action: 'team-all',
          label: 'Role w zespole',
          value: String(uniqueRoles),
          isText: false,
          sub: 'Na podstawie kart profilowych',
          aria: `Role w zespole: ${uniqueRoles}. Kliknij, aby przejrzeć zespół.`
        },
    hasTaskHistory
      ? {
          action: 'activity-verified',
          label: `Wyniki z dowodem (${periodLabel})`,
          value: String(verifiedInPeriod.length),
          isText: false,
          sub: verifiedInPeriod.length === 0 ? 'Brak zweryfikowanych wyników' : 'Z raportem lub kontrolą jakości',
          aria: `Wyniki z dowodem: ${verifiedInPeriod.length}. Kliknij, aby przejść do listy.`
        }
      : {
          action: 'team-all',
          label: 'Zdefiniowane umiejętności',
          value: String(uniqueSkills),
          isText: false,
          sub: 'Dostępne w wyszukiwarce zespołu',
          aria: `Zdefiniowane umiejętności: ${uniqueSkills}.`
        }
  ];

  els.statsStrip.innerHTML = tiles
    .map(
      (tile) => `
      <button type="button" class="stat-tile" data-stat-action="${escapeHtml(tile.action)}" aria-label="${escapeHtml(tile.aria)}">
        <span class="stat-label-row">
          <span class="stat-label">${escapeHtml(tile.label)}</span>
          <span class="stat-arrow" aria-hidden="true">→</span>
        </span>
        <span class="stat-value ${tile.isText ? 'is-text-state' : ''}">${escapeHtml(tile.value)}</span>
        <span class="stat-sub">${escapeHtml(tile.sub)}</span>
      </button>
    `
    )
    .join('');
}

function renderQuickTags() {
  const currentNorm = normalizeQuery(state.searchQuery);
  els.overviewQuickTags.innerHTML = QUICK_SEARCH_HINTS.map((hint) => {
    const active = currentNorm === normalizeQuery(hint.query);
    return `
      <button type="button" class="quick-tag ${active ? 'is-active' : ''}" data-quick-query="${escapeHtml(hint.query)}">
        ${escapeHtml(hint.label)}
      </button>
    `;
  }).join('');
}

function renderOverview(periodTasks, activeIds) {
  const filtered = filterAgents(state.data.agents, { query: state.searchQuery });

  if (state.searchQuery.trim()) {
    els.overviewGalleryCaption.textContent = `Znaleziono ${filtered.length} z ${state.data.agents.length} agentów dla zapytania „${state.searchQuery.trim()}”.`;
  } else {
    els.overviewGalleryCaption.textContent = 'Kliknij portret, aby sprawdzić specjalizację, ostatni rezultat i współpracę.';
  }

  if (filtered.length === 0) {
    els.overviewGallery.innerHTML = `
      <div class="empty-state" style="grid-column: 1 / -1;">
        <h3>Brak pasujących agentów</h3>
        <p>Nie znaleziono osoby dla frazy „${escapeHtml(state.searchQuery)}”. Spróbuj wpisać np. „montaż”, „kod”, „grafika” lub wyczyść filtr.</p>
        <button type="button" class="btn-secondary" data-clear-search>Wyczyść wyszukiwanie</button>
      </div>
    `;
  } else {
    els.overviewGallery.innerHTML = filtered.map((a) => renderAgentCard(a, periodTasks)).join('');
  }

  // Prawa kolumna: wykres + lista zdarzeń (lub skład i umiejętności, gdy brak historii)
  if (!state.data.hasTaskHistory) {
    els.overviewChartTitle.textContent = 'Skład i role zespołu';
    els.overviewChartBadge.textContent = `${state.data.agents.length} osób`;
    els.overviewChartBody.innerHTML = renderCompositionPanel(state.data.agents);

    els.overviewFeedTitle.textContent = 'Kluczowe umiejętności';
    els.gotoAllActivity.hidden = true;
    const allSkills = [...new Set(state.data.agents.flatMap((a) => a.skills))].slice(0, 14);
    els.overviewFeedBody.innerHTML = `
      <div class="skills-wrap">
        ${allSkills
          .map(
            (sk) =>
              `<button type="button" class="quick-tag" data-quick-query="${escapeHtml(sk)}">${escapeHtml(sk)}</button>`
          )
          .join('')}
      </div>
      <p class="chart-note">Kliknij umiejętność, aby przefiltrować galerię zespołu.</p>
    `;
  } else {
    const doneTasks = periodTasks.filter((t) => t.status === 'done');
    els.overviewChartTitle.textContent = 'Aktywność w okresie';
    els.overviewChartBadge.textContent = PERIOD_LABELS[state.period];
    els.overviewChartBody.innerHTML = renderActivityChartSvg(doneTasks, { idPrefix: 'ov', wide: false });

    els.overviewFeedTitle.textContent = 'Ostatnie zdarzenia';
    els.gotoAllActivity.hidden = false;

    if (periodTasks.length === 0) {
      els.overviewFeedBody.innerHTML = `
        <div class="empty-state">
          <h3>0 ukończonych zadań</h3>
          <p>W okresie „${escapeHtml(PERIOD_LABELS[state.period])}” brak zdarzeń. Przełącz okres, aby zobaczyć wcześniejszą pracę.</p>
          <button type="button" class="btn-secondary" data-set-period="all">Pokaż cały okres</button>
        </div>
      `;
    } else {
      const recent = periodTasks.slice(0, 6);
      els.overviewFeedBody.innerHTML = `
        <ul class="feed-list">
          ${recent
            .map(
              (t) => `
            <li>
              <button type="button" class="feed-item" data-agent-id="${escapeHtml(t.agentId)}">
                <span class="feed-item-head">
                  <span class="feed-agent">${escapeHtml(t.agentName)}</span>
                  <span class="feed-time">${escapeHtml(formatDateTime(t.timestamp))}</span>
                </span>
                <span class="feed-title">${escapeHtml(t.title)}</span>
              </button>
            </li>
          `
            )
            .join('')}
        </ul>
      `;
    }
  }
}

function renderTeamView(periodTasks, activeIds) {
  const filtered = filterAgents(state.data.agents, {
    query: state.searchQuery,
    filter: state.teamFilter,
    activeIds
  });

  // Synchronizuj stan pigułek
  els.teamFilterPills.querySelectorAll('.pill-btn').forEach((btn) => {
    btn.classList.toggle('is-active', btn.dataset.teamFilter === state.teamFilter);
  });

  const filterLabel =
    state.teamFilter === 'active'
      ? `aktywni w okresie (${PERIOD_LABELS[state.period]})`
      : state.teamFilter === 'attention'
        ? 'wymagający uwagi technicznej'
        : 'wszyscy';
  els.teamViewCaption.textContent = `Wyświetlono ${filtered.length} z ${state.data.agents.length} agentów (${filterLabel}).`;

  if (filtered.length === 0) {
    els.teamGallery.innerHTML = `
      <div class="empty-state" style="grid-column: 1 / -1;">
        <h3>Brak agentów dla wybranego filtra</h3>
        <p>Zmień filtr lub frazę wyszukiwania, aby zobaczyć cały zespół.</p>
        <button type="button" class="btn-secondary" data-reset-team-filters>Pokaż wszystkich agentów</button>
      </div>
    `;
  } else {
    els.teamGallery.innerHTML = filtered.map((a) => renderAgentCard(a, periodTasks)).join('');
  }
}

function renderActivityView(periodTasks) {
  // Wypełnij dropdown agentów zachowując aktualny wybór
  const currentVal = state.activityAgent;
  els.activityAgentSelect.innerHTML =
    '<option value="all">Wszyscy agenci</option>' +
    state.data.agents
      .map((a) => `<option value="${escapeHtml(a.id)}">${escapeHtml(a.name)}</option>`)
      .join('');
  els.activityAgentSelect.value = state.data.agents.some((a) => a.id === currentVal) ? currentVal : 'all';

  els.activityFilterPills.querySelectorAll('.pill-btn').forEach((btn) => {
    btn.classList.toggle('is-active', btn.dataset.activityFilter === state.activityFilter);
  });

  if (!state.data.hasTaskHistory) {
    els.activityChartPanel.hidden = true;
    els.activityViewCaption.textContent = 'Brak historii zadań w plikach projektu.';
    els.activityListBody.innerHTML = `
      <div class="empty-state">
        <h3>Brak historii zadań</h3>
        <p>W tym workspace znaleziono wyłącznie profile agentów. Gdy pojawią się wpisy w <code>TASKS.md</code> lub pliki w <code>output/</code>, pojawią się tutaj po odświeżeniu.</p>
        <button type="button" class="btn-secondary" data-switch-view="team">Przejdź do galerii zespołu</button>
      </div>
    `;
    return;
  }

  let list = [...periodTasks];
  if (state.activityFilter === 'done') list = list.filter((t) => t.status === 'done');
  if (state.activityFilter === 'verified') list = list.filter((t) => t.verified);
  if (state.activityAgent !== 'all') list = list.filter((t) => t.agentId === state.activityAgent);

  els.activityChartPanel.hidden = false;
  els.activityChartBadge.textContent = `${PERIOD_LABELS[state.period]} · ${list.length}`;
  els.activityChartBody.innerHTML = renderActivityChartSvg(list, { idPrefix: 'act', wide: true });

  els.activityViewCaption.textContent = `Pokazano ${list.length} zdarzeń dla okresu „${PERIOD_LABELS[state.period]}”.`;

  if (list.length === 0) {
    els.activityListBody.innerHTML = `
      <div class="empty-state">
        <h3>0 ukończonych zadań</h3>
        <p>Brak udokumentowanych zadań pasujących do wybranego okresu i filtrów.</p>
        <button type="button" class="btn-secondary" data-set-period="all">Pokaż cały okres</button>
      </div>
    `;
    return;
  }

  els.activityListBody.innerHTML = `
    <div class="activity-table">
      ${list
        .map(
          (t) => `
        <article class="activity-row">
          <div class="activity-row-main">
            <div class="activity-row-top">
              <span class="task-id-chip">${escapeHtml(t.taskGroup)}</span>
              ${t.score !== null ? `<span class="score-pill">${t.score}/100</span>` : ''}
              ${t.verified ? `<span class="verified-pill">Zweryfikowane</span>` : ''}
            </div>
            <h4 class="activity-row-title">${escapeHtml(t.title)}</h4>
            <p class="activity-row-summary">${escapeHtml(t.summary)}</p>
            <div class="activity-row-meta">
              <span>Wykonawca: <strong>${escapeHtml(t.agentName)}</strong></span>
              <span class="task-time">${escapeHtml(formatDateTime(t.timestamp))}</span>
              <span>Źródło: <code>${escapeHtml(t.source)}</code></span>
            </div>
          </div>
          <div class="activity-row-actions">
            ${
              t.artifact
                ? `<button type="button" class="btn-primary" data-open-artifact="${escapeHtml(t.artifact.relPath)}">Otwórz rezultat</button>`
                : ''
            }
            <button type="button" class="btn-ghost" data-agent-id="${escapeHtml(t.agentId)}">Profil</button>
          </div>
        </article>
      `
        )
        .join('')}
    </div>
  `;
}

function attachPortraitFallbacks(container) {
  container.querySelectorAll('img.portrait-img').forEach((img) => {
    img.addEventListener(
      'error',
      () => {
        const fb = img.dataset.fallback;
        if (fb && img.src !== new URL(fb, location.origin).href) {
          img.src = fb;
          img.dataset.fallback = '';
        }
      },
      { once: true }
    );
  });
}

function renderAll() {
  if (!state.data) return;

  const { team, agents } = state.data;
  const periodTasks = getTasksInPeriod();
  const activeIds = getActiveAgentIdsInPeriod(periodTasks);

  document.title = `${team.name} — Dashboard zespołu`;
  els.railTeamName.textContent = team.name;
  els.teamTitle.textContent = team.name;
  els.teamSubtitle.textContent = team.subtitle;
  els.lastSyncTime.textContent = formatTimeOnly(state.data.generatedAt);
  els.navTeamCount.textContent = String(agents.length);
  els.navActivityCount.textContent = state.data.hasTaskHistory ? String(periodTasks.length) : '—';

  // Synchronizuj przyciski nawigacji i okresu
  document.querySelectorAll('.nav-btn').forEach((btn) => {
    const active = btn.dataset.view === state.view;
    btn.classList.toggle('is-active', active);
    if (active) btn.setAttribute('aria-current', 'page');
    else btn.removeAttribute('aria-current');
  });

  document.querySelectorAll('.period-btn').forEach((btn) => {
    btn.classList.toggle('is-active', btn.dataset.period === state.period);
  });

  // Synchronizuj pola wyszukiwania
  if (els.overviewSearch.value !== state.searchQuery) els.overviewSearch.value = state.searchQuery;
  if (els.teamSearch.value !== state.searchQuery) els.teamSearch.value = state.searchQuery;
  els.overviewSearchClear.hidden = !state.searchQuery;
  els.teamSearchClear.hidden = !state.searchQuery;

  // Przełącz widoczność sekcji
  Object.entries(els.views).forEach(([key, section]) => {
    section.hidden = key !== state.view;
  });

  renderStatsStrip(periodTasks, activeIds);
  renderQuickTags();

  if (state.view === 'overview') {
    renderOverview(periodTasks, activeIds);
    attachPortraitFallbacks(els.overviewGallery);
  } else if (state.view === 'team') {
    renderTeamView(periodTasks, activeIds);
    attachPortraitFallbacks(els.teamGallery);
  } else if (state.view === 'activity') {
    renderActivityView(periodTasks);
  }
}

// Próbkowanie dominujących kolorów z krawędzi portretu do refrakcji szklanego brzegu profilu
async function applyDrawerRefractionColors(agent) {
  const fallbackA = agent.palette.accent;
  const fallbackB = agent.palette.accent2 || agent.palette.accent;
  els.profileDrawer.style.setProperty('--refract-a', fallbackA);
  els.profileDrawer.style.setProperty('--refract-b', fallbackB);

  if (!agent.avatar) return;
  const cacheKey = agent.avatar.thumbUrl;
  if (portraitColorCache.has(cacheKey)) {
    const [c1, c2] = portraitColorCache.get(cacheKey);
    els.profileDrawer.style.setProperty('--refract-a', c1);
    els.profileDrawer.style.setProperty('--refract-b', c2);
    return;
  }

  try {
    const img = new Image();
    img.crossOrigin = 'anonymous';
    img.src = cacheKey;
    await img.decode();
    const canvas = document.createElement('canvas');
    canvas.width = 12;
    canvas.height = 12;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(img, 0, 0, 12, 12);
    const pixels = ctx.getImageData(0, 0, 12, 12).data;

    let bestTop = null;
    let bestBot = null;
    for (let y = 0; y < 12; y++) {
      for (let x = 0; x < 12; x++) {
        const idx = (y * 12 + x) * 4;
        const r = pixels[idx];
        const g = pixels[idx + 1];
        const b = pixels[idx + 2];
        const sat = Math.max(r, g, b) - Math.min(r, g, b);
        const lum = r * 0.3 + g * 0.59 + b * 0.11;
        if (lum < 45 || lum > 235) continue;
        if (y < 6 && (!bestTop || sat > bestTop.sat)) bestTop = { r, g, b, sat };
        if (y >= 6 && (!bestBot || sat > bestBot.sat)) bestBot = { r, g, b, sat };
      }
    }
    const c1 = bestTop ? `rgb(${bestTop.r}, ${bestTop.g}, ${bestTop.b})` : fallbackA;
    const c2 = bestBot ? `rgb(${bestBot.r}, ${bestBot.g}, ${bestBot.b})` : fallbackB;
    portraitColorCache.set(cacheKey, [c1, c2]);
    if (state.openProfileId === agent.id) {
      els.profileDrawer.style.setProperty('--refract-a', c1);
      els.profileDrawer.style.setProperty('--refract-b', c2);
    }
  } catch {
    // Bezpieczny fallback do palety agenta
  }
}

function renderProfileDrawer(agent) {
  const agentTasks = state.data.tasks.filter((t) => t.agentId === agent.id);
  const latestWithArtifact = agentTasks.find((t) => t.artifact);

  els.drawerCodeTag.textContent = agent.code;

  let statusPill = `<span class="status-pill is-ready"><span class="status-dot" aria-hidden="true"></span>${escapeHtml(agent.status.label)}</span>`;
  if (agent.isWorkingNow) {
    statusPill = `<span class="status-pill is-working"><span class="status-dot" aria-hidden="true"></span>Pracuje teraz</span>`;
  } else if (agent.status.state === 'attention') {
    statusPill = `<span class="status-pill is-attention"><span class="status-dot" aria-hidden="true"></span>${escapeHtml(agent.status.label)}</span>`;
  }

  const latestResultHtml = latestWithArtifact
    ? `
      <div class="latest-result-card">
        <div class="latest-result-info">
          <span class="latest-result-kicker">Ostatni dostępny rezultat</span>
          <span class="latest-result-name">${escapeHtml(latestWithArtifact.artifact.name)}</span>
        </div>
        <button type="button" class="btn-primary" data-open-artifact="${escapeHtml(latestWithArtifact.artifact.relPath)}">
          Otwórz rezultat
        </button>
      </div>
    `
    : '';

  let tasksContentHtml = '';
  if (!state.data.hasTaskHistory) {
    tasksContentHtml = `<p class="profile-task-desc">Brak historii zadań w plikach projektu.</p>`;
  } else if (agentTasks.length === 0) {
    tasksContentHtml = `<p class="profile-task-desc">Brak udokumentowanych zadań dla tej osoby.</p>`;
  } else {
    tasksContentHtml = `
      <div class="profile-task-list">
        ${agentTasks
          .slice(0, 6)
          .map(
            (t) => `
          <div class="profile-task-item">
            <div class="profile-task-head">
              <span class="profile-task-title">${escapeHtml(t.title)}</span>
              <span class="feed-time">${escapeHtml(formatDateTime(t.timestamp))}</span>
            </div>
            <p class="profile-task-desc">${escapeHtml(t.summary)}</p>
            <div class="profile-task-actions">
              ${t.score !== null ? `<span class="score-pill">${t.score}/100</span>` : ''}
              ${
                t.artifact
                  ? `<button type="button" class="btn-secondary" data-open-artifact="${escapeHtml(t.artifact.relPath)}">Podgląd: ${escapeHtml(t.artifact.name)}</button>`
                  : ''
              }
            </div>
          </div>
        `
          )
          .join('')}
      </div>
    `;
  }

  const hasHandoffs = agent.handoffsOut.length > 0 || agent.handoffsIn.length > 0;
  const handoffsHtml = hasHandoffs
    ? `
      <section class="profile-section" aria-label="Współpraca w zespole">
        <h3 class="profile-section-title">Współpraca i przekazywanie pracy</h3>
        ${
          agent.handoffsOut.length > 0
            ? `
          <span class="help-box-label" style="margin-bottom:8px;">Komu przekazuje pracę</span>
          <div class="handoff-list">
            ${agent.handoffsOut
              .slice(0, 6)
              .map(
                (h) => `
              <button type="button" class="handoff-item" data-switch-profile="${escapeHtml(h.agentId)}">
                <div>
                  <div class="handoff-target">→ ${escapeHtml(h.agentName)} <span style="color:var(--text-muted);font-weight:500;">(${escapeHtml(h.agentRole)})</span></div>
                  <p class="handoff-what">${escapeHtml(h.what)}</p>
                </div>
                <span class="handoff-trigger">${escapeHtml(h.trigger)}</span>
              </button>
            `
              )
              .join('')}
          </div>
        `
            : ''
        }
        ${
          agent.handoffsIn.length > 0
            ? `
          <span class="help-box-label" style="margin:14px 0 8px;">Od kogo otrzymuje zadania</span>
          <div class="skills-wrap">
            ${[...new Map(agent.handoffsIn.map((h) => [h.agentId, h])).values()]
              .slice(0, 6)
              .map(
                (h) =>
                  `<button type="button" class="quick-tag" data-switch-profile="${escapeHtml(h.agentId)}">${escapeHtml(h.agentName)}</button>`
              )
              .join('')}
          </div>
        `
            : ''
        }
      </section>
    `
    : '';

  els.drawerBody.innerHTML = `
    <div class="profile-hero">
      <div class="profile-portrait">
        ${renderPortraitHtml(agent, { large: true })}
      </div>
      <div class="profile-hero-meta">
        <h2 class="profile-name" id="profile-name">${escapeHtml(agent.name)}</h2>
        <p class="profile-role">${escapeHtml(agent.fullTitle || agent.role)}</p>
        ${agent.formerName ? `<p class="profile-former">Dawniej: ${escapeHtml(agent.formerName)}</p>` : ''}
        <div class="profile-status-line">
          ${statusPill}
        </div>
        ${agent.status.note ? `<p class="profile-former">${escapeHtml(agent.status.note)}</p>` : ''}
        ${agent.character ? `<p class="profile-character" title="Charakter">${escapeHtml(agent.character)}</p>` : ''}
      </div>
    </div>

    <section class="profile-section" aria-label="Z czym się do mnie zwrócić">
      <h3 class="profile-section-title">Z czym się do mnie zwrócić?</h3>
      <p class="profile-lead">${escapeHtml(agent.mission)}</p>
      <div class="profile-help-grid">
        ${
          agent.comeWith
            ? `<div class="help-box"><span class="help-box-label">Przykładowe prośby</span><p class="help-box-text">${escapeHtml(agent.comeWith)}</p></div>`
            : ''
        }
        ${
          agent.deliverables
            ? `<div class="help-box"><span class="help-box-label">Co dostajesz</span><p class="help-box-text">${escapeHtml(agent.deliverables)}</p></div>`
            : ''
        }
        ${
          agent.wontDo
            ? `<div class="help-box"><span class="help-box-label">Granice i bezpieczeństwo</span><p class="help-box-text">${escapeHtml(agent.wontDo)}</p></div>`
            : ''
        }
      </div>
    </section>

    <section class="profile-section" aria-label="Umiejętności">
      <h3 class="profile-section-title">Umiejętności</h3>
      <div class="skills-wrap">
        ${
          agent.skills.length > 0
            ? agent.skills.map((s) => `<span class="skill-chip">${escapeHtml(s)}</span>`).join('')
            : '<span class="profile-task-desc">Brak przypisanych tagów umiejętności.</span>'
        }
      </div>
    </section>

    <section class="profile-section" aria-label="Ostatnie zadania i rezultaty">
      <h3 class="profile-section-title">Ostatnie zadania</h3>
      ${latestResultHtml}
      ${tasksContentHtml}
    </section>

    ${handoffsHtml}

    <details class="tech-details">
      <summary>Szczegóły techniczne (model, narzędzia i konfiguracja)</summary>
      <div class="tech-details-body">
        <div class="tech-kv"><span class="tech-k">Model</span><span class="tech-v">${escapeHtml(agent.tech.model)}</span></div>
        <div class="tech-kv"><span class="tech-k">Dostawca</span><span class="tech-v">${escapeHtml(agent.tech.provider)}</span></div>
        <div class="tech-kv"><span class="tech-k">Playbook roli</span><span class="tech-v"><code>${escapeHtml(agent.tech.playbook)}</code></span></div>
        ${
          agent.tech.workspaceSkills.length > 0
            ? `<div class="tech-kv"><span class="tech-k">Narzędzia / skille</span><span class="tech-v">${escapeHtml(agent.tech.workspaceSkills.join(', '))}</span></div>`
            : ''
        }
        <div class="tech-kv"><span class="tech-k">Plik definicji</span><span class="tech-v"><code>${escapeHtml(agent.tech.cardPath)}</code></span></div>
      </div>
    </details>
  `;

  attachPortraitFallbacks(els.drawerBody);
}

function openProfile(agentId, triggerEl = null) {
  if (!state.data) return;
  const agent = state.data.agents.find((a) => a.id === agentId);
  if (!agent) return;

  // Zachowaj pozycję i element fokusu tylko przy otwieraniu z galerii (nie przy przeskoku między profilami)
  if (!state.openProfileId) {
    state.savedScrollY = window.scrollY;
    state.returnFocusEl = triggerEl || document.activeElement;
  }

  state.openProfileId = agent.id;
  renderProfileDrawer(agent);
  applyDrawerRefractionColors(agent);

  els.drawerBackdrop.hidden = false;
  els.profileDrawer.hidden = false;
  document.body.classList.add('modal-open');

  requestAnimationFrame(() => {
    els.drawerBackdrop.classList.add('is-open');
    els.profileDrawer.classList.add('is-open');
    els.drawerBody.scrollTop = 0;
    els.drawerCloseBtn.focus();
  });
}

function closeProfile() {
  if (!state.openProfileId) return;
  state.openProfileId = null;

  els.drawerBackdrop.classList.remove('is-open');
  els.profileDrawer.classList.remove('is-open');
  document.body.classList.remove('modal-open');

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finish = () => {
    if (state.openProfileId) return;
    els.drawerBackdrop.hidden = true;
    els.profileDrawer.hidden = true;
    // Przywróć poprzednie miejsce w galerii i fokus klawiatury
    window.scrollTo({ top: state.savedScrollY, behavior: 'instant' });
    if (state.returnFocusEl && document.contains(state.returnFocusEl)) {
      state.returnFocusEl.focus({ preventScroll: true });
    }
    state.returnFocusEl = null;
  };

  if (reduced) finish();
  else setTimeout(finish, 240);
}

async function openArtifactPreview(relPath, triggerEl = null) {
  state.artifactReturnFocusEl = triggerEl || document.activeElement;
  state.artifactModalOpen = true;

  els.artifactModalTitle.textContent = 'Wczytywanie rezultatu…';
  els.artifactModalPath.textContent = relPath;
  els.artifactRawLink.hidden = true;
  els.artifactModalContent.innerHTML = '<p style="color:var(--text-secondary);">Pobieranie pliku…</p>';

  els.artifactModalBackdrop.hidden = false;
  els.artifactModal.hidden = false;
  document.body.classList.add('modal-open');
  els.artifactModalClose.focus();

  try {
    const res = await fetch(`/api/artifact?path=${encodeURIComponent(relPath)}`);
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || 'Nie udało się wczytać pliku.');

    els.artifactModalTitle.textContent = data.name;
    els.artifactModalPath.textContent = `${data.relPath} · ${formatBytes(data.size)} · ${formatDateTime(data.updatedAt)}`;

    if (data.kind === 'image') {
      els.artifactRawLink.href = data.rawUrl;
      els.artifactRawLink.hidden = false;
      els.artifactModalContent.innerHTML = `<img class="artifact-image" src="${escapeHtml(data.rawUrl)}" alt="${escapeHtml(data.name)}" />`;
    } else if (data.kind === 'html') {
      els.artifactRawLink.href = data.rawUrl;
      els.artifactRawLink.hidden = false;
      els.artifactModalContent.innerHTML = `<iframe class="artifact-iframe" sandbox="" src="${escapeHtml(data.rawUrl)}" title="${escapeHtml(data.name)}"></iframe>`;
    } else if (data.kind === 'markdown' || data.kind === 'text') {
      els.artifactRawLink.href = `/api/artifact?path=${encodeURIComponent(relPath)}&raw=1`;
      els.artifactRawLink.hidden = false;
      const notice = data.truncated
        ? '<p style="color:#fde68a;font-size:12.5px;margin-top:0;">Wyświetlono początek długiego pliku.</p>'
        : '';
      els.artifactModalContent.innerHTML = `${notice}<pre class="artifact-pre">${escapeHtml(data.content)}</pre>`;
    } else {
      els.artifactRawLink.href = data.rawUrl;
      els.artifactRawLink.hidden = false;
      els.artifactModalContent.innerHTML = `<p style="color:var(--text-secondary);">Ten plik nie ma podglądu tekstowego. Możesz otworzyć go w nowej karcie.</p>`;
    }
  } catch (err) {
    els.artifactModalContent.innerHTML = `<p style="color:#fca5a5;">${escapeHtml(err.message)}</p>`;
  }
}

function closeArtifactPreview() {
  if (!state.artifactModalOpen) return;
  state.artifactModalOpen = false;
  els.artifactModalBackdrop.hidden = true;
  els.artifactModal.hidden = true;
  els.artifactModalContent.innerHTML = '';
  if (!state.openProfileId) {
    document.body.classList.remove('modal-open');
  }
  if (state.artifactReturnFocusEl && document.contains(state.artifactReturnFocusEl)) {
    state.artifactReturnFocusEl.focus();
  }
  state.artifactReturnFocusEl = null;
}

function handleStatAction(action) {
  if (action === 'team-all') {
    state.view = 'team';
    state.teamFilter = 'all';
    state.searchQuery = '';
  } else if (action === 'team-active') {
    state.view = 'team';
    state.teamFilter = 'active';
    state.searchQuery = '';
  } else if (action === 'activity-done') {
    state.view = 'activity';
    state.activityFilter = 'done';
    state.activityAgent = 'all';
  } else if (action === 'activity-verified') {
    state.view = 'activity';
    state.activityFilter = 'verified';
    state.activityAgent = 'all';
  } else if (action === 'activity-all') {
    state.view = 'activity';
    state.activityFilter = 'all';
    state.activityAgent = 'all';
  }
  renderAll();
  window.scrollTo({ top: 0, behavior: 'instant' });
}

function getFocusableElements(container) {
  return [...container.querySelectorAll('a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), summary, [tabindex]:not([tabindex="-1"])')]
    .filter((el) => !el.hidden && el.offsetParent !== null);
}

function trapFocus(e, container) {
  if (e.key !== 'Tab') return;
  const focusables = getFocusableElements(container);
  if (focusables.length === 0) return;
  const first = focusables[0];
  const last = focusables[focusables.length - 1];
  if (e.shiftKey && document.activeElement === first) {
    e.preventDefault();
    last.focus();
  } else if (!e.shiftKey && document.activeElement === last) {
    e.preventDefault();
    first.focus();
  }
}

async function loadWorkspace({ silent = false } = {}) {
  try {
    if (!silent) {
      els.statusBanner.hidden = true;
    }
    const res = await fetch('/api/workspace', { cache: 'no-store' });
    if (!res.ok) throw new Error('Nie udało się odczytać danych workspace’u.');
    state.data = await res.json();
    renderAll();
    if (state.openProfileId) {
      const updated = state.data.agents.find((a) => a.id === state.openProfileId);
      if (updated) renderProfileDrawer(updated);
      else closeProfile();
    }
  } catch (err) {
    els.statusBanner.textContent = err.message || 'Błąd połączenia z lokalnym serwerem dashboardu.';
    els.statusBanner.hidden = false;
  }
}

// ==========================================================================
// Obsługa zdarzeń
// ==========================================================================

document.querySelectorAll('.nav-btn').forEach((btn) => {
  btn.addEventListener('click', () => {
    state.view = btn.dataset.view;
    renderAll();
    window.scrollTo({ top: 0, behavior: 'instant' });
  });
});

document.querySelectorAll('.period-btn').forEach((btn) => {
  btn.addEventListener('click', () => {
    state.period = btn.dataset.period;
    renderAll();
  });
});

function onSearchInput(val) {
  state.searchQuery = val;
  renderAll();
}

els.overviewSearch.addEventListener('input', (e) => onSearchInput(e.target.value));
els.teamSearch.addEventListener('input', (e) => onSearchInput(e.target.value));
els.overviewSearchClear.addEventListener('click', () => {
  onSearchInput('');
  els.overviewSearch.focus();
});
els.teamSearchClear.addEventListener('click', () => {
  onSearchInput('');
  els.teamSearch.focus();
});

els.teamFilterPills.addEventListener('click', (e) => {
  const btn = e.target.closest('[data-team-filter]');
  if (!btn) return;
  state.teamFilter = btn.dataset.teamFilter;
  renderAll();
});

els.activityFilterPills.addEventListener('click', (e) => {
  const btn = e.target.closest('[data-activity-filter]');
  if (!btn) return;
  state.activityFilter = btn.dataset.activityFilter;
  renderAll();
});

els.activityAgentSelect.addEventListener('change', (e) => {
  state.activityAgent = e.target.value;
  renderAll();
});

els.gotoAllActivity.addEventListener('click', () => {
  state.view = 'activity';
  state.activityFilter = 'all';
  state.activityAgent = 'all';
  renderAll();
  window.scrollTo({ top: 0, behavior: 'instant' });
});

els.statsStrip.addEventListener('click', (e) => {
  const tile = e.target.closest('[data-stat-action]');
  if (!tile) return;
  handleStatAction(tile.dataset.statAction);
});

els.refreshBtn.addEventListener('click', () => loadWorkspace());
els.mobileRefreshBtn.addEventListener('click', () => loadWorkspace());

// Delegacja kliknięć w głównej treści i w panelu profilu
document.addEventListener('click', (e) => {
  const agentCard = e.target.closest('[data-agent-id]');
  if (agentCard) {
    openProfile(agentCard.dataset.agentId, agentCard);
    return;
  }

  const switchProfileBtn = e.target.closest('[data-switch-profile]');
  if (switchProfileBtn) {
    openProfile(switchProfileBtn.dataset.switchProfile);
    return;
  }

  const artifactBtn = e.target.closest('[data-open-artifact]');
  if (artifactBtn) {
    openArtifactPreview(artifactBtn.dataset.openArtifact, artifactBtn);
    return;
  }

  const quickTag = e.target.closest('[data-quick-query]');
  if (quickTag) {
    const q = quickTag.dataset.quickQuery;
    state.searchQuery = normalizeQuery(state.searchQuery) === normalizeQuery(q) ? '' : q;
    renderAll();
    return;
  }

  const clearBtn = e.target.closest('[data-clear-search]');
  if (clearBtn) {
    state.searchQuery = '';
    renderAll();
    return;
  }

  const resetTeam = e.target.closest('[data-reset-team-filters]');
  if (resetTeam) {
    state.teamFilter = 'all';
    state.searchQuery = '';
    renderAll();
    return;
  }

  const setPeriodBtn = e.target.closest('[data-set-period]');
  if (setPeriodBtn) {
    state.period = setPeriodBtn.dataset.setPeriod;
    renderAll();
    return;
  }

  const switchViewBtn = e.target.closest('[data-switch-view]');
  if (switchViewBtn) {
    state.view = switchViewBtn.dataset.switchView;
    renderAll();
  }
});

els.drawerCloseBtn.addEventListener('click', closeProfile);
els.drawerBackdrop.addEventListener('click', closeProfile);
els.artifactModalClose.addEventListener('click', closeArtifactPreview);
els.artifactModalBackdrop.addEventListener('click', closeArtifactPreview);

document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') {
    if (state.artifactModalOpen) {
      e.preventDefault();
      closeArtifactPreview();
    } else if (state.openProfileId) {
      e.preventDefault();
      closeProfile();
    }
    return;
  }
  if (state.artifactModalOpen) {
    trapFocus(e, els.artifactModal);
  } else if (state.openProfileId) {
    trapFocus(e, els.profileDrawer);
  }
});

loadWorkspace();
