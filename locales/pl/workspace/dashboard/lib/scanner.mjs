import fs from 'node:fs/promises';
import path from 'node:path';

const IMAGE_EXTS = new Set(['.png', '.jpg', '.jpeg', '.webp', '.avif', '.gif']);

// Deterministyczna, nasycona paleta akcentów do monogramów i refrakcji krawędzi panelu
const AGENT_PALETTE = [
  { bg: '#2c1e3d', accent: '#c084fc', accent2: '#f472b6' },
  { bg: '#182b3a', accent: '#38bdf8', accent2: '#22d3ee' },
  { bg: '#381e2c', accent: '#fb7185', accent2: '#f59e0b' },
  { bg: '#1c302b', accent: '#34d399', accent2: '#2dd4bf' },
  { bg: '#37241a', accent: '#fb923c', accent2: '#f43f5e' },
  { bg: '#1e2640', accent: '#818cf8', accent2: '#38bdf8' },
  { bg: '#2e271a', accent: '#fbbf24', accent2: '#f97316' },
  { bg: '#222b36', accent: '#60a5fa', accent2: '#a78bfa' },
  { bg: '#2a1f2d', accent: '#e879f9', accent2: '#6366f1' },
  { bg: '#192f34', accent: '#2dd4bf', accent2: '#38bdf8' },
  { bg: '#3a1f24', accent: '#f87171', accent2: '#fb923c' },
  { bg: '#24223c', accent: '#a78bfa', accent2: '#f472b6' }
];

// Polskie etykiety dla kluczowych obszarów i skilli oraz słowa kluczowe wyszukiwania
const SKILL_LABELS = {
  'task-router': 'Planowanie i koordynacja',
  engineering: 'Strony, aplikacje i kod',
  marketing: 'Copywriting i kampanie',
  creative: 'Grafika i identyfikacja',
  sales: 'Sprzedaż i oferty',
  'research-seo': 'Research i SEO',
  memory: 'Baza wiedzy i procedury',
  operations: 'Poczta, kalendarz i priorytety',
  quality: 'Kontrola jakości i bezpieczeństwo',
  automation: 'Automatyzacje i harmonogramy',
  cinematic: 'Wideo, rolki i montaż',
  distribution: 'Publikacje i social media',
  'workspace-build': 'Budowa stron i aplikacji',
  'workspace-ci-triage': 'Diagnostyka CI i testów',
  'workspace-git-review': 'Przegląd zmian w kodzie',
  'workspace-codex-cli': 'Przegląd kodu (Codex)',
  'workspace-verify': 'Weryfikacja z dowodem',
  'workspace-handoff': 'Przekazywanie wyników',
  'workspace-marketing': 'Strategia kampanii',
  'workspace-social-content': 'Posty i karuzele',
  'workspace-meta-ads': 'Reklamy Meta Ads',
  'workspace-humanizer': 'Naturalny styl tekstów',
  'workspace-client-onboarding': 'Dołączanie firmy i audyt',
  'workspace-company-brain': 'Kontekst i fakty marki',
  'workspace-campaign-measurement': 'Pomiar skuteczności kampanii',
  'workspace-design': 'Projektowanie wizualne',
  'workspace-ad-creative': 'Kreacje reklamowe',
  'workspace-visual-qa': 'Kontrola wizualna grafik',
  'workspace-intake': 'Kwalifikacja zleceń i leadów',
  'workspace-research': 'Analiza źródeł i konkurencji',
  'workspace-seo': 'Audyt SEO i widoczność',
  'workspace-knowledge': 'Porządkowanie wiedzy',
  'workspace-memory': 'Fakty i decyzje projektu',
  'workspace-restructure': 'Porządkowanie folderów',
  'workspace-docs': 'Instrukcje i dokumentacja',
  'workspace-report': 'Raporty dzienne i tygodniowe',
  'workspace-backlog-triage': 'Priorytetyzacja zadań',
  'workspace-grill': 'Krytyczny przegląd planu',
  'workspace-reels': 'Rolki 9:16, Shorts i montaż',
  'workspace-automation-plan': 'Projektowanie automatów',
  'humanizer-pl': 'Tekst bez śladów AI (skaner)',
  'design-anti-slop': 'Projekt i grafika bez AI-slopu',
  'video-pro': 'Wideo, napisy i kontrola QA',
  'jarvis-jarvis': 'Koordynacja zespołu',
  'jarvis-atlas': 'Inżynieria i kod',
  'jarvis-nova': 'Marketing i copy',
  'jarvis-pixel': 'Grafika i identyfikacja',
  'jarvis-vega': 'Sprzedaż i oferty',
  'jarvis-orion': 'Research i SEO',
  'jarvis-athena': 'Baza wiedzy i pamięć',
  'jarvis-echo': 'Poczta, kalendarz i plan dnia',
  'jarvis-sentinel': 'Kontrola jakości i odbiór',
  'jarvis-hermes': 'Automatyzacje procesów',
  'jarvis-motion': 'Wideo i montaż',
  'jarvis-pulse': 'Publikacje social media',
  'jarvis-design-3d': 'Modelowanie i sceny 3D',
  'jarvis-content-planner': 'Briefy redakcyjne SEO/GEO',
  'jarvis-image-gemini': 'Generowanie obrazów (Gemini)',
  'jarvis-image-gpt': 'Generowanie obrazów (GPT Image)',
  'customer-care': 'Odpowiedzi dla klientów i FAQ',
  'business-numbers': 'Podsumowania pieniędzy i KPI',
  'hiring-kit': 'Uczciwa rekrutacja',
  'local-presence': 'Profil Google i opinie',
  'inbox-triage': 'Skrzynka i plan dnia',
  'conversion-copy': 'Teksty, które sprzedają',
  'client-proposal': 'Oferty w trzech wariantach',
  'jarvis-care': 'Obsługa klienta',
  'jarvis-ledger': 'Finanse i marże',
  'jarvis-metric': 'Tablica KPI',
  'jarvis-talent': 'Rekrutacja i wdrożenie',
  'jarvis-local': 'Lokalna widoczność i opinie'
};

// Polskie synonimy domenowe do wyszukiwania (np. „montaż” znajduje specjalistę od wideo)
const SEARCH_SYNONYMS = {
  cinematic: ['montaż', 'montaz', 'wideo', 'video', 'film', 'filmy', 'rolka', 'rolki', 'shorts', 'tiktok', 'storyboard', 'napisy', 'srt', 'ujęcia', 'kamera', 'klip', 'klipy', 'reels'],
  video: ['montaż', 'montaz', 'wideo', 'film', 'rolki', 'shorts', 'klip', 'napisy'],
  engineering: ['kod', 'programowanie', 'strona', 'landing', 'aplikacja', 'skrypt', 'błąd', 'bug', 'formularz', 'html', 'css', 'naprawa', 'frontend', 'backend', 'deploy'],
  marketing: ['copywriting', 'copy', 'teksty', 'post', 'newsletter', 'hasła', 'kampania', 'promocja', 'treści', 'oferta'],
  creative: ['grafika', 'baner', 'miniatura', 'thumbnail', 'logo', 'obraz', 'wizualizacja', 'identyfikacja', 'design', 'png', 'plakat'],
  sales: ['sprzedaż', 'klient', 'klienci', 'oferta', 'wycena', 'leady', 'crm', 'follow-up', 'reklamy', 'facebook', 'meta ads'],
  'research-seo': ['research', 'badanie', 'google', 'seo', 'konkurencja', 'fakty', 'źródła', 'raport', 'wyszukiwarka', 'ceny'],
  research: ['research', 'seo', 'google', 'konkurencja', 'źródła', 'analiza'],
  memory: ['wiedza', 'faq', 'instrukcja', 'procedura', 'sop', 'notatki', 'ustalenia', 'dokumentacja', 'pamięć'],
  operations: ['poczta', 'mail', 'email', 'kalendarz', 'termin', 'spotkanie', 'priorytety', 'dzień', 'skrzynka'],
  quality: ['qa', 'kontrola', 'jakość', 'sprawdź', 'audyt', 'bezpieczeństwo', 'błędy', 'literówki', 'weryfikacja', 'recenzja'],
  automation: ['automatyzacja', 'automat', 'cron', 'harmonogram', 'webhook', 'integracja', 'autopilot', 'cykliczny'],
  distribution: ['publikacja', 'publikacje', 'social media', 'youtube', 'instagram', 'facebook', 'discord', 'kalendarz postów', 'dystrybucja'],
  orchestration: ['szef', 'koordynacja', 'plan', 'delegowanie', 'projekt', 'zespół', 'kampania']
};

const WORKFLOW_DESC_PL = {
  'Weekday morning': 'Poranny przegląd dnia',
  'New client brief': 'Nowy brief klienta',
  'Website request': 'Zamówienie strony lub aplikacji',
  'Weekly content': 'Tygodniowy pakiet treści',
  'CI failure': 'Naprawa błędu w CI',
  'Sales follow-up due': 'Follow-up sprzedażowy',
  'Monthly reporting': 'Raport miesięczny KPI'
};

const WORKFLOW_RESULT_PL = {
  'Inbox, calendar, AI radar, three priorities': 'Przegląd poczty, kalendarza i trzy priorytety dnia',
  'Source-backed client brain, campaign draft': 'Uporządkowana wiedza o kliencie i szkic kampanii',
  'Tested branch, SEO audit, preview': 'Sprawdzony kod, audyt SEO i podgląd projektu',
  'Platform-ready drafts and review': 'Gotowe szkice pod platformy po kontroli jakości',
  'Reproduction, patch proposal, regression evidence': 'Reprodukcja problemu, poprawka i dowód testów',
  'Draft message, no automatic sending': 'Szkic wiadomości bez automatycznej wysyłki',
  'KPI report with definitions and source dates': 'Raport KPI ze źródłami i datami'
};

function stripDiacritics(str) {
  return String(str || '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/ł/g, 'l')
    .replace(/Ł/g, 'L');
}

function slugify(str) {
  return stripDiacritics(String(str || '').toLowerCase())
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

function hashString(str) {
  let h = 2166136261;
  for (let i = 0; i < str.length; i++) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return Math.abs(h);
}

function getPaletteForKey(key) {
  return AGENT_PALETTE[hashString(String(key || 'agent')) % AGENT_PALETTE.length];
}

function getInitials(name) {
  const clean = String(name || '').replace(/[^\p{L}\p{N}\s-]/gu, ' ').trim();
  const parts = clean.split(/[\s-]+/).filter(Boolean);
  if (parts.length === 0) return 'AI';
  if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase();
  return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
}

async function readTextSafe(filePath) {
  try {
    return await fs.readFile(filePath, 'utf8');
  } catch {
    return null;
  }
}

async function readJsonSafe(filePath) {
  const raw = await readTextSafe(filePath);
  if (!raw) return null;
  try {
    return JSON.parse(raw);
  } catch {
    return null;
  }
}

async function statSafe(filePath) {
  try {
    return await fs.stat(filePath);
  } catch {
    return null;
  }
}

async function readdirSafe(dirPath) {
  try {
    return await fs.readdir(dirPath, { withFileTypes: true });
  } catch {
    return [];
  }
}

function parseAgentMarkdown(mdText, fileId) {
  const result = {
    id: fileId,
    name: '',
    formerName: '',
    code: fileId.toUpperCase(),
    emoji: '',
    title: '',
    mission: '',
    character: '',
    cardSkills: [],
    comeWith: '',
    deliverables: '',
    wontDo: '',
    model: '',
    playbook: '',
    instructions: []
  };
  if (!mdText) return result;

  const lines = mdText.replace(/\r\n/g, '\n').split('\n');
  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (!line) continue;

    if (!result.name && line.startsWith('# ')) {
      const heading = line.slice(2).trim();
      // Wyodrębnij opcjonalne emoji na początku
      const emojiMatch = heading.match(/^([^\p{L}\p{N}]+)\s+(.+)$/u);
      let rest = heading;
      if (emojiMatch && emojiMatch[1].trim().length <= 4) {
        result.emoji = emojiMatch[1].trim();
        rest = emojiMatch[2].trim();
      }
      // Format: "Imię Nazwisko (KOD, dawniej DawneImię)" lub "Imię (KOD)"
      const parenMatch = rest.match(/^(.+?)\s*\(([^)]+)\)\s*$/);
      if (parenMatch) {
        result.name = parenMatch[1].trim();
        const meta = parenMatch[2].trim();
        const dawniejMatch = meta.match(/^([^,]+?)\s*,\s*dawniej\s+(.+)$/i);
        if (dawniejMatch) {
          result.code = dawniejMatch[1].trim();
          result.formerName = dawniejMatch[2].trim();
        } else {
          result.code = meta;
        }
      } else {
        result.name = rest;
      }
      continue;
    }

    if (!result.title && line.startsWith('**') && line.endsWith('**') && line.length > 4) {
      result.title = line.slice(2, -2).trim();
      continue;
    }

    if (result.name && !result.mission && !line.startsWith('|') && !line.startsWith('#') && !line.startsWith('**')) {
      result.mission = line;
      continue;
    }

    // Tabela klucz-wartość: | **Przyjdź z** | ... |
    if (line.startsWith('|')) {
      const cells = line.split('|').map((c) => c.trim()).filter((_, idx, arr) => idx > 0 && idx < arr.length - 1);
      if (cells.length >= 2) {
        const key = cells[0].replace(/\*\*/g, '').trim().toLowerCase();
        const val = cells[1].trim();
        if (key === 'character' || key === 'charakter') {
          result.character = val;
        } else if (key.includes('przyjdź z') || key.includes('przyjdz z') || key.includes('z czym')) {
          result.comeWith = val;
        } else if (key.includes('dostajesz') || key.includes('wynik')) {
          result.deliverables = val;
        } else if (key.includes('czego nie')) {
          result.wontDo = val;
        } else if (key === 'model') {
          result.model = val;
        } else if (key === 'skills' || key === 'skile') {
          result.cardSkills = [...val.matchAll(/`([^`]+)`/g)].map((m) => m[1]);
        } else if (key.includes('playbook') || key === 'skill') {
          result.playbook = val.replace(/`/g, '').trim();
        }
      }
    }

    const stepMatch = line.match(/^\d+\.\s+(.+)$/);
    if (stepMatch) {
      result.instructions.push(stepMatch[1].trim());
    }
  }

  return result;
}

function parseTeamMarkdown(mdText) {
  const info = {
    teamName: 'Zespół agentów AI',
    teamSubtitle: '',
    warningsByName: new Map(),
    tableByName: new Map()
  };
  if (!mdText) return info;

  const lines = mdText.replace(/\r\n/g, '\n').split('\n');
  let inWarnings = false;

  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (line.startsWith('# ') && info.teamName === 'Zespół agentów AI') {
      info.teamName = line.slice(2).split(':')[0].trim();
      continue;
    }
    if (!info.teamSubtitle && line && !line.startsWith('#') && !line.startsWith('>') && !line.startsWith('|')) {
      info.teamSubtitle = line.replace(/\*\*/g, '');
      continue;
    }
    if (line.startsWith('## ')) {
      inWarnings = line.toLowerCase().includes('nie działa') || line.toLowerCase().includes('ograniczenia');
      continue;
    }
    if (inWarnings && line.startsWith('- ')) {
      const m = line.match(/^-\s+\*\*([^*:]+):?\*\*:?\s*(.+)$/);
      if (m) {
        info.warningsByName.set(slugify(m[1]), m[2].trim());
      }
      continue;
    }
    if (line.startsWith('|') && !line.includes('---')) {
      const cells = line.split('|').map((c) => c.trim()).filter((_, i, a) => i > 0 && i < a.length - 1);
      if (cells.length >= 5 && cells[1].includes('**')) {
        const nameMatch = cells[1].match(/\*\*([^*]+)\*\*/);
        if (nameMatch) {
          info.tableByName.set(slugify(nameMatch[1]), {
            summary: cells[3],
            comeWith: cells[4]
          });
        }
      } else if (cells.length >= 3 && cells[0].includes('**')) {
        const nameMatch = cells[0].match(/\*\*([^*]+)\*\*/);
        if (nameMatch) {
          info.tableByName.set(slugify(nameMatch[1]), {
            summary: cells[1],
            comeWith: cells[2]
          });
        }
      }
    }
  }
  return info;
}

function parseRouteKeywords(pyText) {
  const map = new Map();
  if (!pyText) return map;
  const regex = /"([a-z0-9_-]+)"\s*:\s*\(([^)]+)\)/gi;
  let m;
  while ((m = regex.exec(pyText)) !== null) {
    const id = m[1].toLowerCase();
    const words = [...m[2].matchAll(/"([^"]+)"/g)].map((w) => w[1].replace(/^=/, ''));
    map.set(id, words);
  }
  return map;
}

function parseWorkflows(mdText, agentsByCode) {
  const edges = [];
  if (!mdText) return edges;
  const lines = mdText.replace(/\r\n/g, '\n').split('\n');
  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (!line.startsWith('|') || line.includes('---')) continue;
    const cells = line.split('|').map((c) => c.trim()).filter((_, i, a) => i > 0 && i < a.length - 1);
    if (cells.length < 3 || cells[0].toLowerCase() === 'trigger') continue;

    const trigger = WORKFLOW_DESC_PL[cells[0]] || cells[0];
    const sequence = cells[1];
    const resultDesc = WORKFLOW_RESULT_PL[cells[2]] || cells[2];

    const stages = sequence.split('->').map((s) =>
      s
        .split('+')
        .map((code) => code.trim().toUpperCase())
        .filter((code) => agentsByCode.has(code))
    );

    for (let i = 0; i < stages.length - 1; i++) {
      for (const fromCode of stages[i]) {
        for (const toCode of stages[i + 1]) {
          if (fromCode === toCode) continue;
          edges.push({
            fromId: agentsByCode.get(fromCode).id,
            toId: agentsByCode.get(toCode).id,
            trigger,
            artifact: resultDesc
          });
        }
      }
    }
  }
  return edges;
}

async function discoverAvatars(companyDir) {
  const fullDir = path.join(companyDir, 'avatars');
  const thumbsDir = path.join(companyDir, 'avatars', 'thumbs');
  const roleDir = path.join(companyDir, 'avatars', 'role');

  const fullFiles = (await readdirSafe(fullDir))
    .filter((d) => d.isFile() && IMAGE_EXTS.has(path.extname(d.name).toLowerCase()))
    .map((d) => d.name);

  const thumbFiles = (await readdirSafe(thumbsDir))
    .filter((d) => d.isFile() && IMAGE_EXTS.has(path.extname(d.name).toLowerCase()))
    .map((d) => d.name);

  const roleFiles = (await readdirSafe(roleDir))
    .filter((d) => d.isFile() && IMAGE_EXTS.has(path.extname(d.name).toLowerCase()))
    .map((d) => d.name);

  return { fullFiles, thumbFiles, roleFiles };
}

function matchAvatar(agent, { fullFiles, thumbFiles, roleFiles = [] }) {
  if (agent.avatar) {
    const directName = path.basename(agent.avatar);
    const directMatch = fullFiles.find((f) => f === directName);
    if (directMatch) {
      const url = `/api/avatar/${encodeURIComponent(directMatch)}`;
      return { thumbUrl: url, fullUrl: url };
    }
  }

  const orderNum = Number(agent.order);
  if (Number.isFinite(orderNum) && orderNum > 0) {
    const padded = String(orderNum).padStart(2, '0');
    const roleMatch = roleFiles.find((f) => path.parse(f).name === padded);
    if (roleMatch) {
      const roleUrl = `/api/avatar/role/${encodeURIComponent(roleMatch)}`;
      return { thumbUrl: roleUrl, fullUrl: roleUrl };
    }
  }

  const candidates = [
    slugify(agent.name),
    slugify(agent.formerName),
    ...(Array.isArray(agent.aliases) ? agent.aliases.map(slugify) : []),
    slugify(agent.id),
    slugify(agent.code)
  ].filter((c) => c && c.length >= 2);

  const findIn = (files) => {
    for (const cand of candidates) {
      const exact = files.find((f) => {
        const base = slugify(path.parse(f).name).replace(/^\d+-/, '');
        return base === cand;
      });
      if (exact) return exact;
    }
    for (const cand of candidates) {
      const partial = files.find((f) => slugify(path.parse(f).name).includes(cand));
      if (partial) return partial;
    }
    return null;
  };

  const thumb = findIn(thumbFiles);
  const full = findIn(fullFiles);
  if (!thumb && !full) return null;

  return {
    thumbUrl: thumb ? `/api/avatar/thumbs/${encodeURIComponent(thumb)}` : `/api/avatar/${encodeURIComponent(full)}`,
    fullUrl: full ? `/api/avatar/${encodeURIComponent(full)}` : `/api/avatar/thumbs/${encodeURIComponent(thumb)}`
  };
}

function formatStatusPl(rawStatus, warningNote) {
  if (!rawStatus) return { state: 'ready', label: 'Gotowy', note: warningNote || '' };
  const lower = rawStatus.toLowerCase();
  if (lower === 'unmapped') return { state: 'ready', label: 'Profil jeszcze niepodłączony', note: warningNote || '' };
  if (lower.includes('limited') || lower.includes('error') || lower.includes('certificate')) {
    return {
      state: 'attention',
      label: 'Gotowy z uwagą',
      note: warningNote || rawStatus
    };
  }
  if (lower.includes('ready')) {
    return {
      state: 'ready',
      label: 'Gotowy',
      note: warningNote || ''
    };
  }
  return { state: 'ready', label: rawStatus, note: warningNote || '' };
}

function parsePolishDate(str) {
  if (!str) return null;
  const iso = str.match(/(\d{4}-\d{2}-\d{2})/);
  if (iso) return iso[1];
  return null;
}

function pickPrimaryDeliverable(files) {
  if (!files || files.length === 0) return null;
  const score = (name) => {
    const lower = name.toLowerCase();
    if (lower === 'self-check.md') return 5;
    if (lower === 'sources.md' || lower === 'prompt.md' || lower.includes('otwarte-pytania')) return 45;
    if (lower === 'index.html') return 100;
    if (lower.endsWith('.png') || lower.endsWith('.jpg') || lower.endsWith('.webp')) {
      if (lower.includes('mobile') || lower.includes('desktop')) return 55;
      return 96;
    }
    if (lower.includes('raport') || lower.includes('plan') || lower.includes('teksty') || lower.includes('kalendarz') || lower.includes('faq') || lower.includes('triaz')) {
      return 92;
    }
    if (lower.endsWith('.md')) return 82;
    if (lower.endsWith('.html')) return 80;
    if (lower.endsWith('.srt') || lower.endsWith('.txt')) return 60;
    return 40;
  };
  return [...files].sort((a, b) => score(b.name) - score(a.name) || b.mtimeMs - a.mtimeMs)[0];
}

async function extractReadableTitle(absPath, fallbackName) {
  const ext = path.extname(absPath).toLowerCase();
  if (ext === '.html') {
    const html = await readTextSafe(absPath);
    const m = html && html.match(/<title>([^<]+)<\/title>/i);
    if (m && m[1].trim()) return m[1].trim().slice(0, 72);
  } else if (ext === '.md') {
    const md = await readTextSafe(absPath);
    const heading = md && md.split('\n').find((l) => l.trim().startsWith('# '));
    if (heading) {
      const clean = heading
        .replace(/^#+\s*/, '')
        .replace(/^BENCH-\d+\s*(?:[|:•·—–-]+\s*)?/i, '')
        .trim();
      if (clean) return clean.slice(0, 72);
    }
  }
  return fallbackName.replace(/\.[^.]+$/, '').replace(/[_-]+/g, ' ');
}

function resolveAgentByToken(token, agents) {
  const s = slugify(token);
  if (!s) return null;
  for (const a of agents) {
    const aliases = [
      a.id,
      a.code,
      a.name,
      a.formerName,
      ...(Array.isArray(a.aliases) ? a.aliases : []),
      a.name.split(' ')[0]
    ]
      .map(slugify)
      .filter(Boolean);
    if (aliases.includes(s)) return a;
  }
  for (const a of agents) {
    const aliases = [
      a.name,
      a.formerName,
      ...(Array.isArray(a.aliases) ? a.aliases : [])
    ]
      .map(slugify)
      .filter(Boolean);
    if (aliases.some((al) => al.includes(s) || s.includes(al))) return a;
  }
  return null;
}

async function parseBenchResultsTable(filePath, agents) {
  const md = await readTextSafe(filePath);
  const byAgentId = new Map();
  if (!md) return { summaryDate: null, byAgentId };

  const summaryDate = parsePolishDate(md);
  const lines = md.replace(/\r\n/g, '\n').split('\n');
  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (!line.startsWith('|') || line.includes('---')) continue;
    const cells = line.split('|').map((c) => c.trim()).filter((_, i, a) => i > 0 && i < a.length - 1);
    if (cells.length < 9 || cells[0].toLowerCase() === 'agent') continue;
    const agent = resolveAgentByToken(cells[0], agents);
    if (!agent) continue;
    const scoreNum = parseInt(cells[7].replace(/\D/g, ''), 10);
    byAgentId.set(agent.id, {
      score: Number.isFinite(scoreNum) ? scoreNum : null,
      highlight: cells[8],
      roleLabel: cells[1]
    });
  }
  return { summaryDate, byAgentId };
}

async function parseTasksTable(companyDir, agents) {
  const tasksPath = path.join(companyDir, 'TASKS.md');
  const md = await readTextSafe(tasksPath);
  if (!md) return { rows: [], fileMtime: null };
  const st = await statSafe(tasksPath);
  const rows = [];
  const lines = md.replace(/\r\n/g, '\n').split('\n');
  // Columns are read by header (tools/task.py, English or Polish board). Legacy layout: ID, Kto, Status, Dowód, Następny krok.
  let col = null;
  const key = (h) => stripDiacritics(h.toLowerCase());
  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (!line.startsWith('|') || /^\|[\s|:-]+\|$/.test(line)) continue;
    const cells = line.split('|').map((c) => c.trim()).filter((_, i, a) => i > 0 && i < a.length - 1);
    if (cells[0] && cells[0].toLowerCase() === 'id') {
      col = {};
      cells.forEach((h, i) => { col[key(h)] = i; });
      continue;
    }
    if (!col || cells.length < 4) continue;
    const get = (...names) => {
      for (const n of names) if (col[n] !== undefined) return cells[col[n]] || '';
      return '';
    };
    const who = get('owner', 'wlasciciel', 'kto');
    rows.push({
      id: cells[0],
      goal: get('goal', 'cel'),
      who,
      due: get('due', 'termin'),
      acceptance: get('acceptance', 'kryterium odbioru'),
      status: get('status'),
      dependsOn: get('depends on', 'zalezy od'),
      evidence: get('evidence', 'dowod'),
      nextStep: get('next step', 'nastepny krok'),
      agent: resolveAgentByToken(who.split('+')[0], agents)
    });
  }
  return { rows, fileMtime: st ? st.mtime.toISOString() : null };
}

function classifyStatus(statusText) {
  const s = stripDiacritics(String(statusText || '').toLowerCase());
  if (s.includes('zrobione') || s.includes('done') || s.includes('ukonczon') || s.includes('gotowe')) return 'done';
  if (s.includes('toku') || s.includes('running') || s.includes('progress') || s.includes('trwa')) return 'in_progress';
  if (s.includes('blok') || s.includes('fail')) return 'blocked';
  if (s.includes('kontrol') || s.includes('review') || s.includes('przydziel') || s.includes('propozycj') ||
      s.includes('zatwierdz') || s.includes('approved') || s.includes('assigned') || s.includes('proposed')) return 'in_progress';
  if (s.includes('anulow') || s.includes('cancel')) return 'blocked';
  return 'done';
}

async function discoverTasksAndOutputs(companyDir, agents, primaryId) {
  const tasks = [];
  let hasTaskHistory = false;

  const outputRoot = path.join(companyDir, 'output');
  const evidenceRoot = path.join(companyDir, 'evidence');
  const primaryAgent = agents.find((a) => a.id === primaryId) || agents[0] || null;

  // 1. Przejrzyj katalogi zadań w output/<TASK_DIR>/
  const outputEntries = await readdirSafe(outputRoot);
  const taskDirs = outputEntries.filter((e) => e.isDirectory());

  const coveredTaskIds = new Set();

  for (const taskDir of taskDirs) {
    const taskFolderName = taskDir.name;
    const fullTaskDir = path.join(outputRoot, taskFolderName);
    const subEntries = await readdirSafe(fullTaskDir);

    // Sprawdź czy jest tabela wyników np. WYNIKI.md
    const wynikiPath = path.join(fullTaskDir, 'WYNIKI.md');
    const wynikiInfo = await parseBenchResultsTable(wynikiPath, agents);
    const wynikiStat = await statSafe(wynikiPath);

    // Sprawdź powiązany folder w evidence/
    let evidenceDirName = null;
    const evEntries = await readdirSafe(evidenceRoot);
    for (const ev of evEntries) {
      if (ev.isDirectory() && (ev.name.toUpperCase() === taskFolderName.toUpperCase() || ev.name.toUpperCase().startsWith(taskFolderName.toUpperCase() + '-'))) {
        evidenceDirName = ev.name;
        break;
      }
    }
    const taskCode = evidenceDirName || taskFolderName;
    coveredTaskIds.add(taskCode.toUpperCase());
    coveredTaskIds.add(taskFolderName.toUpperCase());

    let receipt = null;
    if (evidenceDirName) {
      receipt = await readJsonSafe(path.join(evidenceRoot, evidenceDirName, 'receipt.json'));
    }

    // Podfoldery per agent w output/<TASK_DIR>/<agent>/
    let foundSubAgentOutputs = 0;
    for (const sub of subEntries) {
      if (!sub.isDirectory()) continue;
      const agent = resolveAgentByToken(sub.name, agents);
      if (!agent) continue;

      const agentOutDir = path.join(fullTaskDir, sub.name);
      const files = [];
      for (const f of await readdirSafe(agentOutDir)) {
        if (!f.isFile()) continue;
        const st = await statSafe(path.join(agentOutDir, f.name));
        if (!st) continue;
        files.push({
          name: f.name,
          relPath: `output/${taskFolderName}/${sub.name}/${f.name}`,
          size: st.size,
          mtimeMs: st.mtimeMs,
          mtimeIso: st.mtime.toISOString(),
          ext: path.extname(f.name).toLowerCase()
        });
      }
      if (files.length === 0) continue;

      foundSubAgentOutputs++;
      hasTaskHistory = true;

      const latestFile = [...files].sort((a, b) => b.mtimeMs - a.mtimeMs)[0];
      const primaryDeliverable = pickPrimaryDeliverable(files);
      const hasSelfCheck = files.some((f) => f.name.toLowerCase() === 'self-check.md');
      const benchMeta = wynikiInfo.byAgentId.get(agent.id);

      let summary = benchMeta?.highlight || `Przygotowano wynik: ${primaryDeliverable.name}`;
      if (!benchMeta?.highlight && hasSelfCheck) {
        const scText = await readTextSafe(path.join(agentOutDir, 'SELF-CHECK.md'));
        if (scText) {
          const firstHeading = scText.split('\n').find((l) => l.trim().startsWith('#'));
          if (firstHeading) summary = firstHeading.replace(/^#+\s*/, '').trim();
        }
      }

      const readableLabel = await extractReadableTitle(
        path.join(agentOutDir, primaryDeliverable.name),
        primaryDeliverable.name
      );

      tasks.push({
        id: `${taskCode}-${agent.id}`,
        taskGroup: taskCode,
        title: `${taskCode}: ${readableLabel}`,
        summary,
        agentId: agent.id,
        agentName: agent.name,
        status: 'done',
        verified: Boolean(hasSelfCheck || receipt?.ok),
        score: benchMeta?.score ?? null,
        timestamp: latestFile.mtimeIso,
        source: `output/${taskFolderName}/${sub.name}/`,
        artifact: {
          name: primaryDeliverable.name,
          relPath: primaryDeliverable.relPath,
          ext: primaryDeliverable.ext
        },
        allArtifacts: files.map((f) => ({ name: f.name, relPath: f.relPath, ext: f.ext }))
      });
    }

    // Jeśli istnieje zbiorcze podsumowanie / infografika w głównym folderze zadania, przypisz koordynację do lidera (primary)
    const rootFiles = [];
    for (const f of subEntries) {
      if (!f.isFile()) continue;
      const st = await statSafe(path.join(fullTaskDir, f.name));
      if (!st) continue;
      rootFiles.push({
        name: f.name,
        relPath: `output/${taskFolderName}/${f.name}`,
        size: st.size,
        mtimeMs: st.mtimeMs,
        mtimeIso: st.mtime.toISOString(),
        ext: path.extname(f.name).toLowerCase()
      });
    }

    if (rootFiles.length > 0 && primaryAgent) {
      hasTaskHistory = true;
      const latestRoot = [...rootFiles].sort((a, b) => b.mtimeMs - a.mtimeMs)[0];
      const primaryDeliverable = pickPrimaryDeliverable(rootFiles);
      const checkedTs = receipt?.checked || wynikiStat?.mtime.toISOString() || latestRoot.mtimeIso;
      tasks.push({
        id: `${taskCode}-${primaryAgent.id}`,
        taskGroup: taskCode,
        title: `${taskCode}: odbiór i podsumowanie zespołu`,
        summary: foundSubAgentOutputs > 0
          ? `Odebrano i oceniono prace ${foundSubAgentOutputs} specjalistów, przygotowano podsumowanie i infografikę.`
          : `Zakończono zadanie ${taskCode} (${primaryDeliverable.name}).`,
        agentId: primaryAgent.id,
        agentName: primaryAgent.name,
        status: 'done',
        verified: Boolean(receipt?.ok || wynikiStat),
        score: null,
        timestamp: checkedTs,
        source: `output/${taskFolderName}/WYNIKI.md`,
        artifact: {
          name: primaryDeliverable.name,
          relPath: primaryDeliverable.relPath,
          ext: primaryDeliverable.ext
        },
        allArtifacts: rootFiles.map((f) => ({ name: f.name, relPath: f.relPath, ext: f.ext }))
      });
    }
  }

  // 2. Uzupełnij z TASKS.md zadania, które nie miały własnego folderu w output/ (np. TEAM-03, SZTAB-01)
  const { rows: tableRows, fileMtime: tasksMtime } = await parseTasksTable(companyDir, agents);
  if (tableRows.length > 0) {
    hasTaskHistory = true;
    for (const row of tableRows) {
      const codeUp = row.id.toUpperCase();
      if (coveredTaskIds.has(codeUp)) continue;

      const owner = row.agent || primaryAgent;
      if (!owner) continue;

      // Poszukaj konkretnego pliku dowodowego wspomnianego w wierszu
      let artifact = null;
      let ts = tasksMtime || new Date().toISOString();
      const backticks = [...row.evidence.matchAll(/`([^`]+)`/g)].map((m) => m[1]);
      for (const candidate of backticks) {
        if (candidate.includes('*')) continue;
        const abs = path.join(companyDir, candidate);
        const st = await statSafe(abs);
        if (st && st.isFile()) {
          artifact = {
            name: path.basename(candidate),
            relPath: candidate.replace(/\\/g, '/'),
            ext: path.extname(candidate).toLowerCase()
          };
          ts = st.mtime.toISOString();
          break;
        }
      }

      const cleanEvidence = row.evidence.replace(/`/g, '');
      tasks.push({
        id: row.id,
        taskGroup: row.id,
        title: `${row.id}: ${row.goal || (row.id === 'TEAM-03' ? 'karty i struktura zespołu' : row.id === 'SZTAB-01' ? 'uruchomienie wspólnego kanału Sztab' : cleanEvidence)}`,
        summary: [row.due && `Termin: ${row.due}`, row.acceptance && `Odbiór: ${row.acceptance}`, cleanEvidence && `Dowód: ${cleanEvidence}`]
          .filter(Boolean).join(' · ') || 'Brak dowodu',
        agentId: owner.id,
        agentName: owner.name,
        status: classifyStatus(row.status),
        verified: classifyStatus(row.status) === 'done' && Boolean(cleanEvidence),
        score: null,
        timestamp: ts,
        source: 'TASKS.md',
        artifact,
        allArtifacts: artifact ? [artifact] : []
      });
    }
  }

  // Sortuj malejąco po czasie
  tasks.sort((a, b) => new Date(b.timestamp).getTime() - new Date(a.timestamp).getTime());

  return { tasks, hasTaskHistory };
}

async function readLiveSignal(companyDir) {
  // Status „pracuje teraz” wyłącznie przy aktualnym sygnale z systemu (maks. 5 minut wstecz)
  const signalPath = path.join(companyDir, 'runtime', 'live-status.json');
  const signal = await readJsonSafe(signalPath);
  if (!signal || !signal.updatedAt || !Array.isArray(signal.activeAgents)) {
    return new Map();
  }
  const updatedMs = new Date(signal.updatedAt).getTime();
  if (!Number.isFinite(updatedMs) || Date.now() - updatedMs > 5 * 60 * 1000) {
    return new Map();
  }
  const map = new Map();
  for (const item of signal.activeAgents) {
    if (typeof item === 'string') {
      map.set(item.toLowerCase(), { task: 'Praca w toku' });
    } else if (item && item.id) {
      map.set(String(item.id).toLowerCase(), { task: item.task || 'Praca w toku' });
    }
  }
  return map;
}

async function discoverExtraWorkspaceSkills(companyDir, registryEntries) {
  // Opcjonalnie sprawdź workspace-skills przypisane agentom (tylko nazwy skilli, żadnych prywatnych treści)
  const agentsRoot = path.resolve(companyDir, '..', '..', 'Agents');
  const byId = new Map();
  if (!Array.isArray(registryEntries)) return byId;

  for (const entry of registryEntries) {
    if (!entry?.id || !entry?.nativeId) continue;
    const amPath = path.join(agentsRoot, entry.nativeId, 'AGENTS.md');
    const txt = await readTextSafe(amPath);
    if (!txt) continue;
    const matches = [...txt.matchAll(/workspace-[a-z0-9-]+/g)]
      .map((m) => m[0])
      .filter((s) => s !== 'workspace-skills' && s !== 'workspace-path');
    byId.set(entry.id.toLowerCase(), [...new Set(matches)]);
  }
  return byId;
}

export async function scanWorkspace(companyDir) {
  const [teamJson, registryJson, teamMd, routePy, workflowsMd, avatars, liveSignal] = await Promise.all([
    readJsonSafe(path.join(companyDir, 'team.json')),
    readJsonSafe(path.join(companyDir, 'registry.json')),
    readTextSafe(path.join(companyDir, 'TEAM.md')),
    readTextSafe(path.join(companyDir, 'tools', 'team_route.py')).then((v) => v || readTextSafe(path.join(companyDir, 'route.py'))),
    readTextSafe(path.join(companyDir, 'WORKFLOWS.md')),
    discoverAvatars(companyDir),
    readLiveSignal(companyDir)
  ]);

  const teamInfo = parseTeamMarkdown(teamMd);
  const routeKeywords = parseRouteKeywords(routePy);

  // Zbierz definicje agentów zarówno z team.json jak i z katalogu agents/*.md
  const agentFiles = (await readdirSafe(path.join(companyDir, 'agents')))
    .filter((d) => d.isFile() && d.name.toLowerCase().endsWith('.md'))
    .sort((a, b) => a.name.localeCompare(b.name));

  const registryById = new Map();
  if (Array.isArray(registryJson?.agents)) {
    for (const r of registryJson.agents) {
      if (r?.id) registryById.set(r.id.toLowerCase(), r);
    }
  }

  const extraSkillsById = await discoverExtraWorkspaceSkills(companyDir, registryJson?.agents);

  const rawAgentsMap = new Map();

  // 1. Wpisy z team.json (zachowujemy ich kolejność jako główną)
  if (Array.isArray(teamJson?.agents)) {
    for (const item of teamJson.agents) {
      if (!item?.id) continue;
      rawAgentsMap.set(item.id.toLowerCase(), { ...item, sourceFile: 'team.json' });
    }
  }

  // 2. Pliki agents/*.md — uzupełniają wpisy z team.json ORAZ odkrywają zupełnie nowych agentów!
  for (const file of agentFiles) {
    const fileId = path.parse(file.name).name.toLowerCase();
    const mdText = await readTextSafe(path.join(companyDir, 'agents', file.name));
    const parsed = parseAgentMarkdown(mdText, fileId);
    const existing = rawAgentsMap.get(fileId) || { id: fileId };

    rawAgentsMap.set(fileId, {
      ...existing,
      id: fileId,
      name: parsed.name || existing.name || fileId,
      formerName: parsed.formerName || existing.formerName || '',
      code: (parsed.code || existing.code || fileId).toUpperCase(),
      emoji: parsed.emoji || '',
      title: parsed.title || existing.title || '',
      mission: parsed.mission || existing.mission || '',
      character: parsed.character || '',
      recommendedSkills: Array.isArray(existing.recommendedSkills) ? existing.recommendedSkills : parsed.cardSkills,
      comeWith: parsed.comeWith || '',
      deliverables: parsed.deliverables || '',
      wontDo: parsed.wontDo || '',
      model: parsed.model || existing.model || '',
      playbook: parsed.playbook || (existing.skill ? `skills/${existing.skill}/SKILL.md` : ''),
      skill: existing.skill || (parsed.playbook ? parsed.playbook.split('/')[1] || '' : ''),
      scope: existing.scope || '',
      providerPreference: existing.providerPreference || '',
      instructions: parsed.instructions || [],
      cardRelPath: `agents/${file.name}`
    });
  }

  // Wczytaj opisy ról z skills/<skill>/SKILL.md
  const skillCache = new Map();
  async function getSkillDescription(skillSlug) {
    if (!skillSlug) return '';
    if (skillCache.has(skillSlug)) return skillCache.get(skillSlug);
    const txt = await readTextSafe(path.join(companyDir, 'skills', skillSlug, 'SKILL.md'));
    if (!txt) {
      skillCache.set(skillSlug, '');
      return '';
    }
    const m = txt.match(/^description:\s*(.+)$/m);
    const desc = m ? m[1].replace(/^["']|["']$/g, '').trim() : '';
    skillCache.set(skillSlug, desc);
    return desc;
  }

  const agents = [];
  const agentsByCode = new Map();

  for (const raw of rawAgentsMap.values()) {
    const reg = registryById.get(raw.id);
    const avatar = matchAvatar(raw, avatars);
    const palette = getPaletteForKey(raw.id);
    const nameSlug = slugify(raw.name);
    const warningNote = teamInfo.warningsByName.get(nameSlug) || '';
    const tableExtra = teamInfo.tableByName.get(nameSlug);

    const status = formatStatusPl(reg?.status, warningNote);
    const liveInfo = liveSignal.get(raw.id) || liveSignal.get(raw.code.toLowerCase()) || null;

    // Umiejętności: główny skill + workspace-skills + wyodrębnione tagi z tytułu/roli
    const rawSkillSlugs = [];
    if (raw.skill) rawSkillSlugs.push(raw.skill);
    const recommended = Array.isArray(raw.recommendedSkills) ? raw.recommendedSkills : [];
    const wsSkills = [...new Set([...(extraSkillsById.get(raw.id) || []), ...recommended])];
    for (const ws of wsSkills) {
      if (!rawSkillSlugs.includes(ws)) rawSkillSlugs.push(ws);
    }

    const titleParts = raw.title
      .split(/[·,]/)
      .map((p) => p.trim())
      .filter((p) => p.length > 1);

    const skillBadges = [];
    const seenLabels = new Set();
    const pushBadge = (label) => {
      const clean = label.trim();
      if (!clean) return;
      const key = clean.toLowerCase();
      if (!seenLabels.has(key)) {
        seenLabels.add(key);
        skillBadges.push(clean);
      }
    };

    for (const s of rawSkillSlugs) {
      pushBadge(SKILL_LABELS[s] || s.replace(/^workspace-/, '').replace(/-/g, ' '));
    }
    for (const tp of titleParts.slice(1)) {
      pushBadge(tp.charAt(0).toUpperCase() + tp.slice(1));
    }

    // Słowa kluczowe do wyszukiwania (polskie synonimy + route.py + opisy)
    const kwSet = new Set();
    const addKw = (v) => {
      if (v) kwSet.add(String(v).toLowerCase());
    };
    addKw(raw.name);
    addKw(raw.formerName);
    addKw(raw.code);
    addKw(raw.title);
    addKw(raw.mission);
    addKw(raw.comeWith || tableExtra?.comeWith);
    addKw(raw.deliverables);
    for (const b of skillBadges) addKw(b);
    for (const rk of routeKeywords.get(raw.id) || []) addKw(rk);
    for (const syn of SEARCH_SYNONYMS[raw.skill] || []) addKw(syn);
    for (const syn of SEARCH_SYNONYMS[raw.scope] || []) addKw(syn);

    const skillDescription = await getSkillDescription(raw.skill);

    const roleHeadline = raw.title.includes('·') ? raw.title.split('·')[0].trim() : (raw.title || raw.code);
    const roleDetail = raw.title.includes('·') ? raw.title.split('·').slice(1).join('·').trim() : '';

    const agentObj = {
      id: raw.id,
      order: raw.order || null,
      name: raw.name,
      formerName: raw.formerName,
      aliases: Array.isArray(raw.aliases) ? raw.aliases : [],
      code: raw.code,
      emoji: raw.emoji,
      role: roleHeadline,
      roleDetail,
      fullTitle: raw.title,
      mission: raw.mission || tableExtra?.summary || 'Specjalista w zespole.',
      character: raw.character || '',
      character: raw.character || '',
      comeWith: raw.comeWith || tableExtra?.comeWith || '',
      deliverables: raw.deliverables || '',
      wontDo: raw.wontDo || '',
      avatar,
      monogram: getInitials(raw.name),
      palette,
      status,
      isWorkingNow: Boolean(liveInfo),
      workingTask: liveInfo?.task || null,
      skills: skillBadges.slice(0, 8),
      searchText: stripDiacritics([...kwSet].join(' ')),
      handoffsOut: [],
      handoffsIn: [],
      // Dane techniczne trafiają tylko do rozwijanych szczegółów (bez nativeId ani haseł)
      tech: {
        model: raw.model || reg?.model || 'Nie podano',
        provider: raw.providerPreference || reg?.provider || 'Nie podano',
        playbook: raw.playbook || 'Brak',
        playbookSummary: skillDescription || '',
        cardPath: raw.cardRelPath || 'team.json',
        workspaceSkills: wsSkills
      }
    };

    agents.push(agentObj);
    agentsByCode.set(agentObj.code.toUpperCase(), agentObj);
    agentsByCode.set(agentObj.id.toUpperCase(), agentObj);
  }

  // Zbuduj relacje przekazywania pracy (WORKFLOWS.md + reguły raportowania z kart)
  const workflowEdges = parseWorkflows(workflowsMd, agentsByCode);
  const agentsById = new Map(agents.map((a) => [a.id, a]));
  const primaryId = (teamJson?.primary || 'jarvis').toLowerCase();
  const primaryAgent = agentsById.get(primaryId);
  const qaAgent = agentsById.get('sentinel');

  const edgeDedup = new Set();
  const addHandoff = (fromId, toId, trigger, artifact) => {
    if (!fromId || !toId || fromId === toId) return;
    const from = agentsById.get(fromId);
    const to = agentsById.get(toId);
    if (!from || !to) return;
    const key = `${fromId}->${toId}:${trigger}`;
    if (edgeDedup.has(key)) return;
    edgeDedup.add(key);
    from.handoffsOut.push({
      agentId: to.id,
      agentName: to.name,
      agentRole: to.role,
      trigger,
      what: artifact
    });
    to.handoffsIn.push({
      agentId: from.id,
      agentName: from.name,
      agentRole: from.role,
      trigger,
      what: artifact
    });
  };

  for (const e of workflowEdges) {
    addHandoff(e.fromId, e.toId, e.trigger, e.artifact);
  }

  // Dodaj ogólny obieg zespołu (specjaliści raportują wyniki do szefa; szef kieruje gotowe prace do QA)
  if (primaryAgent) {
    for (const a of agents) {
      if (a.id === primaryAgent.id) continue;
      const alreadyToPrimary = a.handoffsOut.some((h) => h.agentId === primaryAgent.id);
      if (!alreadyToPrimary) {
        addHandoff(a.id, primaryAgent.id, 'Zakończenie zadania', 'Wynik zadania, dowód weryfikacji i kolejny krok');
      }
      if (qaAgent && a.id !== qaAgent.id && !a.handoffsOut.some((h) => h.agentId === qaAgent.id)) {
        addHandoff(a.id, qaAgent.id, 'Kontrola przed oddaniem', 'Gotowy materiał do weryfikacji faktów i bezpieczeństwa');
      }
    }
    if (qaAgent) {
      addHandoff(primaryAgent.id, qaAgent.id, 'Odbiór prac zespołu', 'Zebrane wyniki specjalistów przed przekazaniem właścicielowi');
    }
  }

  // Odkryj zadania i wyniki
  const { tasks, hasTaskHistory } = await discoverTasksAndOutputs(companyDir, agents, primaryId);

  // Przypisz ostatnią udokumentowaną czynność każdemu agentowi
  for (const a of agents) {
    const agentTasks = tasks.filter((t) => t.agentId === a.id);
    a.lastActivity = agentTasks[0]
      ? {
          id: agentTasks[0].id,
          title: agentTasks[0].title,
          summary: agentTasks[0].summary,
          timestamp: agentTasks[0].timestamp,
          status: agentTasks[0].status,
          artifact: agentTasks[0].artifact
        }
      : null;
    a.totalTasks = agentTasks.length;
  }

  // Określ referencyjne „teraz” (czas serwera)
  const nowIso = new Date().toISOString();

  // Zestawienie źródeł użytych przy tym skanowaniu (bez ścieżek absolutnych)
  const sources = [];
  if (teamJson) sources.push('team.json');
  if (agentFiles.length) sources.push(`agents/*.md (${agentFiles.length})`);
  if (teamMd) sources.push('TEAM.md');
  if (registryJson) sources.push('registry.json');
  const matchedAvatarCount = agents.filter((a) => a.avatar).length;
  if (matchedAvatarCount > 0 || avatars.fullFiles.length || avatars.thumbFiles.length) {
    sources.push(`avatars/ (${matchedAvatarCount}/${agents.length} portretów)`);
  }
  if (workflowsMd) sources.push('WORKFLOWS.md');
  if (routePy) sources.push('route.py');
  if (hasTaskHistory) sources.push('TASKS.md, output/, evidence/');

  return {
    generatedAt: nowIso,
    team: {
      name: teamInfo.teamName,
      subtitle: teamInfo.teamSubtitle || 'Zespół specjalistów AI gotowych do przydzielania zadań.',
      primaryAgentId: primaryId,
      totalAgents: agents.length
    },
    hasTaskHistory,
    hasLiveSignal: liveSignal.size > 0,
    sources,
    agents,
    tasks
  };
}
