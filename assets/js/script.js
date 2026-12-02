/* inline block extracted from BP_clean-2.html */
(function(){
const DATA_VER = 'bp_dv_3'; // bump this string whenever you publish major content updates
if(!localStorage.getItem(DATA_VER)){
['bp_guide_done','bp_complete'].forEach(k=>localStorage.removeItem(k));
localStorage.setItem(DATA_VER,'1');
}
})();
const CHAPTERS = {};
for (let c = 6; c <= 10; c++) CHAPTERS[c] = { science:[], math:[], social:[] };
CHAPTERS[6].science = [
"Chapter 1: The Wonderful World of Science",
"Chapter 2: Diversity in the Living World",
"Chapter 3: Mindful Eating: A Path to a Healthy Body",
"Chapter 4: Exploring Magnets",
"Chapter 5: Measurement of Length and Motion",
"Chapter 6: Materials Around Us",
"Chapter 7: Temperature and its Measurement",
"Chapter 8: A Journey through States of Water",
"Chapter 9: Methods of Separation in Everyday Life",
"Chapter 10: Living Creatures: Exploring their Characteristics",
"Chapter 11: Nature's Treasures",
"Chapter 12: Beyond Earth"
];
CHAPTERS[6].math = [
"Chapter 1: Patterns in Mathematics",
"Chapter 2: Lines and Angles",
"Chapter 3: Number Play",
"Chapter 4: Data Handling and Presentation",
"Chapter 5: Prime Time",
"Chapter 6: Perimeter and Area",
"Chapter 7: Fractions",
"Chapter 8: Playing with Constructions",
"Chapter 9: Symmetry",
"Chapter 10: The Other Side of Zero"
];
CHAPTERS[6].social = [
"Chapter 1: Locating Places on the Earth",
"Chapter 2: Oceans and Continents",
"Chapter 3: Landforms and Life",
"Chapter 4: Timeline and Sources of History",
"Chapter 5: India, That Is Bharat",
"Chapter 6: The Beginnings of Indian Civilisation",
"Chapter 7: India's Cultural Roots",
"Chapter 8: Unity in Diversity, or 'Many in the One'",
"Chapter 9: Family and Community",
"Chapter 10: Grassroots Democracy — Part 1: Governance",
"Chapter 11: Grassroots Democracy — Part 2: Local Government in Rural Areas",
"Chapter 12: Grassroots Democracy — Part 3: Local Government in Urban Areas",
"Chapter 13: The Value of Work",
"Chapter 14: Economic Activities Around Us"
];
CHAPTERS[7].science = [
"Chapter 1: The Ever-Evolving World of Science",
"Chapter 2: Exploring Substances: Acidic, Basic, and Neutral",
"Chapter 3: Electricity: Circuits and their Components",
"Chapter 4: The World of Metals and Non-metals",
"Chapter 5: Changes Around Us: Physical and Chemical",
"Chapter 6: Adolescence: A Stage of Growth and Change",
"Chapter 7: Heat Transfer in Nature",
"Chapter 8: Measurement of Time and Motion",
"Chapter 9: Life Processes in Animals",
"Chapter 10: Life Processes in Plants",
"Chapter 11: Light: Shadows and Reflections",
"Chapter 12: Earth, Moon, and the Sun"
];
CHAPTERS[7].math = [
"Chapter 1: Large Numbers Around Us",
"Chapter 2: Arithmetic Expressions",
"Chapter 3: A Peek Beyond the Point",
"Chapter 4: Expressions using Letter-Numbers",
"Chapter 5: Parallel and Intersecting Lines",
"Chapter 6: Number Play",
"Chapter 7: A Tale of Three Intersecting Lines",
"Chapter 8: Working with Fractions",
"Chapter 9: Geometric Twins",
"Chapter 10: Operations with Integers",
"Chapter 11: Finding Common Ground",
"Chapter 12: Another Peek Beyond the Point",
"Chapter 13: Connecting the Dots",
"Chapter 14: Constructions and Tilings",
"Chapter 15: Finding the Unknown"
];
CHAPTERS[7].social = [
"Chapter 1: Geographical Diversity of India",
"Chapter 2: Understanding the Weather",
"Chapter 3: Climates of India",
"Chapter 4: New Beginnings: Cities and States",
"Chapter 5: The Rise of Empires",
"Chapter 6: The Age of Reorganisation",
"Chapter 7: The Gupta Era: An Age of Tireless Creativity",
"Chapter 8: How the Land Becomes Sacred",
"Chapter 9: From the Rulers to the Ruled: Types of Governments",
"Chapter 10: The Constitution of India",
"Chapter 11: From Barter to Money",
"Chapter 12: Understanding Market",
"Chapter 13: The Story of Indian Farming",
"Chapter 14: India and Her Neighbours",
"Chapter 15: Empires and Kingdoms: 6th to 10th Centuries",
"Chapter 16: Turning Tides: 11th and 12th Centuries",
"Chapter 17: India, a Home to Many",
"Chapter 18: The State, the Government, and You",
"Chapter 19: Infrastructure: Engine of India's Development",
"Chapter 20: Banks and the Magic of Finance"
];
CHAPTERS[8].science = [
"Chapter 1: Exploring the Investigative World of Science",
"Chapter 2: The Invisible Living World: Beyond Our Naked Eye",
"Chapter 3: Health: The Ultimate Treasure",
"Chapter 4: Electricity: Magnetic and Heating Effects",
"Chapter 5: Exploring Forces",
"Chapter 6: Pressure, Winds, Storms, and Cyclones",
"Chapter 7: Particulate Nature of Matter",
"Chapter 8: Nature of Matter: Elements, Compounds, and Mixtures",
"Chapter 9: The Amazing World of Solutes, Solvents, and Solutions",
"Chapter 10: Light: Mirrors and Lenses",
"Chapter 11: Keeping Time with the Skies",
"Chapter 12: How Nature Works in Harmony",
"Chapter 13: Our Home: Earth, a Unique Life Sustaining Planet"
];
CHAPTERS[8].math = [
"Chapter 1: A Square and A Cube",
"Chapter 2: Power Play",
"Chapter 3: A Story of Numbers",
"Chapter 4: Quadrilaterals",
"Chapter 5: Number Play",
"Chapter 6: We Distribute, Yet Things Multiply",
"Chapter 7: Area",
"Chapter 8: Fractions in Disguise",
"Chapter 9: Proportional Reasoning-1",
"Chapter 10: The Baudhayana-Pythagoras Theorem",
"Chapter 11: Proportional Reasoning-2",
"Chapter 12: Exploring Some Geometric Themes",
"Chapter 13: Tales by Dots and Lines",
"Chapter 14: Algebra Play"
];
CHAPTERS[8].social = [
"Chapter 1: Natural Resources and Their Use",
"Chapter 2: Reshaping India's Political Map",
"Chapter 3: The Rise of the Marathas",
"Chapter 4: The Colonial Era in India",
"Chapter 5: Universal Franchise and India's Electoral System",
"Chapter 6: The Parliamentary System: Legislature and Executive",
"Chapter 7: Factors of Production"
];
CHAPTERS[9].science = [
"Chapter 1: Exploration: Entering the World of Secondary Science",
"Chapter 2: Cell: The Building Block of Life",
"Chapter 3: Tissues in Action",
"Chapter 4: Describing Motion Around Us",
"Chapter 5: Exploring Mixtures and their Separation",
"Chapter 6: How Forces Affect Motion",
"Chapter 7: Work, Energy, and Simple Machines",
"Chapter 8: Journey Inside the Atom",
"Chapter 9: Atomic Foundations of Matter",
"Chapter 10: Sound Waves: Characteristics and Applications",
"Chapter 11: Reproduction: How Life Continues",
"Chapter 12: Patterns in Life: Diversity and Classification",
"Chapter 13: Earth as a System: Energy, Matter, and Life"
];
CHAPTERS[9].math = [
"Chapter 1: Orienting Yourself: The Use of Coordinates",
"Chapter 2: Introduction to Linear Polynomials",
"Chapter 3: The World of Numbers",
"Chapter 4: Exploring Algebraic Identities",
"Chapter 5: I'm Up and Down, and Round and Round",
"Chapter 6: Measuring Space: Perimeter and Area",
"Chapter 7: The Mathematics of Maybe: Introduction to Probability",
"Chapter 8: Predicting What Comes Next: Exploring Sequences and Progressions"
];
CHAPTERS[9].social = [
"Chapter 1: The French Revolution",
"Chapter 2: Socialism in Europe and the Russian Revolution",
"Chapter 3: Nazism and the Rise of Hitler",
"Chapter 4: Forest Society and Colonialism",
"Chapter 5: Pastoralists in the Modern World",
"Chapter 6: Peasants and Farmers",
"Chapter 7: History and Sport: The Story of Cricket",
"Chapter 8: Clothing: A Social History",
"Chapter 9: India — Size and Location",
"Chapter 10: Physical Features of India",
"Chapter 11: Drainage",
"Chapter 12: Climate",
"Chapter 13: Natural Vegetation and Wildlife",
"Chapter 14: Population",
"Chapter 15: What is Democracy? Why Democracy?",
"Chapter 16: Constitutional Design",
"Chapter 17: Electoral Politics",
"Chapter 18: Working of Institutions",
"Chapter 19: Democratic Rights",
"Chapter 20: The Story of Village Palampur",
"Chapter 21: People as Resource",
"Chapter 22: Poverty as a Challenge",
"Chapter 23: Food Security in India"
];
CHAPTERS[10].science = [
"Chapter 1: Chemical Reactions and Equations",
"Chapter 2: Acids, Bases and Salts",
"Chapter 3: Metals and Non-metals",
"Chapter 4: Carbon and its Compounds",
"Chapter 5: Life Processes",
"Chapter 6: Control and Coordination",
"Chapter 7: How do Organisms Reproduce?",
"Chapter 8: Heredity",
"Chapter 9: Light — Reflection and Refraction",
"Chapter 10: The Human Eye and the Colourful World",
"Chapter 11: Electricity",
"Chapter 12: Magnetic Effects of Electric Current",
"Chapter 13: Our Environment"
];
CHAPTERS[10].math = [
"Chapter 1: Real Numbers",
"Chapter 2: Polynomials",
"Chapter 3: Pair of Linear Equations in Two Variables",
"Chapter 4: Quadratic Equations",
"Chapter 5: Arithmetic Progressions",
"Chapter 6: Triangles",
"Chapter 7: Coordinate Geometry",
"Chapter 8: Introduction to Trigonometry",
"Chapter 9: Some Applications of Trigonometry",
"Chapter 10: Circles",
"Chapter 11: Areas Related to Circles",
"Chapter 12: Surface Areas and Volumes",
"Chapter 13: Statistics",
"Chapter 14: Probability"
];
CHAPTERS[10].social = [
"Chapter 1: The Rise of Nationalism in Europe",
"Chapter 2: Nationalism in India",
"Chapter 3: The Making of a Global World",
"Chapter 4: The Age of Industrialisation",
"Chapter 5: Print Culture and the Modern World",
"Chapter 6: Resources and Development",
"Chapter 7: Forest and Wildlife Resources",
"Chapter 8: Water Resources",
"Chapter 9: Agriculture",
"Chapter 10: Minerals and Energy Resources",
"Chapter 11: Manufacturing Industries",
"Chapter 12: Lifelines of the National Economy",
"Chapter 13: Power Sharing",
"Chapter 14: Federalism",
"Chapter 15: Gender, Religion and Caste",
"Chapter 16: Political Parties",
"Chapter 17: Outcomes of Democracy",
"Chapter 18: Development",
"Chapter 19: Sectors of the Indian Economy",
"Chapter 20: Money and Credit",
"Chapter 21: Globalisation and the Indian Economy",
"Chapter 22: Consumer Rights"
];
// ────────────────────────────────────────────────────────────────────────────
const SITE_ROOT = window.location.hostname.endsWith('github.io')
? '/bachelorpulsedata/'
: '/';
const BASE_URL = window.location.protocol === 'file:'
? './database/'
: `${SITE_ROOT}database/`;
const SUBJECT_CODE = { science:'sci', math:'math', social:'sst' };
const SUBJECT_DIR = { science:'science', math:'mathematics', social:'social-science' };
const TYPE_MAP = {
mcq      : { suffix:'mcq', ext:'json' },
solution : { suffix:'sol', ext:'pdf'  },
shortnote: { suffix:'sn',  ext:'pdf'  },
mindmap  : { suffix:'mm',  ext:'webp' }
};
function buildURL(classNum, subject, chapterStr, type) {
const sub = SUBJECT_CODE[subject];
const subjectDir = SUBJECT_DIR[subject];
const t   = TYPE_MAP[type];
if(!sub || !subjectDir || !t) return null;
const chNum = String(chapterStr).match(/chapter\s*(\d+)/i)?.[1];
if(!chNum) return null;
const file = `${classNum}_${sub}_ch${chNum}_${t.suffix}.${t.ext}`.toLowerCase();
return `${BASE_URL}class-${classNum}/${subjectDir}/${file}`;
}
let selClass=null, selSubject=null, selChapter=null, selCount=null, selMode=null;
let selLearnType=null, urlViewerFrom=null;
let questions=[], userAnswers=[], currentIdx=0;
const subjectNames = { science:'Science 🔬', math:'Mathematics ➗', social:'Social Science 🌍' };
const LABELS = ['A','B','C','D'];
const ALL_KEY = '__ALL__';
function showScreen(id){
const screens=document.querySelectorAll('.screen');
const el=document.getElementById('s-'+id);
requestAnimationFrame(()=>{
screens.forEach(s=>{s.classList.remove('active');s.classList.remove('animated');});
el.classList.add('active');
requestAnimationFrame(()=>{
el.classList.add('animated');
window.scrollTo({top:0,behavior:'smooth'});
});
});
}
function updateBreadcrumb(){
const bc=document.getElementById('breadcrumb');
let p=['<span onclick="goHome()" style="cursor:pointer;color:var(--accent)">🏠 Home</span>'];
if(selClass)   p.push(`<span class="sep">›</span><span onclick="if(selSubject||selChapter){selSubject=null;selChapter=null;selCount=null;selMode=null;selLearnType=null;updateBreadcrumb();showScreen('subject');}" style="cursor:${selSubject?'pointer':'default'};${selSubject?'color:var(--accent)':''}">Class ${selClass}</span>`);
if(selSubject) p.push(`<span class="sep">›</span><span onclick="if(selChapter){selChapter=null;selCount=null;selMode=null;selLearnType=null;buildChapterScreen();updateBreadcrumb();showScreen('chapter');}" style="cursor:${selChapter?'pointer':'default'};${selChapter?'color:var(--accent)':''}">${subjectNames[selSubject]}</span>`);
if(selChapter) p.push(`<span class="sep">›</span><span>${selChapter===ALL_KEY?'All Chapters':selChapter}</span>`);
if(selMode){
const modeLabel = selMode==='mcq'?'MCQ':selMode==='solution'?'Solution':'Learn';
p.push(`<span class="sep">›</span><span>${modeLabel}</span>`);
}
if(selLearnType) p.push(`<span class="sep">›</span><span>${selLearnType==='shortnote'?'Short Note':'Mind Map'}</span>`);
if(selCount)   p.push(`<span class="sep">›</span><span>${selCount} MCQ</span>`);
bc.innerHTML=p.join(' ');
}
function selectClass(c){
selClass=c; selSubject=null; selChapter=null; selCount=null; selMode=null; selLearnType=null;
document.getElementById('subjectTitle').textContent=`📘 Class ${c} — Select Subject`;
updateBreadcrumb(); showScreen('subject');
}
function selectSubject(s){
selSubject=s; selChapter=null; selCount=null; selMode=null; selLearnType=null;
buildChapterScreen(); updateBreadcrumb(); showScreen('chapter');
}
function buildChapterScreen(){
const chapterList = CHAPTERS[selClass][selSubject];
document.getElementById('chapterTitle').textContent =
`📑 Class ${selClass} ${subjectNames[selSubject]} — Select Chapter`;
const subjectLabel = subjectNames[selSubject].replace(/[🔬➗🌍]/g,'').trim();
document.getElementById('pabSubText').textContent =
`Attempt every MCQ from all ${chapterList.length} chapters of ${subjectLabel} in one go!`;
const grid = document.getElementById('chapterGrid');
grid.innerHTML = '';
if(chapterList.length === 0){
grid.innerHTML = `<div class="empty-quiz"><div class="big">🚧</div>
<p>No chapters found for <strong>Class ${selClass} ${subjectNames[selSubject]}</strong>.</p></div>`;
return;
}
chapterList.forEach((ch, i) => {
const card = document.createElement('div');
card.className = 'chapter-card';
card.onclick = () => selectChapter(ch);
const numEl = document.createElement('div');
numEl.className = 'ch-num';
numEl.textContent = i + 1;
const info = document.createElement('div');
info.className = 'ch-info';
const displayName = ch.replace(/^Chapter\s*\d+:\s*/i, '');
info.innerHTML = `<div class="ch-name">${displayName}</div>
<div class="ch-count">${ch}</div>`;
card.appendChild(numEl);
card.appendChild(info);
grid.appendChild(card);
});
}
function selectChapter(ch){
selChapter = ch; selCount = null; selMode = null; selLearnType = null;
const label = ch.replace(/^Chapter\s*\d+:\s*/i, '');
document.getElementById('modeTitle').textContent = `⚡ ${label} — What do you want to do?`;
updateBreadcrumb(); showScreen('mode');
}
function practiceAllSubject(){
selChapter = ALL_KEY;
selMode    = 'mcq';
selCount   = null;
updateBreadcrumb();
const chapterList  = CHAPTERS[selClass][selSubject];
const subjectLabel = subjectNames[selSubject].replace(/[🔬➗🌍]/g,'').trim();
const urlsToFetch = chapterList
.map(ch => ({ ch, url: buildURL(selClass, selSubject, ch, 'mcq') }))
.filter(x => x.url);
const qs = document.getElementById('quizScreen');
if(urlsToFetch.length === 0){
qs.innerHTML = `<div class="coming-soon">
<div style="font-size:4rem;margin-bottom:16px">🚀</div>
<h2 style="font-size:1.6rem">Coming Soon!</h2>
<p style="color:var(--muted);margin-top:10px;font-size:.9rem">
MCQ files not available yet for <strong>${subjectLabel}</strong>.
</p>
<br>
<button class="qbtn qbtn-sec" onclick="goBack('chapter')" style="margin:auto;display:flex">← Go Back</button>
</div>`;
showScreen('quiz');
return;
}
qs.innerHTML = LOADING_HTML;
showScreen('quiz');
Promise.all(
urlsToFetch.map(({ ch, url }) => {
const chTag = ch.replace(/^Chapter\s*\d+:\s*/i,'');
const cached = mcqCacheGet(url);
if(cached) return Promise.resolve(cached.map(q => ({...q, _chapter:chTag, _sourceFile:url.split('/').pop()})));
return fetch(url)
.then(r => r.ok ? r.json() : [])
.then(data => {
const rawList = extractMCQArray(data);
if(!rawList.length) return [];
const norm = normalizeMCQ(rawList, url);
mcqCacheSet(url, norm);
return norm.map(q => ({...q, _chapter:chTag, _sourceFile:url.split('/').pop()}));
})
.catch(() => []);
})
).then(allArrays => {
const merged = selectQuizQuestions(allArrays.flat(), 0);
if(merged.length === 0){
qs.innerHTML = `<div class="url-error">
<div class="big">⚠️</div>
<p>Could not load questions. Check your network and try again.</p>
<br>
<button class="qbtn qbtn-sec" onclick="goBack('chapter')" style="margin:auto;display:flex;">← Go Back</button>
</div>`;
return;
}
selCount = merged.length;
startPollMode(merged);
});
}
function selectMode(mode){
selMode = mode;
updateBreadcrumb();
if(mode === 'mcq'){
const label = selChapter.replace(/^Chapter\s*\d+:\s*/i, '');
document.getElementById('countTitle').textContent = `🎯 ${label} — How Many Questions?`;
showScreen('count');
} else if(mode === 'solution'){
fetchChapterContent('solution');
} else if(mode === 'learn'){
const label = selChapter.replace(/^Chapter\s*\d+:\s*/i, '');
document.getElementById('learnTitle').textContent = `📖 ${label} — Choose Learning Style`;
showScreen('learn');
}
}
function selectLearn(type){
selLearnType = type;
updateBreadcrumb();
fetchChapterContent(type);
}
function selectCount(n){
selCount = n;
updateBreadcrumb();
fetchChapterContent('mcq');
}
function fetchChapterContent(type){
const chapterLabel = selChapter.replace(/^Chapter\s*\d+:\s*/i, '');
const url = buildURL(selClass, selSubject, selChapter, type);
if(!url){ showComingSoon(type, chapterLabel); return; }
if(type === 'mcq'){
fetchMCQFromURL(url, selCount);
} else if(type === 'solution'){
openUrlViewer(url, '✅ Solutions', 'mode', chapterLabel);
} else if(type === 'shortnote'){
openUrlViewer(url, '📋 Short Notes', 'learn', chapterLabel);
} else if(type === 'mindmap'){
openUrlViewer(url, '🧠 Mind Map', 'learn', chapterLabel);
}
}
function showComingSoon(type, chapterLabel){
const html = `<div class="coming-soon">
<div class="big" style="font-size:5rem;margin-bottom:18px">🚀</div>
<h2 style="font-size:2rem;letter-spacing:.02em">Coming Soon</h2>
<p style="font-size:.95rem;margin-top:10px;color:var(--muted)">We're working hard to bring this to you!</p>
</div>`;
if(type === 'mcq'){
const qs = document.getElementById('quizScreen');
qs.innerHTML = html + `<div style="text-align:center;margin-top:8px"><button class="qbtn qbtn-sec" onclick="goBack('count')" style="margin:auto;display:inline-flex">← Go Back</button></div>`;
showScreen('quiz');
} else {
urlViewerFrom = (type === 'solution') ? 'mode' : 'learn';
document.getElementById('urlViewerContainer').innerHTML = html;
showScreen('urlviewer');
}
}
const LOADING_HTML = `<div class="bp-loading">
<div class="bp-loading-dots"><span></span><span></span><span></span></div>
<div class="bp-loading-text">Loading questions...</div>
<div class="bp-loading-sub">Just a moment! ⚡</div>
</div>`;
const _mcqMemCache = {};
function mcqCacheKey(url){ return btoa(url).replace(/=/g,''); }
function mcqCacheGet(url){
  return _mcqMemCache[mcqCacheKey(url)] || null;
}
function mcqCacheSet(url, data){
  _mcqMemCache[mcqCacheKey(url)] = data;
}
function formatBPText(raw){
const s = String(raw || '')
  .replace(/&/g,'&amp;')
  .replace(/</g,'&lt;')
  .replace(/>/g,'&gt;');
const formatted = s.replace(/\$([^$]+)\$/g, (_, expr) => {
  let m = expr
    .replace(/\\mathrm\{([^}]*)\}/g, '$1')
    .replace(/\\text\{([^}]*)\}/g, '$1')
    .replace(/\\frac\{([^}]*)\}\{([^}]*)\}/g, '($1)/($2)')
    .replace(/\\mu/g, 'μ')
    .replace(/\\times/g, '×')
    .replace(/\\rightarrow/g, '→')
    .replace(/\\pm/g, '±')
    .replace(/\\leq/g, '≤')
    .replace(/\\geq/g, '≥')
    .replace(/\\ /g, ' ')
    .replace(/\^\{([^}]*)\}/g, '<sup>$1</sup>')
    .replace(/\^([A-Za-z0-9\-+]+)/g, '<sup>$1</sup>')
    .replace(/_\{([^}]*)\}/g, '<sub>$1</sub>')
    .replace(/_([A-Za-z0-9]+)/g, '<sub>$1</sub>');
  return `<span class="bp-math">${m}</span>`;
});
return formatted.replace(/\n/g, '<br>');
}
function resolveMCQImage(imgPath, sourceUrl){
if(!imgPath) return '';
if(/^(https?:|\/|data:)/i.test(imgPath)) return imgPath;
if(/^database\//i.test(imgPath)){
  return (window.location.protocol === 'file:' ? './' : SITE_ROOT) + imgPath;
}
const dir = sourceUrl ? sourceUrl.slice(0, sourceUrl.lastIndexOf('/') + 1) : '';
return dir + imgPath;
}
function extractMCQArray(data){
if(Array.isArray(data)) return data;
if(data && Array.isArray(data.mcqs)) return data.mcqs;
return [];
}
function normalizeOptions(rawOpts){
if(Array.isArray(rawOpts)) return rawOpts;
if(rawOpts && typeof rawOpts === 'object'){
  const keys = ['A','B','C','D'].filter(k => rawOpts[k] !== undefined);
  if(keys.length) return keys.map(k => rawOpts[k]);
  return Object.values(rawOpts);
}
return [];
}
function resolveCorrectIndex(item, opts){
if(typeof item.a === 'number' && Number.isInteger(item.a) && item.a >= 0 && item.a < opts.length){
  return item.a;
}
const parseAns = (val) => {
  if(typeof val === 'number' && Number.isInteger(val) && val >= 0 && val < opts.length) return val;
  if(typeof val === 'string'){
    const t = val.trim();
    if(/^[A-Da-d]$/.test(t)){
      const idx = t.toUpperCase().charCodeAt(0) - 65;
      if(idx >= 0 && idx < opts.length) return idx;
    }
    if(/^\d+$/.test(t)){
      const idx = parseInt(t, 10);
      if(idx >= 0 && idx < opts.length) return idx;
    }
    const exactIdx = opts.indexOf(val);
    if(exactIdx !== -1) return exactIdx;
    const trimIdx = opts.findIndex(o => String(o).trim() === t);
    if(trimIdx !== -1) return trimIdx;
  }
  return -1;
};
let idx = parseAns(item.answer);
if(idx !== -1) return idx;
idx = parseAns(item.correct);
if(idx !== -1) return idx;
idx = parseAns(item.a);
if(idx !== -1) return idx;
return 0;
}
function normalizeMCQ(data, sourceUrl){
return extractMCQArray(data).map(item => {
const opts = normalizeOptions(item.options || item.o || []);
return {
id           : item.id || item.mcq_id || '',
question     : item.question || item.q || item.stem || '',
options      : opts,
correct      : resolveCorrectIndex(item, opts),
sol          : item.sol || item.solution || item.explanation || '',
img          : resolveMCQImage(item.img || (item.image && item.image.file) || '', sourceUrl),
alt          : item.alt || (item.image && item.image.alt_text) || 'Question diagram',
topic        : item.topic || item.topic_id || '',
sub_topic    : item.sub_topic || '',
type         : item.type || '',
difficulty   : item.difficulty || '',
skill        : item.skill || item.cognitive_skill || '',
hint         : item.hint || '',
hinglish     : item.hinglish || null,
case_group_id: item.case_group_id || item.caseGroupId || item.case_id || item.group_id || '',
ncert_p      : item.ncert_p || '',
ncert_url    : item.ncert_url || ''
};
});
}
let bpLang = (function(){ try { return localStorage.getItem('bp_lang') === 'hi' ? 'hi' : 'en'; } catch(_){ return 'en'; } })();
function getLocalizedQuestion(q){
  if(bpLang === 'hi' && q && q.hinglish){
    const h = q.hinglish;
    const opts = h.options
      ? ['A','B','C','D'].map((k, idx) => h.options[k] || (q.options && q.options[idx]) || '')
      : (q.options || []);
    return {
      question: h.stem || q.question || '',
      options : opts,
      sol     : h.explanation || q.sol || '',
      hint    : h.hint || q.hint || ''
    };
  }
  return {
    question: q.question || '',
    options : q.options || [],
    sol     : q.sol || '',
    hint    : q.hint || ''
  };
}
function toggleQuizLang(){
  bpLang = bpLang === 'hi' ? 'en' : 'hi';
  try { localStorage.setItem('bp_lang', bpLang); } catch(_){}
  const resScreen = document.getElementById('resultScreen');
  if(resScreen && resScreen.classList.contains('active')){
    if(typeof submitQuiz === 'function') submitQuiz();
    return;
  }
  if(document.getElementById('pollCard')){
    pollRender(pollIdx);
  } else if(document.getElementById('qText')){
    renderQ(typeof curQ !== 'undefined' ? curQ : 0);
  }
}
function fisherYatesShuffle(arr){
const a = arr.slice();
for(let i = a.length - 1; i > 0; i--){
  const j = Math.floor(Math.random() * (i + 1));
  const tmp = a[i]; a[i] = a[j]; a[j] = tmp;
}
return a;
}
function selectQuizQuestions(pool, count){
if(!Array.isArray(pool) || pool.length === 0) return [];
const targetCount = (count && count > 0) ? Math.min(count, pool.length) : pool.length;
const standalone = [];
const groupMap = new Map();
pool.forEach(q => {
  const rawCg = (q && q.case_group_id ? String(q.case_group_id) : '').trim();
  if(rawCg){
    const key = ((q._sourceFile || '') + '::' + rawCg);
    if(!groupMap.has(key)) groupMap.set(key, []);
    groupMap.get(key).push(q);
  } else {
    standalone.push(q);
  }
});
const shuffledStandalone = fisherYatesShuffle(standalone);
const shuffledGroups = fisherYatesShuffle(Array.from(groupMap.values()));
const blocks = [];
if(targetCount >= pool.length){
  shuffledGroups.forEach(g => blocks.push(g));
  shuffledStandalone.forEach(q => blocks.push([q]));
  return fisherYatesShuffle(blocks).flat();
}
let totalSelected = 0;
let standaloneIdx = 0;
const usedGroupIndices = new Set();
if(targetCount <= 15){
  // Cap to at most 1 case study (max 3 consecutive questions, never splitting mid-group)
  if(shuffledGroups.length > 0 && targetCount >= 3){
    const preferredIdx = shuffledGroups.findIndex(g => g.length <= 3);
    const chosenIdx = preferredIdx !== -1 ? preferredIdx : 0;
    const rawGroup = shuffledGroups[chosenIdx];
    const block = rawGroup.length > 3 ? rawGroup.slice(0, 3) : rawGroup.slice();
    if(block.length <= targetCount){
      blocks.push(block);
      totalSelected += block.length;
      usedGroupIndices.add(chosenIdx);
    }
  }
} else {
  const maxCaseQs = Math.max(3, Math.floor(targetCount * 0.25));
  let caseQsUsed = 0;
  for(let i = 0; i < shuffledGroups.length; i++){
    const g = shuffledGroups[i];
    const block = g.length > 4 ? g.slice(0, 4) : g.slice();
    if(caseQsUsed + block.length <= maxCaseQs && totalSelected + block.length <= targetCount){
      blocks.push(block);
      totalSelected += block.length;
      caseQsUsed += block.length;
      usedGroupIndices.add(i);
    }
  }
}
while(totalSelected < targetCount && standaloneIdx < shuffledStandalone.length){
  blocks.push([shuffledStandalone[standaloneIdx++]]);
  totalSelected++;
}
// Only if standalone questions are exhausted, fill remaining slots cleanly
for(let i = 0; i < shuffledGroups.length && totalSelected < targetCount; i++){
  if(usedGroupIndices.has(i)) continue;
  const g = shuffledGroups[i];
  const take = Math.min(g.length, targetCount - totalSelected);
  if(take > 0){
    blocks.push(g.slice(0, take));
    totalSelected += take;
  }
}
return fisherYatesShuffle(blocks).flat();
}
async function fetchMCQFromURL(url, count){
const qs = document.getElementById('quizScreen');
qs.innerHTML = LOADING_HTML;
showScreen('quiz');
const cached = mcqCacheGet(url);
if(cached){
const pool = selectQuizQuestions(cached, count);
startInlineQuiz(pool);
return;
}
try {
const res = await fetch(url);
if(res.status === 404){ showComingSoon('mcq', ''); return; }
if(!res.ok) throw new Error(`HTTP ${res.status}`);
const data = await res.json();
const rawList = extractMCQArray(data);
if(!rawList.length)
throw new Error('Empty or invalid JSON');
const normalized = normalizeMCQ(rawList, url).map(q => ({...q, _sourceFile:url.split('/').pop()}));
mcqCacheSet(url, normalized);
const pool = selectQuizQuestions(normalized, count);
startInlineQuiz(pool);
} catch(err) {
qs.innerHTML = `<div class="url-error">
<div class="big">⚠️</div>
<p>Could not load data. Please retry.<br>
<small style="color:var(--muted)">${err.message}</small></p>
<br>
<button class="qbtn qbtn-pri" onclick="fetchChapterContent('mcq')" style="margin:auto;display:flex">🔄 Retry</button>
<br>
<button class="qbtn qbtn-sec" onclick="goBack('count')" style="margin:auto;display:flex">← Go Back</button>
</div>`;
}
}
const GDRIVE_PLACEHOLDER = 'https://drive.google.com/uc?export=download&id=YOUR_FILE_ID_HERE';
function toGDriveViewUrl(url) {
if (!url) return url;
if (/drive\.google\.com\/uc\?export=view/.test(url)) return url;
if (/drive\.google\.com\/uc.*export=download/.test(url))
return url.replace('export=download', 'export=view');
const id = url.match(/\/d\/([a-zA-Z0-9_-]{15,})/)?.[1]
|| url.match(/[?&]id=([a-zA-Z0-9_-]{15,})/)?.[1];
if (id) return `https://drive.google.com/uc?export=view&id=${id}`;
return url;
}
function openUrlViewer(url, title, backTo, chapterLabel){
urlViewerFrom = backTo;
const container = document.getElementById('urlViewerContainer');
const isImage    = /\.(png|jpg|jpeg|gif|webp|svg)(\?.*)?$/i.test(url);
const isGDrive   = /drive\.google\.com/.test(url);
const isGHRaw    = /raw\.githubusercontent\.com/.test(url);
const isMindMap  = title.toLowerCase().includes('mind map') || isImage || isGDrive || isGHRaw;
const isSolution  = title.toLowerCase().includes('solution');
const isShortNote = title.toLowerCase().includes('short note');
let contentHtml = '';
const mmViewUrl     = isGHRaw ? url : toGDriveViewUrl(url);
const mmDownloadUrl = isGDrive ? mmViewUrl.replace('export=view', 'export=download') : url;
if(isMindMap){
contentHtml = `
<div class="mindmap-wrap" id="mindmapWrap">
<div class="mm-skeleton" id="mmSkeleton">
<span style="animation:spin 1s linear infinite;display:inline-block">⏳</span>
Loading Mind Map…
</div>
<div class="mm-img-error" id="mmImgError">
<span class="err-icon">🖼️</span>
<h3>Mind Map Could Not Load</h3>
<p>Check your internet connection or try again.</p>
</div>
<div id="mmScrollWrap"
style="display:none;overflow:auto;width:100%;height:80vh;
-webkit-overflow-scrolling:touch;border-radius:12px;
background:var(--bg);touch-action:pan-x pan-y pinch-zoom;
-ms-touch-action:pan-x pan-y pinch-zoom;">
<img id="mindmapImg"
src="${mmViewUrl}"
crossorigin="anonymous"
alt="${chapterLabel} Mind Map"
width="800" height="450"
style="display:block;width:100%;height:auto;cursor:zoom-in;
transition:width 0.3s ease;
image-rendering:high-quality;
image-rendering:-webkit-optimize-contrast;
-ms-interpolation-mode:nearest-neighbor;"
onload="(function(){
document.getElementById('mmSkeleton').style.display='none';
document.getElementById('mmImgError').style.display='none';
document.getElementById('mmScrollWrap').style.display='block';
var h=document.getElementById('mmZoomHint');
if(h) h.style.display='flex';
})()"
onerror="(function(){
document.getElementById('mmSkeleton').style.display='none';
document.getElementById('mmImgError').style.display='flex';
})()"
onclick="toggleMmZoom(this)"
oncontextmenu="return false;"
ondragstart="return false;"
</div>
</div>
<div class="mm-dual-action">
<button class="mm-action-btn mm-dl-btn" id="mmDlBtn"
onclick="downloadMindMapJpg('${mmViewUrl}', '${chapterLabel}')">
<span class="mm-btn-icon">📥</span>
<div class="mm-btn-text">
<div class="mm-btn-label">Save as JPG</div>
<div class="mm-btn-sub">Max quality · 100%</div>
</div>
</button>
</div>
`;
StrikeManager.updateStrike();
} else {
contentHtml = `<iframe class="url-content-frame" src="${url}"
title="${title} – ${chapterLabel}"
allow="fullscreen"
></iframe>`;
}
const headerRight = isMindMap
? `<span style="font-size:.75rem;color:var(--muted);padding:5px 12px;">🔍 Click image to zoom</span>`
: `<a class="url-viewer-open" href="${url}" target="_blank" rel="noopener">⬡ Open in New Tab</a>`;
let actionHub = '';
if(isSolution || isShortNote){
StrikeManager.updateStrike(); // 🔥 Student opened study content — credit activity
const downloadUrl = GDRIVE_PLACEHOLDER;
actionHub = `<div class="action-hub">
<a class="action-btn action-btn-download"
href="${downloadUrl}" target="_blank" rel="noopener">
⬇️ Download PDF
</a>`;
if(isShortNote){
actionHub += `<button class="action-btn action-btn-copy" id="copyNoteBtn"
onclick="copyShortNoteText('${url}')">
📋 Copy Text
</button>`;
}
actionHub += `</div>`;
}
const storageKey = `bp_done_${selClass}_${selSubject}_${encodeURIComponent(selChapter)}`;
const isDone = localStorage.getItem(storageKey) === '1';
const progressHtml = `
<div class="chapter-complete-wrap" id="chapterCompleteWrap">
<div class="chapter-complete-left">
<div class="complete-checkbox ${isDone ? 'done' : ''}" id="completeCheckbox"
onclick="toggleChapterDone('${storageKey}')">
${isDone ? '✅' : ''}
</div>
<div>
<div class="complete-text">Mark Chapter as Completed</div>
<div class="complete-sub">Your progress is saved on this device</div>
</div>
</div>
<div class="complete-badge ${isDone ? 'visible' : ''}" id="completeBadge">🏆 Done!</div>
</div>`;
container.innerHTML = `
<div class="url-viewer-wrap">
<div class="url-viewer-header">
<div class="url-viewer-title">${title} — ${chapterLabel}</div>
<div style="display:flex;align-items:center;gap:8px;">
${headerRight}
</div>
</div>
${contentHtml}
${actionHub}
</div>
${progressHtml}`;
const wrap = document.getElementById('mindmapWrap');
if(wrap) wrap.addEventListener('contextmenu', e => e.preventDefault());
showScreen('urlviewer');
}
function toggleMmZoom(img) {
const isZoomed = img.dataset.zoomed === '1';
if (!isZoomed) {
img.style.width  = '250%';
img.style.cursor = 'zoom-out';
img.dataset.zoomed = '1';
const hint = document.getElementById('mmZoomHint');
if (hint) hint.innerHTML = '🔍 Zoomed in &nbsp;·&nbsp; Tap again to zoom out &nbsp;·&nbsp; Scroll/drag to pan';
} else {
img.style.width  = '100%';
img.style.cursor = 'zoom-in';
img.dataset.zoomed = '0';
const hint = document.getElementById('mmZoomHint');
if (hint) hint.innerHTML = '🔍 Tap image to zoom in &nbsp;·&nbsp; Tap again to zoom out';
}
}
async function downloadMindMapJpg(url, chapterLabel) {
const btn = document.getElementById('mmDlBtn') || (event && event.currentTarget ? event.currentTarget : null);
const origLabel = btn ? btn.querySelector('.mm-btn-label') : null;
const origSub   = btn ? btn.querySelector('.mm-btn-sub')   : null;
if (origLabel) origLabel.textContent = 'Downloading…';
if (origSub)   origSub.textContent   = 'Please wait';
try {
const resp = await fetch(url, { mode: 'cors' });
if (!resp.ok) throw new Error('fetch failed');
const blob = await resp.blob();
let finalBlob = blob;
if (!blob.type.includes('jpeg')) {
finalBlob = await new Promise((res, rej) => {
const img = new Image();
const blobUrl = URL.createObjectURL(blob);
img.onload = () => {
const c = document.createElement('canvas');
c.width  = img.naturalWidth  || img.width;
c.height = img.naturalHeight || img.height;
const ctx = c.getContext('2d');
const isBright = document.getElementById('mmModeBright') &&
document.getElementById('mmModeBright').classList.contains('active');
ctx.fillStyle = isBright ? '#ffffff' : '#0f1724';
ctx.fillRect(0, 0, c.width, c.height);
ctx.drawImage(img, 0, 0);
URL.revokeObjectURL(blobUrl);
c.toBlob(b => b ? res(b) : rej(new Error('canvas failed')), 'image/jpeg', 1.0);
};
img.onerror = () => { URL.revokeObjectURL(blobUrl); rej(new Error('img load failed')); };
img.src = blobUrl;
});
}
const fileName = (chapterLabel || 'mindmap').replace(/[^a-z0-9]/gi, '_').toLowerCase() + '_mindmap.jpg';
const a = document.createElement('a');
a.href = URL.createObjectURL(finalBlob);
a.download = fileName;
document.body.appendChild(a);
a.click();
setTimeout(() => { URL.revokeObjectURL(a.href); document.body.removeChild(a); }, 2000);
if (origLabel) origLabel.textContent = 'Saved! ✓';
if (origSub)   origSub.textContent   = 'Check your downloads';
setTimeout(() => {
if (origLabel) origLabel.textContent = 'Save as JPG';
if (origSub)   origSub.textContent   = 'Max quality · 100%';
}, 3000);
} catch(err) {
if (origLabel) origLabel.textContent = 'Save as JPG';
if (origSub)   origSub.textContent   = 'Max quality · 100%';
window.open(url, '_blank', 'noopener');
}
}
(function () {
let mmInitDist = 0, mmInitWidth = 0, mmPinching = false;
function getMmDist(t) {
const dx = t[0].clientX - t[1].clientX;
const dy = t[0].clientY - t[1].clientY;
return Math.hypot(dx, dy);
}
document.addEventListener('touchstart', function (e) {
const img = document.getElementById('mindmapImg');
const wrap = document.getElementById('mmScrollWrap');
if (!img || !wrap || e.touches.length !== 2) return;
if (!wrap.contains(e.target)) return;
mmPinching = true;
mmInitDist = getMmDist(e.touches);
mmInitWidth = img.offsetWidth;
mmInitWrapWidth = wrap.offsetWidth; 
e.preventDefault();
}, { passive: false });
document.addEventListener('touchmove', function (e) {
const img = document.getElementById('mindmapImg');
const wrap = document.getElementById('mmScrollWrap');
if (!mmPinching || !img || !wrap || e.touches.length !== 2) return;
const dist = getMmDist(e.touches);
const ratio = dist / mmInitDist;
const wrapWidth = mmInitWrapWidth; 
const newPct = Math.min(400, Math.max(100, (mmInitWidth * ratio / wrapWidth) * 100));
img.style.width = newPct + '%';
img.dataset.zoomed = newPct > 110 ? '1' : '0';
img.style.cursor = newPct > 110 ? 'zoom-out' : 'zoom-in';
e.preventDefault();
}, { passive: false });
document.addEventListener('touchend', function (e) {
if (e.touches.length < 2) mmPinching = false;
});
})();
let lbScale = 1;
function lbZoom(factor) {
const img = document.getElementById('lightboxImg');
if (!img) return;
lbScale = Math.min(4, Math.max(0.5, lbScale * factor));
img.style.transform = `scale(${lbScale})`;
const pct = document.getElementById('lbZoomPct');
if (pct) pct.textContent = Math.round(lbScale * 100) + '%';
}
function lbZoomReset() {
const img = document.getElementById('lightboxImg');
if (!img) return;
lbScale = 1;
img.style.transform = 'scale(1)';
const pct = document.getElementById('lbZoomPct');
if (pct) pct.textContent = '100%';
const scroll = document.getElementById('lightboxScroll');
if (scroll) { scroll.scrollLeft = 0; scroll.scrollTop = 0; }
}
(function () {
let initDist = 0, initScale = 1, lbPinching = false;
function getDistance(t) {
const dx = t[0].clientX - t[1].clientX;
const dy = t[0].clientY - t[1].clientY;
return Math.hypot(dx, dy);
}
document.addEventListener('touchstart', function (e) {
const overlay = document.getElementById('lightboxOverlay');
if (!overlay || !overlay.classList.contains('open')) return;
if (e.touches.length === 2) {
lbPinching = true;
initDist  = getDistance(e.touches);
initScale = lbScale;
e.preventDefault();
}
}, { passive: false });
document.addEventListener('touchmove', function (e) {
const overlay = document.getElementById('lightboxOverlay');
const img = document.getElementById('lightboxImg');
if (!lbPinching || !img || !overlay || !overlay.classList.contains('open')) return;
if (e.touches.length === 2) {
const dist = getDistance(e.touches);
lbScale = Math.min(4, Math.max(0.5, initScale * (dist / initDist)));
img.style.transform = `scale(${lbScale})`;
const pct = document.getElementById('lbZoomPct');
if (pct) pct.textContent = Math.round(lbScale * 100) + '%';
e.preventDefault();
}
}, { passive: false });
document.addEventListener('touchend', function (e) {
if (e.touches.length < 2) lbPinching = false;
});
})();
function openLightbox(src, label) {
const overlay = document.getElementById('lightboxOverlay');
const img     = document.getElementById('lightboxImg');
const lbl     = document.getElementById('lightboxLabel');
const scroll  = document.getElementById('lightboxScroll');
img.style.transition = 'none';
img.style.opacity = '0';
img.src = '';
lbl.textContent = label;
if (scroll) scroll.scrollTop = 0;
lbScale = 1;
img.style.transform = 'scale(1)';
const zoomPct = document.getElementById('lbZoomPct');
if (zoomPct) zoomPct.textContent = '100%';
const zoomCtrl = document.getElementById('lbZoomControls');
overlay.classList.add('open');
document.body.style.overflow = 'hidden';
const spinner = document.getElementById('lightboxSpinner');
if (spinner) { spinner.style.display = 'flex'; }
img.style.display = 'none';
const loader = new Image();
loader.onload = function () {
img.src = src;
if (spinner) spinner.style.display = 'none';
img.style.display = 'block';
if (zoomCtrl) zoomCtrl.style.display = 'flex';
requestAnimationFrame(() => {
img.style.transition = 'opacity 0.4s ease-in-out';
requestAnimationFrame(() => {
img.style.opacity = '1';
});
});
};
loader.onerror = function () {
if (spinner) spinner.style.display = 'none';
if (zoomCtrl) zoomCtrl.style.display = 'flex';
img.src = src;
img.style.display = 'block';
img.style.transition = 'opacity 0.4s ease-in-out';
img.style.opacity = '1';
};
loader.src = src;
let isDragging = false, startX = 0, startY = 0, scrollLeft = 0, scrollTop = 0;
let mmInitWrapWidth = 0;
function onMouseDown(e) {
if (e.button !== 0) return;
isDragging = true;
const cachedLeft = scroll.offsetLeft; 
const cachedTop  = scroll.offsetTop;
startX = e.pageX - cachedLeft;
startY = e.pageY - cachedTop;
scrollLeft = scroll.scrollLeft;
scrollTop  = scroll.scrollTop;
img.style.cursor = 'grabbing';
e.preventDefault();
}
function onMouseMove(e) {
if (!isDragging) return;
const dx = e.pageX - startX; 
const dy = e.pageY - startY;
scroll.scrollLeft = scrollLeft - dx;
scroll.scrollTop  = scrollTop  - dy;
}
function onMouseUp() {
isDragging = false;
img.style.cursor = 'grab';
}
img.addEventListener('mousedown', onMouseDown);
document.addEventListener('mousemove', onMouseMove);
document.addEventListener('mouseup', onMouseUp);
overlay._dragCleanup = () => {
img.removeEventListener('mousedown', onMouseDown);
document.removeEventListener('mousemove', onMouseMove);
document.removeEventListener('mouseup', onMouseUp);
};
}
function closeLightbox() {
const overlay  = document.getElementById('lightboxOverlay');
const img      = document.getElementById('lightboxImg');
const spinner  = document.getElementById('lightboxSpinner');
const zoomCtrl = document.getElementById('lbZoomControls');
img.style.opacity = '0';
overlay.classList.remove('open');
document.body.style.overflow = '';
if (zoomCtrl) zoomCtrl.style.display = 'none';
lbScale = 1;
img.style.transform = 'scale(1)';
if (overlay._dragCleanup) { overlay._dragCleanup(); overlay._dragCleanup = null; }
setTimeout(() => {
if (!overlay.classList.contains('open')) {
img.src = '';
img.style.display = 'none';
if (spinner) spinner.style.display = 'flex';
}
}, 450);
}
function closeLightboxOutside(e) {
if (e.target === document.getElementById('lightboxOverlay') ||
e.target === document.getElementById('lightboxScroll')) {
closeLightbox();
}
}
document.addEventListener('keydown', e => {
if (e.key === 'Escape') { closeLightbox(); if(typeof BookmarkSystem!=='undefined') BookmarkSystem.close(); }
});
async function copyShortNoteText(url){
const btn = document.getElementById('copyNoteBtn');
if(!btn) return;
btn.textContent = '⏳ Fetching...';
btn.disabled = true;
try {
const r = await fetch(url);
const text = await r.text();
const clean = text.replace(/<[^>]+>/g, ' ').replace(/\s{2,}/g, '\n').trim();
await navigator.clipboard.writeText(clean);
btn.innerHTML = '✅ Copied!';
btn.classList.add('copied');
setTimeout(() => {
btn.innerHTML = '📋 Copy Text';
btn.classList.remove('copied');
btn.disabled = false;
}, 2500);
} catch(err) {
btn.innerHTML = '❌ Failed';
btn.disabled = false;
setTimeout(() => { btn.innerHTML = '📋 Copy Text'; }, 2000);
}
}
function toggleChapterDone(key){
const cb = document.getElementById('completeCheckbox');
const badge = document.getElementById('completeBadge');
const isDone = localStorage.getItem(key) === '1';
if(isDone){
localStorage.removeItem(key);
cb.classList.remove('done');
cb.innerHTML = '';
badge.classList.remove('visible');
} else {
localStorage.setItem(key, '1');
cb.classList.add('done');
cb.innerHTML = '✅';
badge.classList.add('visible');
StrikeManager.recordActivity(); // 🔥 Trigger strike update
try{if(typeof BadgeSystem!=='undefined'){const _bs=BadgeSystem._ls();_bs.chapDone=Object.keys(localStorage).filter(k=>k.startsWith('bp_done_')&&localStorage.getItem(k)==='1').length;BadgeSystem._ss(_bs);BadgeSystem._cb(_bs);}}catch(e){}
}
}
function urlViewerBack(){
if(urlViewerFrom === 'mode') goBack('mode');
else if(urlViewerFrom === 'learn') goBack('learn');
else goBack('mode');
}
function goBack(to){
if(to==='bpai')   {updateBreadcrumb('bpai');showScreen('bpai');}
if(to==='skills') // Handle special "bpai" and "skills" tokens
if (typeof arguments[0] === 'string' && arguments[0] === 'skills') {
  document.getElementById('breadcrumb').innerHTML =
    '<span onclick="goHome()" style="cursor:pointer;color:var(--accent)">🏠 Home</span> <span class="sep">›</span><span>🧠 Skills</span>';
  return;
}
if (typeof arguments[0] === 'string' && arguments[0] === 'bpai') {
  document.getElementById('breadcrumb').innerHTML =
    '<span onclick="goHome()" style="cursor:pointer;color:var(--accent)">🏠 Home</span> <span class="sep">›</span><span>🤖 BP AI</span>';
  return;
}
 {updateBreadcrumb('skills');showScreen('skills');}
if(to==='class')  {selClass=null;selSubject=null;selChapter=null;selCount=null;selMode=null;selLearnType=null;updateBreadcrumb();showScreen('class');}
if(to==='subject'){selSubject=null;selChapter=null;selCount=null;selMode=null;selLearnType=null;updateBreadcrumb();showScreen('subject');}
if(to==='chapter'){selChapter=null;selCount=null;selMode=null;selLearnType=null;updateBreadcrumb();showScreen('chapter');}
if(to==='mode')   {selCount=null;selMode=null;selLearnType=null;updateBreadcrumb();showScreen('mode');}
if(to==='learn')  {selLearnType=null;updateBreadcrumb();showScreen('learn');}
if(to==='count')  {selCount=null;updateBreadcrumb();showScreen('count');}
}
function goHome(){selClass=null;selSubject=null;selChapter=null;selCount=null;selMode=null;selLearnType=null;updateBreadcrumb();showScreen('class');
}
let pollIdx = 0; // current question index in poll mode
let _quizStartTime = 0;
function startPollMode(pool){
questions   = pool;
userAnswers = new Array(questions.length).fill(null);
pollIdx     = 0;
_quizStartTime = Date.now();
StrikeManager.updateStrike();
if(typeof PerfDash !== 'undefined') PerfDash.quizStart();
showScreen('quiz');
pollRender(pollIdx);
}
function pollRender(idx){
const q     = questions[idx];
const loc   = getLocalizedQuestion(q);
const total = questions.length;
const label = selChapter === ALL_KEY ? 'All Chapters' : selChapter.replace(/^Chapter\s*\d+:\s*/i,'');
const attempted = userAnswers.filter(a => a !== null).length;
const pct = Math.round(attempted / total * 100);
let scoreC = 0, scoreW = 0;
userAnswers.forEach((a,i) => {
if(a === null) return;
if(a === questions[i].correct) scoreC++; else scoreW++;
});
const alreadyAns = userAnswers[idx] !== null;
const chosen     = userAnswers[idx];
const correct    = q.correct;
const optsHtml = loc.options.map((opt, oi) => {
let cls = 'poll-opt';
let barW = '0%', iconHtml = '';
if(alreadyAns){
cls += ' locked';
if(oi === correct)            { cls += ' opt-correct'; barW = '100%'; iconHtml = '✅'; }
else if(oi === chosen)        { cls += ' opt-wrong';   barW = '55%';  iconHtml = '❌'; }
else                          { cls += ' opt-neutral'; }
if(oi === chosen) cls += ' opt-chosen';
}
return `<div class="${cls}" onclick="pollAnswer(${idx},${oi})">
<div class="poll-opt-bar" style="width:${barW}"></div>
<div class="poll-opt-lbl">${LABELS[oi]}</div>
<div class="poll-opt-content">
<span class="poll-opt-txt">${formatBPText(opt)}</span>
</div>
<span class="poll-opt-icon">${iconHtml}</span>
</div>`;
}).join('');
let fbHtml = '';
if(alreadyAns){
const isRight = chosen === correct;
fbHtml = isRight
? `<div class="poll-feedback show fb-correct">🎉 Correct! Well done!</div>`
: `<div class="poll-feedback show fb-wrong">❌ Oops! Correct answer: ${LABELS[correct]}) ${formatBPText(loc.options[correct])}</div>`;
}
const hasSol = (loc.sol || '').toString().trim().length > 0;
const ncertHref = (q.ncert_url && q.ncert_p)
  ? `${window.location.protocol === 'file:' ? './' : SITE_ROOT}${q.ncert_url}?p=${encodeURIComponent(q.ncert_p)}&q=${encodeURIComponent(q.id || '')}#${q.ncert_p}`
  : '';
const explHtml = (alreadyAns && hasSol)
? `<button class="poll-expl-btn show" id="poll-expl-btn" onclick="pollToggleExpl()">💡 View Explanation</button>
${ncertHref ? `<a href="${ncertHref}" target="_blank" class="bp-hint-btn" style="text-decoration:none;margin-left:8px;">📖 View NCERT [${q.ncert_p}] ↗</a>` : ''}
<div class="poll-expl-box" id="poll-expl-box">
<div class="poll-expl-label">📖 Explanation</div>
<div class="poll-expl-text">${formatBPText(loc.sol)}</div>
</div>`
: '';
const hasHint = !alreadyAns && (loc.hint || '').toString().trim().length > 0;
const hintHtml = hasHint
? `<div class="bp-hint-wrap"><button class="bp-hint-btn" onclick="this.nextElementSibling.classList.toggle('open')">💡 Need a Hint?</button><div class="bp-hint-box">${formatBPText(loc.hint)}</div></div>`
: '';
const imgHtml = q.img
? `<div class="bp-q-img-wrap" onclick="openLightbox('${q.img.replace(/'/g,"\\'")}','${('Question '+(idx+1)).replace(/'/g,"\\'")}')"><img src="${q.img}" alt="${String(q.alt||'Diagram').replace(/"/g,'&quot;')}" loading="lazy" /><div class="bp-q-img-hint">🔍 Tap diagram to zoom</div></div>`
: '';
const metaPills = [
q.type ? `<span class="bp-meta-pill">${q.type}</span>` : '',
q.case_group_id && q.type !== 'CASE-BASED' ? `<span class="bp-meta-pill case-pill">CASE-BASED</span>` : '',
q.difficulty ? `<span class="bp-meta-pill diff-${q.difficulty}">${q.difficulty}</span>` : ''
].filter(Boolean).join('');
const isBm = typeof BookmarkSystem !== 'undefined' && BookmarkSystem.isSaved(q);
const bmCls = isBm ? 'poll-bm-btn saved' : 'poll-bm-btn';
const bmTxt = isBm ? '🔖 Bookmarked' : '🔖 Bookmark';
const cardCls = alreadyAns
? (chosen === correct ? 'poll-qcard answered-correct' : 'poll-qcard answered-wrong')
: 'poll-qcard';
const isLast = idx === total - 1;
const nextBtnHtml = isLast
? `<button class="poll-done-btn" onclick="pollFinish()">🏁 Done — See Results</button>`
: `<button class="poll-next-btn" id="pollNextBtn" onclick="pollNext()">Next →</button>`;
document.getElementById('quizScreen').innerHTML = `
<div class="poll-shell">
<div class="poll-topbar">
<div class="poll-topbar-left">
<div class="poll-topbar-label">⚡ ${label}</div>
<div class="poll-progress" style="width:100%;max-width:none">
<div class="poll-progress-fill" style="width:${pct}%"></div>
</div>
</div>
<div class="poll-score-live">
<span class="poll-sc poll-sc-c">✅ ${scoreC}</span>
<span class="poll-sc poll-sc-w">❌ ${scoreW}</span>
</div>
</div>
<div class="${cardCls}" id="pollCard">
<div class="poll-q-meta">
<span class="poll-q-num">Q${idx+1} / ${total}</span>
<div style="display:flex;align-items:center;gap:8px;">
${q.hinglish ? `<button class="bp-hint-btn" style="margin:0;" onclick="toggleQuizLang()">${bpLang==='hi' ? '🇬🇧 English' : '🌐 Hinglish'}</button>` : ''}
<button class="${bmCls}" id="pollBmBtn" onclick="pollToggleBm()">${bmTxt}</button>
</div>
</div>
${metaPills ? `<div class="bp-meta-strip">${metaPills}</div>` : ''}
<div class="poll-q-text">${formatBPText(loc.question)}</div>
${imgHtml}
<div class="poll-options">${optsHtml}</div>
${hintHtml}
${fbHtml}
${explHtml}
</div>
<div class="poll-nav">
<div class="poll-nav-left">
<button class="poll-skip-btn" onclick="goHome()" title="Home" style="padding:9px 12px;">🏠</button>
<button class="poll-skip-btn" onclick="pollSkip()">Skip ⏭</button>
</div>
${nextBtnHtml}
</div>
</div>`;
window.scrollTo({top:0,behavior:'smooth'});
}
function pollAnswer(idx, oi){
if(userAnswers[idx] !== null) return; // already answered
userAnswers[idx] = oi;
pollRender(idx); // re-render same card with feedback
}
function pollNext(){
if(pollIdx < questions.length - 1){
pollIdx++;
pollRender(pollIdx);
}
}
function pollSkip(){
if(pollIdx < questions.length - 1){
pollIdx++;
pollRender(pollIdx);
} else {
pollFinish();
}
}
function pollToggleExpl(){
const box = document.getElementById('poll-expl-box');
const btn = document.getElementById('poll-expl-btn');
if(!box) return;
const open = box.classList.toggle('open');
if(btn) btn.textContent = open ? '🔼 Hide Explanation' : '💡 View Explanation';
}
function pollToggleBm(){
if(typeof BookmarkSystem === 'undefined') return;
BookmarkSystem.toggle(pollIdx);
const isBm = BookmarkSystem.isSaved(questions[pollIdx]);
const btn = document.getElementById('pollBmBtn');
if(btn){
btn.textContent = isBm ? '🔖 Bookmarked' : '🔖 Bookmark';
btn.className = isBm ? 'poll-bm-btn saved' : 'poll-bm-btn';
}
}
function pollFinish(){
const attempted = userAnswers.filter(a => a !== null).length;
if(attempted === 0){
alert('No questions attempted yet! Please answer at least one question. 😊');
return;
}
const trimmedQ = [];
const trimmedA = [];
questions.forEach((q, i) => {
if(userAnswers[i] !== null){
trimmedQ.push(q);
trimmedA.push(userAnswers[i]);
}
});
questions   = trimmedQ;
userAnswers = trimmedA;
showResults();
}
function pollShowResults(){ pollFinish(); }
function startInlineQuiz(pool){
questions = (selCount && pool.length > selCount)
  ? selectQuizQuestions(pool, selCount)
  : pool.slice();
userAnswers = new Array(questions.length).fill(null);
currentIdx = 0;
_quizStartTime = Date.now();
StrikeManager.updateStrike(); // 🔥 Student started a quiz — credit activity
if (typeof PerfDash !== 'undefined') PerfDash.quizStart();
const label = selChapter === ALL_KEY ? 'All Chapters' : selChapter.replace(/^Chapter\s*\d+:\s*/i,'');
document.getElementById('quizScreen').innerHTML = `
<div class="quiz-header-row">
<div class="quiz-info" id="quizInfoLabel">Class ${selClass} › ${subjectNames[selSubject]} › ${label} › ${questions.length} MCQ</div>
<div class="progress-wrap">
<div class="progress-meta"><span id="progressText">0 answered</span><span id="progressPct">0%</span></div>
<div class="progress-bar"><div class="progress-fill" id="progressFill" style="width:0%"></div></div>
</div>
</div>
<div class="grid-wrap"><div class="grid-title">Questions Navigator</div><div class="q-grid" id="qGrid"></div></div>
<div class="qcard"><div class="q-num" id="qNum"></div><div class="bp-meta-strip" id="qMetaStrip" style="display:none"></div><div class="q-text" id="qText"></div><div id="qImgCont"></div><div class="options" id="optCont"></div><div id="qHintCont"></div></div>
<div class="nav-row">
<div class="grp">
<button class="qbtn qbtn-sec" onclick="goHome()" title="Go to Home" style="padding:9px 13px;font-size:.82rem;">🏠</button>
<button class="qbtn qbtn-sec" id="prevBtn" onclick="prevQ()">← Prev</button>
</div>
<div class="grp">
<button class="qbtn qbtn-pri" id="nextBtn" onclick="nextQ()">Next →</button>
<button class="qbtn qbtn-sub" onclick="submitQuiz()">✅ Submit</button>
</div>
</div>`;
initGrid(); renderQ(0); updateProgress(); showScreen('quiz');
}
function renderQ(idx){
const q = questions[idx];
const loc = getLocalizedQuestion(q);
document.getElementById('qNum').textContent = `Question ${idx+1} of ${questions.length}`;
const metaStrip = document.getElementById('qMetaStrip');
if(metaStrip){
  const pills = [
    q.hinglish ? `<button class="bp-hint-btn" style="margin:0;padding:3px 10px;font-size:.75rem;" onclick="toggleQuizLang()">${bpLang==='hi' ? '🇬🇧 English' : '🌐 Hinglish'}</button>` : '',
    q.type ? `<span class="bp-meta-pill">${q.type}</span>` : '',
    q.case_group_id && q.type !== 'CASE-BASED' ? `<span class="bp-meta-pill case-pill">CASE-BASED</span>` : '',
    q.difficulty ? `<span class="bp-meta-pill diff-${q.difficulty}">${q.difficulty}</span>` : '',
    q.topic ? `<span class="bp-meta-pill" style="text-transform:none;">${q.topic}</span>` : ''
  ].filter(Boolean).join('');
  metaStrip.innerHTML = pills;
  metaStrip.style.display = pills ? 'flex' : 'none';
}
document.getElementById('qText').innerHTML = formatBPText(loc.question);
const imgCont = document.getElementById('qImgCont');
if(imgCont){
  imgCont.innerHTML = q.img
    ? `<div class="bp-q-img-wrap" onclick="openLightbox('${q.img.replace(/'/g,"\\'")}','${('Question '+(idx+1)).replace(/'/g,"\\'")}')"><img src="${q.img}" alt="${String(q.alt||'Diagram').replace(/"/g,'&quot;')}" loading="lazy" /><div class="bp-q-img-hint">🔍 Tap diagram to zoom</div></div>`
    : '';
}
const oc = document.getElementById('optCont'); oc.innerHTML='';
loc.options.forEach((opt, i) => {
const d = document.createElement('div');
d.className = 'opt' + (userAnswers[idx]===i ? ' selected' : '');
d.innerHTML = `<span class="opt-lbl">${LABELS[i]}</span><span class="opt-txt">${formatBPText(opt)}</span>`;
d.onclick = () => { userAnswers[idx]=i; renderQ(idx); updateProgress(); updateGrid(); };
oc.appendChild(d);
});
const hintCont = document.getElementById('qHintCont');
if(hintCont){
  const hTxt = (loc.hint || '').toString().trim();
  const qNcertHref = (q.ncert_url && q.ncert_p)
    ? `${window.location.protocol === 'file:' ? './' : SITE_ROOT}${q.ncert_url}?p=${encodeURIComponent(q.ncert_p)}&q=${encodeURIComponent(q.id || '')}#${q.ncert_p}`
    : '';
  hintCont.innerHTML = (hTxt || qNcertHref)
    ? `<div class="bp-hint-wrap">${hTxt ? `<button class="bp-hint-btn" onclick="this.nextElementSibling.classList.toggle('open')">💡 Need a Hint?</button><div class="bp-hint-box">${formatBPText(hTxt)}</div>` : ''}${qNcertHref ? `<a href="${qNcertHref}" target="_blank" class="bp-hint-btn" style="text-decoration:none;margin-top:8px;">📖 View NCERT [${q.ncert_p}] ↗</a>` : ''}</div>`
    : '';
}
const pb = document.getElementById('prevBtn'), nb = document.getElementById('nextBtn');
if(pb) pb.disabled = idx===0;
if(nb) nb.disabled = idx===questions.length-1;
const qcard = document.querySelector('.qcard');
if (qcard) {
let bmBtn = qcard.querySelector('.bm-btn');
if (!bmBtn) {
bmBtn = document.createElement('button');
bmBtn.className = 'bm-btn';
qcard.appendChild(bmBtn);
}
const isSaved = typeof BookmarkSystem !== 'undefined' && BookmarkSystem.isSaved(q);
bmBtn.textContent = isSaved ? '🔖 Bookmarked' : '🔖 Bookmark';
bmBtn.classList.toggle('saved', isSaved);
bmBtn.onclick = (e) => {
e.stopPropagation();
if (typeof BookmarkSystem !== 'undefined') BookmarkSystem.toggle(idx);
};
let rptBtn = qcard.querySelector('.rpt-btn');
if (!rptBtn) {
rptBtn = document.createElement('button');
rptBtn.className = 'rpt-btn';
rptBtn.title = 'See a mistake in this question? Click to report it!';
qcard.appendChild(rptBtn);
}
const rptKey = 'bp_rpt_' + idx;
const alreadyReported = sessionStorage.getItem(rptKey);
rptBtn.textContent = alreadyReported ? '✓ Error Reported' : '⚠️ Question has an error?';
rptBtn.classList.toggle('reported', !!alreadyReported);
rptBtn.onclick = (e) => {
e.stopPropagation();
if (rptBtn.classList.contains('reported')) return;
var fabEvt = new MouseEvent('click', {bubbles:true});
document.getElementById('rprtFab').dispatchEvent(fabEvt);
sessionStorage.setItem(rptKey, '1');
rptBtn.textContent = '✓ Error Reported';
rptBtn.classList.add('reported');
};
}
}
function updateProgress(){
const ans = userAnswers.filter(a=>a!==null).length;
const pct = Math.round(ans/questions.length*100);
const pt=document.getElementById('progressText'),pp=document.getElementById('progressPct'),pf=document.getElementById('progressFill');
if(pt) pt.textContent = `${ans} / ${questions.length} answered`;
if(pp) pp.textContent = pct+'%';
if(pf) pf.style.width = pct+'%';
}
function initGrid(){
const grid = document.getElementById('qGrid'); grid.innerHTML='';
for(let i=0;i<questions.length;i++){
const b = document.createElement('button');
b.className='gi gi-skip'; b.textContent=i+1; b.dataset.i=i;
b.onclick=()=>{currentIdx=i;renderQ(i);updateGrid();};
grid.appendChild(b);
}
updateGrid();
}
function updateGrid(){
document.querySelectorAll('.gi').forEach(b => {
const i = parseInt(b.dataset.i);
b.classList.remove('gi-cur','gi-ans','gi-skip');
if(i===currentIdx) b.classList.add('gi-cur');
else if(userAnswers[i]!==null) b.classList.add('gi-ans');
else b.classList.add('gi-skip');
});
}
function prevQ(){if(currentIdx>0){currentIdx--;renderQ(currentIdx);updateGrid();}}
function nextQ(){if(currentIdx<questions.length-1){currentIdx++;renderQ(currentIdx);updateGrid();}}
function submitQuiz(){
const u = userAnswers.filter(a=>a===null).length;
const msg = u>0 ? `You have left ${u} question(s) unanswered. Submit anyway?` : 'Submit the quiz?';
if(!confirm(msg)) return;
showResults();
}
function showResults(){
let correct=0, wrong=0, unanswered=0;
userAnswers.forEach((a,i)=>{
if(a===null) unanswered++;
else if(a===questions[i].correct) correct++;
else wrong++;
});
const pct = Math.round(correct/questions.length*100);
let trophy='💪', msg='Keep Trying!', heroClass='', trophyClass='', extraHtml='';
if(pct===100){
trophy='🏆'; msg='🔥 PERFECT SCORE!';
heroClass='ultra'; trophyClass='ultra-bounce';
extraHtml=`<div class="ultra-stars"><span>⭐</span><span>⭐</span><span>⭐</span><span>⭐</span><span>⭐</span></div><span class="ultra-label">🎊 Ultra Pro Max — 100% Legend! 🎊</span>`;
setTimeout(()=>{ fireConfetti(); fireConfetti(); setTimeout(fireConfetti,400); },100);
} else if(pct>90){
trophy='🏆'; msg='🎉 Outstanding!';
heroClass='great'; trophyClass='bounce';
extraHtml=`<span class="ultra-label">🌟 Amazing! You're in the top tier!</span>`;
setTimeout(()=>fireConfetti(),100);
} else if(pct>=80){trophy='🏆';msg='🎉 Excellent!';}
else if(pct>=60){trophy='✨';msg='👍 Well Done!';}
else if(pct>=40){trophy='📚';msg='📖 Keep Learning!';}
const elapsedSec = _quizStartTime ? Math.max(1, Math.round((Date.now() - _quizStartTime) / 1000)) : 0;
const mins = Math.floor(elapsedSec / 60), secs = elapsedSec % 60;
const timeStr = mins > 0 ? `${mins}m ${secs}s` : `${secs}s`;
const attemptedCount = correct + wrong;
const attAcc = attemptedCount > 0 ? Math.round((correct / attemptedCount) * 100) : 0;

const topicStats = {}, diffStats = {}, typeStats = {};
questions.forEach((q, i) => {
  const isC = userAnswers[i] === q.correct;
  const isAtt = userAnswers[i] !== null;
  if(q.topic){
    if(!topicStats[q.topic]) topicStats[q.topic] = {total:0, correct:0, att:0};
    topicStats[q.topic].total++;
    if(isAtt) topicStats[q.topic].att++;
    if(isC) topicStats[q.topic].correct++;
  }
  if(q.difficulty){
    if(!diffStats[q.difficulty]) diffStats[q.difficulty] = {total:0, correct:0};
    diffStats[q.difficulty].total++;
    if(isC) diffStats[q.difficulty].correct++;
  }
  if(q.type){
    if(!typeStats[q.type]) typeStats[q.type] = {total:0, correct:0};
    typeStats[q.type].total++;
    if(isC) typeStats[q.type].correct++;
  }
});

let reportSectionsHtml = '';
const topicEntries = Object.entries(topicStats);
if(topicEntries.length > 0){
  topicEntries.sort((a,b) => (a[1].correct/a[1].total) - (b[1].correct/b[1].total));
  const topicRows = topicEntries.map(([tName, st]) => {
    const p = Math.round((st.correct / st.total) * 100);
    const barCol = p >= 75 ? '#10b981' : p >= 50 ? '#f59e0b' : '#ef4444';
    const tag = p >= 75 ? '✅ Strong' : p >= 50 ? '⚡ Fair' : '📌 Revise';
    return `<div class="bp-rep-row">
      <div class="bp-rep-row-head"><span>${tName}</span><span style="font-weight:700;color:${barCol}">${st.correct}/${st.total} (${p}%) · ${tag}</span></div>
      <div class="bp-rep-bar"><div class="bp-rep-fill" style="width:${Math.max(4,p)}%;background:${barCol}"></div></div>
    </div>`;
  }).join('');
  reportSectionsHtml += `<div class="bp-rep-section"><div class="bp-rep-sub">📚 Topic-wise Mastery</div>${topicRows}</div>`;
}

const diffEntries = ['EASY','MEDIUM','HARD'].filter(k => diffStats[k]).map(k => [k, diffStats[k]]);
if(diffEntries.length > 0){
  const diffChips = diffEntries.map(([dName, st]) => {
    const p = Math.round((st.correct / st.total) * 100);
    const col = dName === 'EASY' ? '#6ee7b7' : dName === 'MEDIUM' ? '#fcd34d' : '#fca5a5';
    return `<div class="bp-stat-chip"><strong style="color:${col}">${dName}</strong>: ${st.correct}/${st.total} (${p}%)</div>`;
  }).join('');
  reportSectionsHtml += `<div class="bp-rep-section"><div class="bp-rep-sub">🎯 Difficulty Breakdown</div><div class="bp-chip-grid">${diffChips}</div></div>`;
}

const typeEntries = Object.entries(typeStats);
if(typeEntries.length > 0){
  const typeChips = typeEntries.map(([tp, st]) => {
    const p = Math.round((st.correct / st.total) * 100);
    return `<div class="bp-stat-chip"><strong>${tp}</strong>: ${st.correct}/${st.total} (${p}%)</div>`;
  }).join('');
  reportSectionsHtml += `<div class="bp-rep-section"><div class="bp-rep-sub">🧠 Question-Type Breakdown</div><div class="bp-chip-grid">${typeChips}</div></div>`;
}

const firstNcert = questions.find(q => q.ncert_url);
const mainNcertHref = firstNcert ? `${window.location.protocol === 'file:' ? './' : SITE_ROOT}${firstNcert.ncert_url}` : '';
const reportCardHtml = `<div class="bp-report-card">
  <div class="bp-report-title"><span>📊 Detailed Performance Report</span><span style="display:flex;gap:10px;align-items:center;">${mainNcertHref ? `<a href="${mainNcertHref}" target="_blank" class="bp-hint-btn" style="text-decoration:none;">📖 View NCERT Revised Plan ↗</a>` : ''}<span style="font-size:.76rem;color:var(--muted);font-weight:600;">⏱ Time: ${timeStr}</span></span></div>
  <div class="bp-report-kpis">
    <div class="bp-kpi-box"><div class="bp-kpi-val" style="color:#10b981">${pct}%</div><div class="bp-kpi-lbl">Overall Score</div></div>
    <div class="bp-kpi-box"><div class="bp-kpi-val" style="color:#60a5fa">${attAcc}%</div><div class="bp-kpi-lbl">Attempted Accuracy</div></div>
    <div class="bp-kpi-box"><div class="bp-kpi-val" style="color:#fbbf24">${attemptedCount}/${questions.length}</div><div class="bp-kpi-lbl">Attempted</div></div>
    <div class="bp-kpi-box"><div class="bp-kpi-val">${timeStr}</div><div class="bp-kpi-lbl">Time Spent</div></div>
  </div>
  ${reportSectionsHtml}
</div>`;

let dh = '';
questions.forEach((q,i)=>{
const loc = getLocalizedQuestion(q);
const a=userAnswers[i],isC=a===q.correct,isU=a===null;
const statusTag = isU ? 'skipped' : isC ? 'correct' : 'wrong';
const solText = (loc.sol || '').toString().trim();
const revNcertHref = (q.ncert_url && q.ncert_p)
  ? `${window.location.protocol === 'file:' ? './' : SITE_ROOT}${q.ncert_url}?p=${encodeURIComponent(q.ncert_p)}&q=${encodeURIComponent(q.id || '')}#${q.ncert_p}`
  : '';
const solBtn = solText ? `<button class="sol-toggle-btn" onclick="toggleSol(this)" aria-expanded="false">💡 View Explanation</button>` : '';
const ncertBtn = revNcertHref ? `<a href="${revNcertHref}" target="_blank" class="bp-hint-btn" style="text-decoration:none;margin-top:10px;">📖 View in NCERT [${q.ncert_p}] ↗</a>` : '';
const solBox = solText ? `<div class="sol-box"><div class="sol-label">📖 Solution</div><div class="sol-text">${formatBPText(solText)}</div></div>` : '';
const revImg = q.img ? `<div class="res-img-thumb" onclick="openLightbox('${q.img.replace(/'/g,"\\'")}','${('Q'+(i+1)).replace(/'/g,"\\'")}')"><img src="${q.img}" alt="${String(q.alt||'Diagram').replace(/"/g,'&quot;')}" loading="lazy" /></div>` : '';
const revMeta = [
  q.topic ? `<span class="bp-meta-pill" style="text-transform:none;">${q.topic}</span>` : '',
  q.difficulty ? `<span class="bp-meta-pill diff-${q.difficulty}">${q.difficulty}</span>` : ''
].filter(Boolean).join('');
dh+=`<div class="res-item" data-status="${statusTag}">
<div class="res-q-row"><span class="res-q-num">Q${i+1}</span><span class="res-mark">${isC?'✅ +1':isU?'⬜ 0':'❌ 0'}</span>${sessionStorage.getItem('bp_rpt_'+i)?'<span style="font-size:.72rem;background:rgba(16,185,129,.12);border:1px solid rgba(16,185,129,.35);color:#6ee7b7;border-radius:12px;padding:2px 9px;font-weight:700;flex-shrink:0;">✓ Reported</span>':''}</div>
${revMeta ? `<div class="bp-meta-strip">${revMeta}</div>` : ''}
<div class="res-q-text">${formatBPText(loc.question)}</div>
${revImg}
<div class="ans-row">
${isU?`<span class="pill pill-u">Not Answered</span>`:
isC?`<span class="pill pill-c">✔ ${LABELS[a]}) ${formatBPText(loc.options[a])}</span>`:
`<span class="pill pill-w">✘ ${LABELS[a]}) ${formatBPText(loc.options[a])}</span>`}
<span class="pill pill-ans">Correct: ${LABELS[q.correct]}) ${formatBPText(loc.options[q.correct])}</span>
${solBtn}${ncertBtn}
</div>${solBox}</div>`;
});
const _displayUname = (typeof _uname !== 'undefined' && _uname) ? _uname : null;
const _userBannerHtml = _displayUname
? `<div class="result-user-banner">
<div class="result-user-avatar">${_displayUname[0].toUpperCase()}</div>
<div class="result-user-name">@${_displayUname}</div>
</div>`
: '';
const _chapterLabel = selChapter && selChapter !== '__ALL__'
? selChapter.replace(/^Chapter\s*\d+:\s*/i,'')
: (selSubject ? subjectNames[selSubject].replace(/[🔬➗🌍]/g,'').trim() : 'Quiz');
document.getElementById('quizScreen').innerHTML = `
<div class="result-wrap">
${_userBannerHtml}
<div class="result-hero ${heroClass}" id="bpResultHero">
<div class="result-trophy ${trophyClass}">${trophy}</div>
<div class="result-msg">${msg}</div>
${extraHtml}
<div class="result-score">Score: ${correct} / ${questions.length}</div>
<div class="result-percent">Percentage: ${pct}%</div>
<div class="badges">
<span class="badge badge-c">✅ Correct: ${correct}</span>
<span class="badge badge-w">❌ Wrong: ${wrong}</span>
<span class="badge badge-u">⬜ Skipped: ${unanswered}</span>
</div>
</div>
<div class="bp-share-score-badge">
<div class="bp-score-badge-top">
<span class="bp-score-badge-label">🏆 Your Score</span>
<span class="bp-score-badge-value">${correct} / ${questions.length} &nbsp;•&nbsp; ${pct}%</span>
</div>
<button class="share-score-btn bp-share-hero-btn" id="bpShareBtn" onclick="shareScore(${correct},${questions.length},${pct},'${_chapterLabel.replace(/'/g,"\\'")}','${_displayUname || ''}')">📤 Share My Score</button>
</div>
${reportCardHtml}
<div class="res-list-wrap">
<div class="res-list-title">📋 Detailed Review</div>
<div class="bp-filter-pills">
<button class="bp-filter-btn active" onclick="bpFilterReview('all',this)">All (${questions.length})</button>
<button class="bp-filter-btn" onclick="bpFilterReview('wrong',this)">❌ Wrong (${wrong})</button>
<button class="bp-filter-btn" onclick="bpFilterReview('correct',this)">✅ Correct (${correct})</button>
<button class="bp-filter-btn" onclick="bpFilterReview('skipped',this)">⬜ Skipped (${unanswered})</button>
</div>
<div id="bpReviewList">${dh}</div>
</div>
<div style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin-top:8px;">
<button class="qbtn qbtn-rst" onclick="fetchChapterContent('mcq')">🔄 Try Again</button>
<button class="qbtn qbtn-sec" onclick="goHome()">🏠 Go Home</button>
</div>
</div>`;
window.scrollTo({top:0,behavior:'smooth'});
StrikeManager.recordActivity(); // 🔥 Quiz completed → update strike
const _attempted = userAnswers.filter(a => a !== null).length;
BadgeSystem.recordQuiz(_attempted, correct);
if (typeof BookmarkSystem !== 'undefined') BookmarkSystem.updateAnswers();
if (typeof PerfDash !== 'undefined') {
const chKey = (selChapter && selChapter !== '__ALL__')
? selChapter.replace(/^Chapter\s*\d+:\s*/i,'').slice(0,30)
: (selSubject ? selSubject : 'General');
PerfDash.recordSession(_attempted, correct, chKey);
}
if (typeof window._bpSyncToCloud === 'function') {
  window._bpSyncToCloud();
}
}
function toggleSol(btn){
const box = btn.closest('.ans-row').nextElementSibling;
if(!box || !box.classList.contains('sol-box')) return;
const open = box.classList.toggle('open');
btn.textContent = open ? '🔼 Hide Explanation' : '💡 View Explanation';
btn.setAttribute('aria-expanded', open);
}
function bpFilterReview(mode, btn){
document.querySelectorAll('.bp-filter-btn').forEach(b => b.classList.remove('active'));
if(btn) btn.classList.add('active');
document.querySelectorAll('#bpReviewList .res-item').forEach(el => {
  const st = el.getAttribute('data-status');
  el.style.display = (mode === 'all' || st === mode) ? '' : 'none';
});
}
function _showShareToast(msg) {
  const t = document.getElementById('bpShareToast');
  if (!t) return;
  t.textContent = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 3200);
}
function _buildShareCard(correct, total, pct, chapterLabel, uname) {
  const medal = pct === 100 ? '🏆' : pct >= 80 ? '🏆' : pct >= 60 ? '✨' : '📚';
  const grade = pct === 100 ? 'PERFECT SCORE!' : pct >= 90 ? 'Outstanding!' : pct >= 80 ? 'Excellent!' : pct >= 60 ? 'Well Done!' : 'Keep Going!';
  const barW  = Math.max(4, pct);
  const unameHtml = uname
    ? `<div style="display:flex;align-items:center;gap:8px;margin-bottom:14px;">
<div style="width:32px;height:32px;border-radius:50%;background:linear-gradient(135deg,#3b82f6,#6366f1);display:flex;align-items:center;justify-content:center;font-size:.9rem;font-weight:900;color:#fff;flex-shrink:0;">${uname[0].toUpperCase()}</div>
<span style="font-family:Arial,sans-serif;font-size:.88rem;font-weight:700;color:#93c5fd;">@${uname}</span>
</div>`
    : '';
  return `
    <div style="background:linear-gradient(145deg,#0f1724,#1a2538);border-radius:24px;padding:36px 32px 28px;width:480px;font-family:Arial,sans-serif;box-sizing:border-box;overflow:hidden;position:relative;">
<div style="position:absolute;top:0;left:0;right:0;height:4px;background:linear-gradient(90deg,#f59e0b,#7c3aed,#3b82f6);border-radius:24px 24px 0 0;"></div>
<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:20px;">
<div style="font-size:.88rem;font-weight:800;color:#f59e0b;letter-spacing:.05em;">BachelorPulse</div>
<div style="font-size:.7rem;color:#64748b;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08);border-radius:999px;padding:3px 11px;">bachelorpulse.in</div>
</div>
      ${unameHtml}
      <div style="text-align:center;margin-bottom:18px;">
<div style="font-size:3.5rem;line-height:1;margin-bottom:8px;">${medal}</div>
<div style="font-size:1.45rem;font-weight:900;color:#f59e0b;letter-spacing:.01em;">${grade}</div>
<div style="font-size:.82rem;color:#64748b;margin-top:4px;">${chapterLabel}</div>
</div>
<div style="background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:16px;padding:18px 20px;text-align:center;margin-bottom:14px;">
<div style="font-size:3rem;font-weight:900;color:#e8edf5;line-height:1;">${correct}<span style="font-size:1.4rem;color:#64748b;font-weight:700;">/${total}</span></div>
<div style="font-size:.78rem;color:#93a8c0;margin-top:4px;text-transform:uppercase;letter-spacing:.06em;">Questions Correct</div>
</div>
<div style="margin-bottom:14px;">
<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
<span style="font-size:.72rem;color:#93a8c0;font-weight:700;">Accuracy</span>
<span style="font-size:.85rem;font-weight:900;color:${pct>=80?'#10b981':pct>=60?'#f59e0b':'#ef4444'};">${pct}%</span>
</div>
<div style="height:10px;background:rgba(255,255,255,.06);border-radius:999px;overflow:hidden;">
<div style="height:100%;width:${barW}%;background:${pct>=80?'linear-gradient(90deg,#10b981,#059669)':pct>=60?'linear-gradient(90deg,#f59e0b,#d97706)':'linear-gradient(90deg,#ef4444,#dc2626)'};border-radius:999px;"></div>
</div>
</div>
<div style="display:flex;gap:8px;margin-bottom:20px;">
<div style="flex:1;background:rgba(16,185,129,.1);border:1px solid rgba(16,185,129,.25);border-radius:12px;padding:10px;text-align:center;">
<div style="font-size:1.2rem;font-weight:900;color:#10b981;">${correct}</div>
<div style="font-size:.65rem;color:#6ee7b7;text-transform:uppercase;letter-spacing:.05em;">Correct</div>
</div>
<div style="flex:1;background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.25);border-radius:12px;padding:10px;text-align:center;">
<div style="font-size:1.2rem;font-weight:900;color:#ef4444;">${total-correct}</div>
<div style="font-size:.65rem;color:#fca5a5;text-transform:uppercase;letter-spacing:.05em;">Wrong</div>
</div>
<div style="flex:1;background:rgba(245,158,11,.1);border:1px solid rgba(245,158,11,.25);border-radius:12px;padding:10px;text-align:center;">
<div style="font-size:1.2rem;font-weight:900;color:#f59e0b;">${total}</div>
<div style="font-size:.65rem;color:#fcd34d;text-transform:uppercase;letter-spacing:.05em;">Total</div>
</div>
</div>
<div style="background:linear-gradient(135deg,rgba(245,158,11,.12),rgba(59,130,246,.1));border:1.5px solid rgba(245,158,11,.35);border-radius:14px;padding:13px 16px;text-align:center;">
<div style="font-size:.82rem;font-weight:700;color:#fbbf24;margin-bottom:2px;">🚀 Practice Free NCERT MCQs</div>
<div style="font-size:.72rem;color:#93a8c0;">bachelorpulse.in — No login · No fees</div>
</div>
</div>`;
}
async function shareScore(correct, total, pct, chapterLabel, uname) {
  const btn = document.getElementById('bpShareBtn');
  if (btn) { btn.disabled = true; btn.textContent = '⏳ Preparing…'; }
  // Build the off-screen card HTML
  const card = document.getElementById('bp-share-card');
  if (!card) { if (btn) { btn.disabled = false; btn.innerHTML = '📤 Share My Score'; } return; }
  card.innerHTML = _buildShareCard(correct, total, pct, chapterLabel, uname);
  card.style.display = 'block';
  try {
    // Load html2canvas if not already loaded
    if (typeof html2canvas === 'undefined') {
      await new Promise((res, rej) => {
        const s = document.createElement('script');
        s.src = 'https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js';
        s.onload = res; s.onerror = rej;
        document.head.appendChild(s);
      });
    }
    const canvas = await html2canvas(card.firstElementChild, {
      backgroundColor: null,
      scale: 2,
      useCORS: true,
      logging: false,
    });
    card.style.display = 'none';
    const blob = await new Promise(res => canvas.toBlob(res, 'image/png', 1));
    const fileName = 'bachelorpulse_score.png';
    // Try Web Share API (mobile-friendly)
    if (navigator.share && navigator.canShare && navigator.canShare({ files: [new File([blob], fileName, { type: 'image/png' })] })) {
      const file = new File([blob], fileName, { type: 'image/png' });
      await navigator.share({
        title: `I scored ${pct}% on ${chapterLabel} — BachelorPulse`,
        text: `🎯 I just scored ${correct}/${total} (${pct}%) on "${chapterLabel}" MCQs!\nPractice free NCERT MCQs at bachelorpulse.in 🚀`,
        files: [file],
      });
      _showShareToast('✅ Shared successfully!');
    } else {
      // Fallback: download the image
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url; a.download = fileName;
      document.body.appendChild(a); a.click();
      setTimeout(() => { URL.revokeObjectURL(url); document.body.removeChild(a); }, 2000);
      _showShareToast('📥 Score card saved! Share it with your friends.');
    }
  } catch (err) {
    card.style.display = 'none';
    if (err && err.name !== 'AbortError') {
      _showShareToast('❌ Could not share. Try again.');
    }
  } finally {
    if (btn) { btn.disabled = false; btn.innerHTML = '📤 Share My Score'; }
  }
}
const StrikeManager = (() => {
const KEY = 'bp_strike';
const MILESTONES = [5, 10, 15, 20, 30, 50, 100];
function todayStr() { return new Date().toISOString().slice(0, 10); }
function load() {
try { return JSON.parse(localStorage.getItem(KEY)) || { current: 0, lastDate: null, high: 0 }; }
catch { return { current: 0, lastDate: null, high: 0 }; }
}
function save(d) { localStorage.setItem(KEY, JSON.stringify(d)); }
function daysBetween(a, b) { return Math.round((new Date(b) - new Date(a)) / 86400000); }
function recordActivity() {
const data = load();
const today = todayStr();
if (data.lastDate === today) return; // already counted today
const diff = data.lastDate ? daysBetween(data.lastDate, today) : null;
data.current = (diff === 1) ? data.current + 1 : 1;
data.lastDate = today;
if (data.current > data.high) data.high = data.current;
save(data);
renderBadge(data);
if (MILESTONES.includes(data.current)) {
fireConfetti();
showMilestoneToast(data.current);
}
if (typeof BadgeSystem !== 'undefined') BadgeSystem.syncStreak();
}
function renderBadge(data) {
data = data || load();
const badge = document.getElementById('strikeBadge');
const icon  = document.getElementById('strikeIcon');
const text  = document.getElementById('strikeText');
if (!badge) return;
const cur = data.current || 0;
const hi  = data.high || 0;
icon.textContent = cur > 0 ? '🔥' : '❄️';
text.textContent = `${cur} Day${cur !== 1 ? 's' : ''} Strike`;
badge.classList.toggle('hot',  cur > 0);
badge.classList.toggle('cold', cur === 0);
}
function init() { renderBadge(load()); }
return { recordActivity, updateStrike: recordActivity, init };
})();
StrikeManager.init();
function toggleStrikeTooltip(e) {
e.stopPropagation();
document.getElementById('strikeTooltip').classList.toggle('open');
}
document.addEventListener('click', () => {
const tip = document.getElementById('strikeTooltip');
if (tip) tip.classList.remove('open');
});
function showMilestoneToast(days) {
const toast = document.getElementById('strikeMilestoneToast');
if (!toast) return;
const msgs = {
5:'🎉 5-Day Strike! You\'re on fire!', 10:'🏆 10-Day Strike! Legend!',
15:'⚡ 15 Days Strong! Keep going!',   20:'🌟 20-Day Strike! Unstoppable!',
30:'💎 30-Day Strike! True Scholar!',  50:'👑 50 Days! Hall of Fame!',
100:'🚀 100-Day Strike! You\'re a Legend!'
};
toast.textContent = msgs[days] || `🔥 ${days}-Day Strike! Amazing!`;
toast.classList.add('show');
setTimeout(() => toast.classList.remove('show'), 3800);
}
function fireConfetti() {
const canvas = document.getElementById('confettiCanvas');
if (!canvas) return;
const ctx = canvas.getContext('2d');
canvas.width  = window.innerWidth;
canvas.height = window.innerHeight;
const COLORS = ['#f59e0b','#7c6af7','#3b82f6','#10b981','#ef4444','#ec4899','#fbbf24','#a78bfa'];
const particles = Array.from({ length: 140 }, () => ({
x: Math.random() * canvas.width, y: Math.random() * -canvas.height * 0.4,
r: 5 + Math.random() * 7, d: 2 + Math.random() * 3,
color: COLORS[Math.floor(Math.random() * COLORS.length)],
tilt: Math.random() * 12 - 6, tiltSpeed: (Math.random() - 0.5) * 0.2,
spin: (Math.random() - 0.5) * 0.15, angle: Math.random() * Math.PI * 2,
shape: Math.random() > 0.5 ? 'rect' : 'circle'
}));
let frame, elapsed = 0;
const MAX = 180;
function draw() {
ctx.clearRect(0, 0, canvas.width, canvas.height);
particles.forEach(p => {
ctx.save();
ctx.translate(p.x, p.y);
ctx.rotate(p.angle);
ctx.fillStyle = p.color;
ctx.globalAlpha = Math.max(0, 1 - elapsed / MAX);
if (p.shape === 'rect') { ctx.fillRect(-p.r/2, -p.r/2, p.r, p.r * 0.6); }
else { ctx.beginPath(); ctx.arc(0, 0, p.r/2, 0, Math.PI*2); ctx.fill(); }
ctx.restore();
p.y += p.d + 1; p.x += Math.sin(p.angle) * 1.5;
p.tilt += p.tiltSpeed; p.angle += p.spin;
});
elapsed++;
if (elapsed < MAX) { frame = requestAnimationFrame(draw); }
else { ctx.clearRect(0, 0, canvas.width, canvas.height); }
}
cancelAnimationFrame(frame); elapsed = 0; draw();
}
const GUIDE_STEPS = [
{
icon: '👋',
title: 'Welcome to BachelorPulse!',
body: `This short tour will show you exactly how to use the app — step by step. It only takes 30 seconds!
<div class="tip"><span class="tip-icon">💡</span>You can reopen this guide any time from the <strong>☰ Menu</strong> → How to Use.</div>`
},
{
icon: '🏫',
title: 'Step 1 — Pick Your Class',
body: `The first screen shows <strong>Class 6 to 10</strong>. Tap the card that matches your current class.
<div class="tip"><span class="tip-icon">📌</span>All content is based on the official <strong>NCERT syllabus</strong>, so it perfectly matches your school textbooks.</div>`
},
{
icon: '📘',
title: 'Step 2 — Choose a Subject',
body: `After selecting your class, choose one of three subjects:<br><br>
🔬 <strong>Science</strong> — Biology, Physics, Chemistry<br>
➗ <strong>Mathematics</strong> — Concepts, Problems, Formulas<br>
🌍 <strong>Social Science</strong> — History, Geography, Civics`
},
{
icon: '📑',
title: 'Step 3 — Select a Chapter',
body: `You will see all chapters for your subject. Tap any chapter to continue.
<div class="tip"><span class="tip-icon">⭐</span>Tap <strong>"All Chapters"</strong> (the golden card at the top) to get mixed questions from every chapter at once — great for full revision!</div>`
},
{
icon: '⚡',
title: 'Step 4 — What Do You Want to Do?',
body: `You have <strong>three modes</strong> to choose from:<br><br>
📝 <strong>MCQ</strong> — Take a multiple-choice quiz and test yourself.<br>
✅ <strong>Solution</strong> — Read step-by-step solved answers.<br>
📚 <strong>Learn</strong> — Study short notes or a visual mind map.`
},
{
icon: '📝',
title: 'Step 5 — Taking an MCQ Quiz',
body: `If you chose MCQ, first select how many questions you want — <strong>10, 25, 50, or 100</strong>. Questions are picked randomly, so every quiz is different!
<div class="tip"><span class="tip-icon">🎯</span>Use the <strong>question grid</strong> at the top to jump between questions. Green = answered, Grey = skipped.</div>`
},
{
icon: '📊',
title: 'Step 6 — Your Quiz Results',
body: `After you submit, you'll see your <strong>score, percentage, and a full review</strong> of every question.<br><br>
For each question you can tap <strong>💡 View Explanation</strong> to read the solution from your study material.
<div class="tip"><span class="tip-icon">🔄</span>Hit <strong>Try Again</strong> to retake the same chapter with a fresh set of random questions!</div>`
},
{
icon: '🧠',
title: 'Step 7 — Learn Mode',
body: `In <strong>Learn</strong> mode you get two options:<br><br>
📋 <strong>Short Note</strong> — A concise bullet-point summary, perfect for last-minute revision.<br>
🧠 <strong>Mind Map</strong> — A visual diagram connecting all key topics. Tap the image to <strong>zoom in</strong> and read every detail clearly.`
},
{
icon: '✅',
title: 'Step 8 — Mark Chapters Done',
body: `At the bottom of every Solution, Short Note, or Mind Map page, there is a <strong>"Mark Chapter as Completed"</strong> checkbox. Tick it to track which chapters you have already studied.
<div class="tip"><span class="tip-icon">💾</span>Your progress is saved on this device automatically — no account needed!</div>`
},
{
icon: '📬',
title: 'Need Help or Found a Bug?',
body: `Scroll to the bottom of any page to find the <strong>footer links</strong>:<br><br>
📖 <strong>About</strong> — Learn what BachelorPulse is all about.<br>
🔒 <strong>Privacy</strong> — See how your data is handled.<br>
📬 <strong>Contact</strong> — Email us with suggestions or bug reports.
<div class="tip"><span class="tip-icon">🚀</span>We read every email! If a chapter is missing, just let us know your class, subject, and chapter name.</div>`
},
{
icon: '🏆',
title: "You're All Set!",
body: `You now know everything you need to use BachelorPulse like a pro. Go ahead and start your first quiz — good luck! 🎉
<div class="tip"><span class="tip-icon">☰</span>Remember: open the <strong>Menu</strong> → How to Use anytime to revisit this guide.</div>`
}
];
let guideIdx = 0;
function openGuide() {
guideIdx = 0;
renderGuideStep();
document.getElementById('guideOverlay').classList.add('open');
document.body.style.overflow = 'hidden';
}
function closeGuide() {
document.getElementById('guideOverlay').classList.remove('open');
document.body.style.overflow = '';
}
function guideStep(dir) {
guideIdx = Math.max(0, Math.min(GUIDE_STEPS.length - 1, guideIdx + dir));
renderGuideStep();
}
function renderGuideStep() {
const s = GUIDE_STEPS[guideIdx];
const total = GUIDE_STEPS.length;
const isLast = guideIdx === total - 1;
const isFirst = guideIdx === 0;
document.getElementById('guideIcon').textContent = s.icon;
document.getElementById('guideTitle').textContent = s.title;
document.getElementById('guideBody').innerHTML = s.body;
document.getElementById('guideProgress').textContent = `Step ${guideIdx + 1} of ${total}`;
const dots = document.getElementById('guideDots');
dots.innerHTML = GUIDE_STEPS.map((_,i) =>
`<div class="guide-dot ${i===guideIdx?'active':i<guideIdx?'done':''}"></div>`
).join('');
const prev = document.getElementById('guidePrev');
prev.style.display = isFirst ? 'none' : 'inline-flex';
const next = document.getElementById('guideNext');
if (isLast) {
next.textContent = '🎉 Start Learning!';
next.className = 'guide-btn guide-btn-finish';
next.onclick = closeGuide;
} else {
next.textContent = 'Next →';
next.className = 'guide-btn guide-btn-next';
next.onclick = () => guideStep(1);
}
}
function toggleHamPanel() {
const p=document.getElementById('hamPanel'), o=document.getElementById('hamOverlay');
p.classList.toggle('open'); o.classList.toggle('open');
if (p.classList.contains('open') && typeof BadgeSystem !== 'undefined') {
BadgeSystem.onPanelOpen();
}
}
function closeHamPanel() {
document.getElementById('hamPanel').classList.remove('open');
document.getElementById('hamOverlay').classList.remove('open');
}
const BADGE_IMG_BASE = window.location.protocol === 'file:'
  ? './assets/images/badges/'
  : `${SITE_ROOT}assets/images/badges/`;
function getBadgeImgUrl(badgeId){
  return `${BADGE_IMG_BASE}${encodeURIComponent(String(badgeId || ''))}.png`;
}
const BadgeSystem = (() => {
const STATS_KEY      = 'bp_stats';
const EARNED_KEY     = 'bp_badges';
const SCHEMA_VER_KEY = 'bp_badge_schema_ver';
const BADGE_SCHEMA_VERSION = 2;
const BADGES = [
{ id:'mcq_1',          cat:'MCQ',      icon:'🌱', name:'First Step',     sub:'Complete your first quiz',          req: s => (s.totalMCQ||0) >= 1    },
{ id:'mcq_100',        cat:'MCQ',      icon:'📝', name:'First 100',      sub:'100 MCQs done',                     req: s => (s.totalMCQ||0) >= 100  },
{ id:'mcq_500',        cat:'MCQ',      icon:'✏️', name:'500 Club',       sub:'500 MCQs done',                     req: s => (s.totalMCQ||0) >= 500  },
{ id:'mcq_1k',         cat:'MCQ',      icon:'🎯', name:'1K Champ',       sub:'1,000 MCQs done',                   req: s => (s.totalMCQ||0) >= 1000 },
{ id:'mcq_5k',         cat:'MCQ',      icon:'🚀', name:'5K Legend',      sub:'5,000 MCQs done',                   req: s => (s.totalMCQ||0) >= 5000 },
{ id:'acc_50',         cat:'Accuracy', icon:'🎯', name:'Getting There',  sub:'Score 50%+ in any quiz',            req: s => (s.bestAccuracy||0) >= 50  },
{ id:'acc_80',         cat:'Accuracy', icon:'✅', name:'Sharpshooter',   sub:'Score 80%+ in any quiz',            req: s => (s.bestAccuracy||0) >= 80  },
{ id:'acc_90',         cat:'Accuracy', icon:'🎖️', name:'Excellence',     sub:'Score 90%+ in any quiz',            req: s => (s.bestAccuracy||0) >= 90  },
{ id:'acc_100',        cat:'Accuracy', icon:'🏆', name:'Perfect Score',  sub:'Score 100% in any quiz',            req: s => (s.bestAccuracy||0) >= 100 },
{ id:'acc80_5',        cat:'Accuracy', icon:'💫', name:'Consistent',     sub:'Score 80%+ in 5 quizzes',           req: s => (s.acc80Count||0) >= 5  },
{ id:'acc80_10',       cat:'Accuracy', icon:'🌠', name:'Sharp Mind',     sub:'Score 80%+ in 10 quizzes',          req: s => (s.acc80Count||0) >= 10 },
{ id:'acc90_5',        cat:'Accuracy', icon:'🔬', name:'Precision',      sub:'Score 90%+ in 5 quizzes',           req: s => (s.acc90Count||0) >= 5  },
{ id:'acc90_10',       cat:'Accuracy', icon:'🧠', name:'Mastermind',     sub:'Score 90%+ in 10 quizzes',          req: s => (s.acc90Count||0) >= 10 },
{ id:'acc100_5',       cat:'Accuracy', icon:'💎', name:'Diamond Brain',  sub:'Score 100% in 5 quizzes',           req: s => (s.acc100Count||0) >= 5 },
{ id:'str_1',          cat:'Streak',   icon:'✨', name:'Day One',        sub:'Study for 1 day',                   req: s => (s.bestStreak||0) >= 1  },
{ id:'str_3',          cat:'Streak',   icon:'🔥', name:'On Fire',        sub:'3-day streak',                      req: s => (s.bestStreak||0) >= 3  },
{ id:'str_7',          cat:'Streak',   icon:'⚡', name:'Week Warrior',   sub:'7-day streak',                      req: s => (s.bestStreak||0) >= 7  },
{ id:'str_14',         cat:'Streak',   icon:'🌟', name:'Fortnight Pro',  sub:'14-day streak',                     req: s => (s.bestStreak||0) >= 14 },
{ id:'str_30',         cat:'Streak',   icon:'💎', name:'Iron Scholar',   sub:'30-day streak',                     req: s => (s.bestStreak||0) >= 30 },
{ id:'bm_1',           cat:'Focus',    icon:'🔖', name:'Bookmarker',     sub:'Bookmark 1 question',               req: s => (s.totalBM||0) >= 1     },
{ id:'bm_10',          cat:'Focus',    icon:'📌', name:'Collector',      sub:'Bookmark 10 questions',             req: s => (s.totalBM||0) >= 10    },
{ id:'comeback',       cat:'Special',  icon:'💪', name:'Never Give Up',  sub:'Retake after scoring below 60%',    req: s => !!s.retakeAfterFail     },
{ id:'allsub',         cat:'Special',  icon:'🌍', name:'All-Rounder',    sub:'Practice all 3 subjects',           req: s => (s.subjectsDone||0) >= 3},
{ id:'yt_visit',       cat:'Special',  icon:'▶️', name:'Subscriber',     sub:'Visit BachelorPulse YouTube channel', req: s => !!s.ytVisited          },
{ id:'fbk_short',      cat:'Special',  icon:'💬', name:'Voice Heard',    sub:'Fill the short feedback form',      req: s => !!s.fbkShortFilled      },
{ id:'fbk_long',       cat:'Special',  icon:'📋', name:'Super Reviewer', sub:'Fill the detailed feedback form',   req: s => !!s.fbkLongFilled       },
{ id:'legacy_pioneer', cat:'Special',  icon:'🏛️', name:'OG Pioneer',     sub:'Migrated from the classic BachelorPulse badge era', req: s => !!s.isLegacyUser },
];
const DEFAULT_STATS = () => ({
  totalMCQ:0, bestAccuracy:0, bestStreak:0, currentStreak:0, totalBM:0,
  retakeAfterFail:false, subjectsDone:0, lastAccuracy:0, sessions:0,
  acc80Count:0, acc90Count:0, acc100Count:0,
  ytVisited:false, fbkShortFilled:false, fbkLongFilled:false,
  isLegacyUser:false, badgeSchemaVersion:BADGE_SCHEMA_VERSION
});
function _safeJsonParse(raw, fallback){
  if(!raw || typeof raw !== 'string') return fallback;
  try {
    const parsed = JSON.parse(raw);
    return parsed !== null && parsed !== undefined ? parsed : fallback;
  } catch(e){ return fallback; }
}
function loadStats() {
  const d = _safeJsonParse(localStorage.getItem(STATS_KEY), {});
  return Object.assign(DEFAULT_STATS(), (d && typeof d === 'object' && !Array.isArray(d)) ? d : {});
}
function _resolveLegacyBadgeId(rawKey){
  if(!rawKey || typeof rawKey !== 'string') return '';
  if(rawKey === 'badgeSchemaVersion' || rawKey === '_schemaVersion') return '';
  if(BADGES.some(b => b.id === rawKey)) return rawKey;
  const byIcon = BADGES.find(b => b.icon === rawKey);
  if(byIcon) return byIcon.id;
  const byName = BADGES.find(b => b.name.toLowerCase() === rawKey.trim().toLowerCase());
  if(byName) return byName.id;
  return rawKey;
}
function _normalizeEarnedObject(rawEarned){
  const out = {};
  let hadBadgeEntry = false;
  const now = Date.now();
  if(Array.isArray(rawEarned)){
    rawEarned.forEach(entry => {
      if(typeof entry === 'string'){
        const id = _resolveLegacyBadgeId(entry);
        if(id){ out[id] = now; hadBadgeEntry = true; }
      } else if(entry && typeof entry === 'object'){
        const id = _resolveLegacyBadgeId(entry.id || entry.badgeId || entry.icon || entry.name || '');
        if(id){
          const ts = Number(entry.earnedAt || entry.ts || entry.unlockedAt || 0);
          out[id] = ts > 0 ? ts : now;
          hadBadgeEntry = true;
        }
      }
    });
  } else if(rawEarned && typeof rawEarned === 'object'){
    Object.entries(rawEarned).forEach(([k, v]) => {
      if(k === 'badgeSchemaVersion' || k === '_schemaVersion') return;
      if(!v) return;
      const id = _resolveLegacyBadgeId(k);
      if(!id) return;
      let ts = 0;
      if(typeof v === 'number' && isFinite(v) && v > 0) ts = v;
      else if(typeof v === 'object' && v !== null) ts = Number(v.earnedAt || v.ts || v.unlockedAt || 0);
      out[id] = ts > 0 ? ts : now;
      hadBadgeEntry = true;
    });
  }
  return { normalized: out, hadBadgeEntry };
}
function loadEarned() {
  const raw = _safeJsonParse(localStorage.getItem(EARNED_KEY), {});
  const { normalized } = _normalizeEarnedObject(raw);
  if(raw && typeof raw === 'object' && !Array.isArray(raw) && raw.badgeSchemaVersion){
    normalized.badgeSchemaVersion = Number(raw.badgeSchemaVersion);
  }
  return normalized;
}
function saveStats(s) {
  try { localStorage.setItem(STATS_KEY, JSON.stringify(s)); } catch(e) {}
}
function saveEarned(e) {
  try {
    const payload = Object.assign({}, e, { badgeSchemaVersion: BADGE_SCHEMA_VERSION });
    localStorage.setItem(EARNED_KEY, JSON.stringify(payload));
    localStorage.setItem(SCHEMA_VER_KEY, String(BADGE_SCHEMA_VERSION));
  } catch(err) {}
}
function showToast(badge) {
  let t = document.getElementById('badgeToast');
  if (!t && document.body) {
    t = document.createElement('div');
    t.id = 'badgeToast';
    t.className = 'badge-toast';
    document.body.appendChild(t);
  }
  if (!t) return;
  const imgUrl = getBadgeImgUrl(badge.id);
  t.innerHTML = `<img class="bdg-toast-img" src="${imgUrl}" alt="${badge.name}" onerror="this.style.display='none'" /><span>Badge Unlocked: <strong>${badge.name}</strong>!</span>`;
  t.classList.add('show');
  clearTimeout(t._badgeTimer);
  t._badgeTimer = setTimeout(() => t.classList.remove('show'), 3200);
}
function _backfillStatsFromStorage(stats){
  let changed = false;
  try {
    const subs = JSON.parse(localStorage.getItem('bp_subjects_done') || '[]');
    if(Array.isArray(subs) && subs.length > (stats.subjectsDone || 0)){
      stats.subjectsDone = subs.length; changed = true;
    }
  } catch(e) {}
  try {
    const sd = JSON.parse(localStorage.getItem('bp_strike') || '{}');
    const best = Math.max(sd.high || 0, sd.current || 0);
    if(best > (stats.bestStreak || 0)){ stats.bestStreak = best; changed = true; }
    if((sd.current || 0) !== (stats.currentStreak || 0)){ stats.currentStreak = sd.current || 0; changed = true; }
  } catch(e) {}
  try {
    const bm = JSON.parse(localStorage.getItem('bp_bookmarks') || '[]');
    if(Array.isArray(bm) && bm.length > (stats.totalBM || 0)){ stats.totalBM = bm.length; changed = true; }
  } catch(e) {}
  try {
    const pd = JSON.parse(localStorage.getItem('bp_pd_log') || '[]');
    if(Array.isArray(pd) && pd.length > 0 && !(stats.totalMCQ > 0)){
      let totQ = 0, bestAcc = 0, c80 = 0, c90 = 0, c100 = 0;
      pd.forEach(entry => {
        if(Array.isArray(entry) && entry[1] > 0){
          const q = Number(entry[1]) || 0;
          const c = Number(entry[2]) || 0;
          const acc = Math.round((c / q) * 100);
          totQ += q;
          if(acc > bestAcc) bestAcc = acc;
          if(acc >= 80) c80++;
          if(acc >= 90) c90++;
          if(acc >= 100) c100++;
        }
      });
      if(totQ > 0){
        stats.totalMCQ = totQ;
        stats.sessions = Math.max(stats.sessions || 0, pd.length);
        stats.bestAccuracy = Math.max(stats.bestAccuracy || 0, bestAcc);
        stats.acc80Count = Math.max(stats.acc80Count || 0, c80);
        stats.acc90Count = Math.max(stats.acc90Count || 0, c90);
        stats.acc100Count = Math.max(stats.acc100Count || 0, c100);
        changed = true;
      }
    }
  } catch(e) {}
  return changed;
}
function checkBadges(stats, earned, opts) {
  const silent = !!(opts && opts.silent);
  const workingEarned = Object.assign({}, earned || loadEarned());
  let changed = false;
  const newlyUnlocked = [];
  BADGES.forEach(b => {
    if (!workingEarned[b.id] && b.req(stats)) {
      workingEarned[b.id] = Date.now();
      changed = true;
      newlyUnlocked.push(b);
    }
  });
  if (changed || workingEarned.badgeSchemaVersion !== BADGE_SCHEMA_VERSION) {
    workingEarned.badgeSchemaVersion = BADGE_SCHEMA_VERSION;
    saveEarned(workingEarned);
    updateChip();
    renderBadgeGrid();
  }
  if (!silent && newlyUnlocked.length > 0) {
    newlyUnlocked.forEach((b, idx) => {
      setTimeout(() => showToast(b), 400 + idx * 300);
      setTimeout(() => {
        if (window.BPBadgeUnlock && typeof window.BPBadgeUnlock.queue === 'function') {
          window.BPBadgeUnlock.queue(b);
        }
      }, 250 + idx * 150);
    });
  }
  if ((changed || (opts && opts.forceSync)) && typeof window._bpSyncToCloud === 'function') {
    window._bpSyncToCloud();
  }
  return { changed, newlyUnlocked, earned: workingEarned };
}
function migrateLegacyBadges(opts) {
  const options = opts || {};
  const fromCloud = !!options.fromCloud;
  const cloudData = options.cloudData || null;
  const rawBadges = _safeJsonParse(localStorage.getItem(EARNED_KEY), null);
  const rawStats  = _safeJsonParse(localStorage.getItem(STATS_KEY), null);
  const localVer = Math.max(
    Number(rawBadges && !Array.isArray(rawBadges) ? (rawBadges.badgeSchemaVersion || 0) : 0),
    Number(rawStats && !Array.isArray(rawStats) ? (rawStats.badgeSchemaVersion || 0) : 0),
    (!rawBadges && !rawStats) ? Number(localStorage.getItem(SCHEMA_VER_KEY) || 0) : 0
  );
  const cloudVer = cloudData ? Math.max(
    Number(cloudData.badgeSchemaVersion || 0),
    Number(cloudData.bp_badges && !Array.isArray(cloudData.bp_badges) ? (cloudData.bp_badges.badgeSchemaVersion || 0) : 0),
    Number(cloudData.bp_stats && !Array.isArray(cloudData.bp_stats) ? (cloudData.bp_stats.badgeSchemaVersion || 0) : 0)
  ) : 0;
  const storedVer = fromCloud ? cloudVer : localVer;
  const stats = loadStats();
  const statsBackfilled = _backfillStatsFromStorage(stats);
  const { normalized: earned, hadBadgeEntry } = _normalizeEarnedObject(rawBadges);

  const hasLegacyStats = !!(rawStats && (
    (rawStats.totalMCQ || 0) > 0 || (rawStats.sessions || 0) > 0 ||
    (rawStats.bestAccuracy || 0) > 0 || (rawStats.bestStreak || 0) > 0 ||
    (rawStats.totalBM || 0) > 0 || rawStats.ytVisited ||
    rawStats.fbkShortFilled || rawStats.fbkLongFilled ||
    rawStats.retakeAfterFail || (rawStats.subjectsDone || 0) > 0
  ));
  let hasOtherActivity = false;
  try {
    const pd = JSON.parse(localStorage.getItem('bp_pd_log') || '[]');
    const sd = JSON.parse(localStorage.getItem('bp_strike') || '{}');
    const bm = JSON.parse(localStorage.getItem('bp_bookmarks') || '[]');
    const hasDone = Object.keys(localStorage).some(k => k.startsWith('bp_done_') && localStorage.getItem(k) === '1');
    hasOtherActivity = (Array.isArray(pd) && pd.length > 0) ||
      (sd.high || 0) > 0 || (sd.current || 0) > 0 ||
      (Array.isArray(bm) && bm.length > 0) || hasDone ||
      !!(cloudData && ((cloudData.points || 0) > 0 || (cloudData.streak || 0) > 0));
  } catch(e) {}

  const isCloudLegacyAccount = !!(fromCloud && cloudData && !(Number(cloudData.badgeSchemaVersion || 0) >= BADGE_SCHEMA_VERSION) && !(cloudData.bp_badges && Number(cloudData.bp_badges.badgeSchemaVersion || 0) >= BADGE_SCHEMA_VERSION) && !(cloudData.bp_stats && Number(cloudData.bp_stats.badgeSchemaVersion || 0) >= BADGE_SCHEMA_VERSION));
  const needsMigration = storedVer < BADGE_SCHEMA_VERSION;
  const isLegacyUser = needsMigration && (hadBadgeEntry || hasLegacyStats || hasOtherActivity || isCloudLegacyAccount || !!stats.isLegacyUser);

  let migrated = false;
  if (isLegacyUser) {
    if (!stats.isLegacyUser) { stats.isLegacyUser = true; migrated = true; }
    if (!earned.legacy_pioneer) { earned.legacy_pioneer = Date.now(); migrated = true; }
  }
  if (needsMigration && (hadBadgeEntry || isLegacyUser || fromCloud)) {
    migrated = true;
  }
  if (migrated || statsBackfilled || stats.badgeSchemaVersion !== BADGE_SCHEMA_VERSION) {
    stats.badgeSchemaVersion = BADGE_SCHEMA_VERSION;
    if (hadBadgeEntry || isLegacyUser || fromCloud || statsBackfilled) {
      saveStats(stats);
    }
  }
  if (hadBadgeEntry || isLegacyUser || fromCloud) {
    earned.badgeSchemaVersion = BADGE_SCHEMA_VERSION;
    saveEarned(earned);
  } else {
    try { localStorage.setItem(SCHEMA_VER_KEY, String(BADGE_SCHEMA_VERSION)); } catch(e) {}
  }

  const res = checkBadges(stats, earned, { silent: fromCloud, forceSync: migrated && fromCloud });
  renderBadgeGrid();
  return { migrated, isLegacyUser, earned: res.earned, stats };
}
function recordQuiz(totalQs, correctQs) {
  if (!totalQs || totalQs < 1) return;
  const accuracy = Math.round((correctQs / totalQs) * 100);
  const stats    = loadStats();
  const earned   = loadEarned();
  const prevSessions = stats.sessions || 0;
  const lastAcc  = stats.lastAccuracy || 0;
  stats.totalMCQ     = (stats.totalMCQ    || 0) + totalQs;
  stats.sessions     = prevSessions + 1;
  stats.lastAccuracy = accuracy;
  stats.badgeSchemaVersion = BADGE_SCHEMA_VERSION;
  if (accuracy > (stats.bestAccuracy || 0)) stats.bestAccuracy = accuracy;
  if (accuracy >= 80)  stats.acc80Count  = (stats.acc80Count  || 0) + 1;
  if (accuracy >= 90)  stats.acc90Count  = (stats.acc90Count  || 0) + 1;
  if (accuracy >= 100) stats.acc100Count = (stats.acc100Count || 0) + 1;
  if (prevSessions > 0 && lastAcc < 60) stats.retakeAfterFail = true;
  try {
    const subs = new Set(JSON.parse(localStorage.getItem('bp_subjects_done') || '[]'));
    if (typeof selSubject !== 'undefined' && selSubject) subs.add(selSubject);
    localStorage.setItem('bp_subjects_done', JSON.stringify([...subs]));
    stats.subjectsDone = subs.size;
  } catch(e) {}
  _backfillStatsFromStorage(stats);
  saveStats(stats);
  return BadgeSystem._cb(stats, earned);
}
function syncStreak() {
  try {
    const strData = JSON.parse(localStorage.getItem('bp_strike')) || {};
    const cur  = strData.current || 0;
    const best = strData.high    || 0;
    const stats = loadStats();
    let changed = false;
    if (best > (stats.bestStreak || 0)) { stats.bestStreak = best; changed = true; }
    if (cur  !== (stats.currentStreak || 0)) { stats.currentStreak = cur; changed = true; }
    if (changed) { saveStats(stats); BadgeSystem._cb(stats); }
  } catch(e) {}
}
function updateChip() {  }
function getBadgeProgress(b, s) {
  if (b.id==='mcq_1')    return s.totalMCQ>=1    ? null : `${s.totalMCQ||0}/1`;
  if (b.id==='mcq_100')  return s.totalMCQ>=100  ? null : `${s.totalMCQ||0}/100`;
  if (b.id==='mcq_500')  return s.totalMCQ>=500  ? null : `${s.totalMCQ||0}/500`;
  if (b.id==='mcq_1k')   return s.totalMCQ>=1000 ? null : `${s.totalMCQ||0}/1K`;
  if (b.id==='mcq_5k')   return s.totalMCQ>=5000 ? null : `${s.totalMCQ||0}/5K`;
  if (b.id==='acc_50')   return s.bestAccuracy>=50  ? null : `Best: ${s.bestAccuracy||0}%`;
  if (b.id==='acc_80')   return s.bestAccuracy>=80  ? null : `Best: ${s.bestAccuracy||0}%`;
  if (b.id==='acc_90')   return s.bestAccuracy>=90  ? null : `Best: ${s.bestAccuracy||0}%`;
  if (b.id==='acc_100')  return s.bestAccuracy>=100 ? null : `Best: ${s.bestAccuracy||0}%`;
  if (b.id==='acc80_5')  return s.acc80Count>=5  ? null : `${s.acc80Count||0}/5`;
  if (b.id==='acc80_10') return s.acc80Count>=10 ? null : `${s.acc80Count||0}/10`;
  if (b.id==='acc90_5')  return s.acc90Count>=5  ? null : `${s.acc90Count||0}/5`;
  if (b.id==='acc90_10') return s.acc90Count>=10 ? null : `${s.acc90Count||0}/10`;
  if (b.id==='acc100_5') return s.acc100Count>=5 ? null : `${s.acc100Count||0}/5`;
  if (b.id==='str_1')    return s.bestStreak>=1  ? null : `${s.currentStreak||0}/1 day`;
  if (b.id==='str_3')    return s.bestStreak>=3  ? null : `${s.currentStreak||0}/3 days`;
  if (b.id==='str_7')    return s.bestStreak>=7  ? null : `${s.currentStreak||0}/7 days`;
  if (b.id==='str_14')   return s.bestStreak>=14 ? null : `${s.currentStreak||0}/14 days`;
  if (b.id==='str_30')   return s.bestStreak>=30 ? null : `${s.currentStreak||0}/30 days`;
  if (b.id==='bm_1')     return s.totalBM>=1  ? null : `${s.totalBM||0}/1`;
  if (b.id==='bm_10')    return s.totalBM>=10 ? null : `${s.totalBM||0}/10`;
  return null;
}
function renderBadgeGrid() {
  const grid = document.getElementById('badgeGrid');
  const label = document.getElementById('badgeCountLabel');
  if (!grid) return;
  const earned = loadEarned();
  const stats = loadStats();
  const earnedCount = BADGES.filter(b => !!earned[b.id]).length;
  if (label) label.textContent = `(${earnedCount}/${BADGES.length})`;
  const frag = document.createDocumentFragment();
  BADGES.forEach(b => {
    const isUnlocked = !!earned[b.id];
    const progress = getBadgeProgress(b, stats);
    const progressHtml = (!isUnlocked && progress)
      ? `<span class="bdg-prog">${progress}</span>`
      : '';
    const imgUrl = getBadgeImgUrl(b.id);
    const card = document.createElement('div');
    card.className = 'bdg-card ' + (isUnlocked ? 'unlocked' : 'locked');
    card.title = isUnlocked ? `${b.name}: ${b.sub}` : `Locked — ${b.sub}`;
    card.innerHTML =
      `<div class="bdg-img-wrap">` +
        `<img class="bdg-img" src="${imgUrl}" alt="${b.name}" loading="lazy" />` +
        (isUnlocked ? '' : `<span class="bdg-lock-badge" aria-hidden="true">🔒</span>`) +
      `</div>` +
      `<span class="bdg-name">${b.name}</span>` +
      `<span class="bdg-sub">${b.sub}</span>` +
      progressHtml;
    frag.appendChild(card);
  });
  grid.innerHTML = '';
  grid.appendChild(frag);
}
function onPanelOpen() {
  renderBadgeGrid();
}
function init(opts) {
  updateChip();
  const mig = migrateLegacyBadges(opts);
  syncStreak();
  return mig;
}
return {
  recordQuiz,
  syncStreak,
  onPanelOpen,
  init,
  migrateLegacyBadges,
  getBadgeImgUrl,
  _badges: BADGES,
  _allBadges: () => BADGES,
  _ls: loadStats,
  _ss: saveStats,
  _le: loadEarned,
  _cb: (s, earned) => checkBadges(s, earned || loadEarned())
};
})();
window.BadgeSystem = BadgeSystem;
BadgeSystem.init();
const BookmarkSystem = (() => {
const BM_KEY = 'bp_bookmarks';
const MAX_BM = 200;
function load() { try { return JSON.parse(localStorage.getItem(BM_KEY)) || []; } catch { return []; } }
function save(arr) { try { localStorage.setItem(BM_KEY, JSON.stringify(arr.length > MAX_BM ? arr.slice(-MAX_BM) : arr)); } catch(e) {} }
function _esc(s) { return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
function makeId(t) { let h=0; for(let i=0;i<t.length;i++) h=((h<<5)-h+t.charCodeAt(i))|0; return 'bm_'+Math.abs(h).toString(36); }
function _showToast(msg) {
const t = document.getElementById('bm-toast');
if (!t) return;
t.textContent = msg; t.classList.add('show');
clearTimeout(t._timer); t._timer = setTimeout(() => t.classList.remove('show'), 2000);
}
function _updateHamCount() {
const el = document.getElementById('bmHamCount');
if (!el) return;
const n = load().length;
el.textContent = n; el.style.display = n > 0 ? 'inline' : 'none';
}
function toggle(idx) {
const q = questions[idx];
const ua = (userAnswers && userAnswers[idx] !== undefined) ? userAnswers[idx] : null;
const id = makeId(q.question);
const list = load();
const pos = list.findIndex(b => b.id === id);
if (pos !== -1) {
list.splice(pos, 1); save(list); _showToast('Bookmark removed');
} else {
const chapter = (typeof selChapter !== 'undefined' && selChapter && selChapter !== '__ALL__')
? selChapter.replace(/^Chapter\s*\d+:\s*/i,'').slice(0,40)
: (typeof selSubject !== 'undefined' ? (selSubject||'') : '');
list.push({ id, question: q.question, options: q.options, correct: q.correct, userAnswer: ua, chapter, ts: Date.now() });
save(list); _showToast('🔖 Bookmarked!');
try{if(typeof BadgeSystem!=='undefined'){const _bs=BadgeSystem._ls();_bs.totalBM=load().length;BadgeSystem._ss(_bs);BadgeSystem._cb(_bs);}}catch(e){}
}
if (typeof window._bpSyncToCloud === 'function') window._bpSyncToCloud();
const qcard = document.getElementById('optCont')?.closest('.qcard') || document.querySelector('.qcard');
if (qcard) { const btn = qcard.querySelector('.bm-btn'); if (btn) { const saved = load().some(b=>b.id===id); btn.textContent = saved?'🔖 Bookmarked':'🔖 Bookmark'; btn.classList.toggle('saved',saved); } }
_updateHamCount();
}
function isSaved(q) { return load().some(b => b.id === makeId(q.question)); }
function updateAnswers() {
if (!questions?.length) return;
const list = load(); let changed = false;
questions.forEach((q,idx) => {
const pos = list.findIndex(b => b.id === makeId(q.question));
if (pos !== -1 && userAnswers) { const ua = userAnswers[idx]??null; if (list[pos].userAnswer !== ua) { list[pos].userAnswer = ua; changed = true; } }
});
if (changed) save(list);
}
function _renderList() {
const list = load();
const count = document.getElementById('bmCount');
const listEl = document.getElementById('bmList');
if (!listEl) return;
if (count) count.innerHTML = `<span>${list.length}</span> bookmark${list.length!==1?'s':''}`;
if (!list.length) { listEl.innerHTML = `<div class="bm-empty"><span class="big">🔖</span><p>No bookmarks yet.<br>Tap <strong>🔖 Bookmark</strong> on any question.</p></div>`; return; }
const frag = document.createDocumentFragment();
list.forEach(b => {
const isCorrect = b.userAnswer!==null && b.userAnswer===b.correct;
const isWrong   = b.userAnswer!==null && b.userAnswer!==b.correct;
const cardClass = isCorrect?'correct':isWrong?'wrong':'unanswered';
const tagClass  = isCorrect?'c':isWrong?'w':'';
const tagLabel  = isCorrect?'✅ Correct':isWrong?'❌ Wrong':'⬜ Skipped';
const yourPill  = b.userAnswer===null
? `<span class="bm-pill your-u">Not Answered</span>`
: `<span class="bm-pill ${isCorrect?'your-c':'your-w'}">${isCorrect?'✔':'✘'} ${LABELS[b.userAnswer]||'?'}) ${_esc(b.options?.[b.userAnswer]||'')}</span>`;
const corrPill  = `<span class="bm-pill correct-ans">✔ ${LABELS[b.correct]||'?'}) ${_esc(b.options?.[b.correct]||'')}</span>`;
const card = document.createElement('div');
card.className = `bm-card ${cardClass}`;
card.innerHTML = `<div class="bm-card-meta"><span class="bm-tag ${tagClass}">${tagLabel}</span>${b.chapter?`<span class="bm-tag">${_esc(b.chapter)}</span>`:''}</div><div class="bm-q-text">${_esc(b.question)}</div><div class="bm-ans-row">${yourPill}${corrPill}</div><div class="bm-actions"><button class="bm-action-btn remove">🗑️ Remove</button></div>`;
card.querySelector('.bm-action-btn.remove').addEventListener('click', () => {
save(load().filter(x=>x.id!==b.id)); _updateHamCount();
card.style.transition='opacity .18s'; card.style.opacity='0';
setTimeout(()=>_renderList(),200);
});
frag.appendChild(card);
});
listEl.innerHTML=''; listEl.appendChild(frag);
}
function open() {
const ov = document.getElementById('bm-overlay');
if (!ov) return;
ov.style.display='block'; requestAnimationFrame(()=>ov.classList.add('open'));
document.body.style.overflow='hidden'; _renderList(); _updateHamCount();
}
function close() {
const ov = document.getElementById('bm-overlay');
if (!ov) return;
ov.classList.remove('open');
setTimeout(()=>{ if(!ov.classList.contains('open')) ov.style.display=''; },320);
document.body.style.overflow='';
}
function _refreshUI() { _renderList(); _updateHamCount(); }
const ov = document.getElementById('bm-overlay');
if (ov) ov.addEventListener('click', e => { if(e.target===ov) close(); });
_updateHamCount();
return { toggle, isSaved, open, close, remove:(id)=>{save(load().filter(b=>b.id!==id));_updateHamCount();}, updateAnswers, _refreshUI };
})();
const PerfDash = (() => {
const LOG_KEY  = 'bp_pd_log';
const TIME_KEY = 'bp_pd_time';
function loadLog()  { try { return JSON.parse(localStorage.getItem(LOG_KEY))  || []; } catch { return []; } }
function loadTime() { try { return JSON.parse(localStorage.getItem(TIME_KEY)) || {}; } catch { return {}; } }
function saveLog(a) {
if (a.length > 500) a = a.slice(-500);
localStorage.setItem(LOG_KEY, JSON.stringify(a));
}
function saveTime(t) { localStorage.setItem(TIME_KEY, JSON.stringify(t)); }
function todayStr() { return new Date().toISOString().slice(0,10); }
function weekStart() {
const d = new Date();
d.setDate(d.getDate() - d.getDay());
return d.toISOString().slice(0,10);
}
let _quizStartTime = 0;
function quizStart() { _quizStartTime = Date.now(); }
function recordSession(total, correct, chapterKey) {
const elapsed = _quizStartTime ? Math.round((Date.now() - _quizStartTime) / 1000) : 0;
_quizStartTime = 0;
const log = loadLog();
log.push([Date.now(), total, correct, chapterKey || '', elapsed]);
saveLog(log);
const t   = loadTime();
const tod = todayStr();
const ws  = weekStart();
if (t.today !== tod)    { t.today = tod; t.todaySec = 0; }
if (t.weekStart !== ws) { t.weekStart = ws; t.weekSec = 0; }
t.todaySec  = (t.todaySec  || 0) + elapsed;
t.weekSec   = (t.weekSec   || 0) + elapsed;
saveTime(t);
}
function calcStats(log) {
let totalQ = 0, totalC = 0;
log.forEach(e => { totalQ += e[1]; totalC += e[2]; });
const acc = totalQ ? Math.round(totalC / totalQ * 100) : 0;
let streak = 0, bestStreak = 0;
try {
const sd = JSON.parse(localStorage.getItem('bp_strike')) || {};
streak = sd.current || 0; bestStreak = sd.high || 0;
} catch {}
return { totalQ, totalC, acc, streak, bestStreak };
}
function last7Days(log) {
const days = [];
const now = new Date();
const dow = now.getDay(); // 0=Sun,1=Mon...6=Sat
const daysToMon = dow === 0 ? 6 : dow - 1;
const monday = new Date(now);
monday.setDate(now.getDate() - daysToMon);
const LABELS = ['Mo','Tu','We','Th','Fr','Sa','Su'];
for (let i = 0; i < 7; i++) {
const d = new Date(monday);
d.setDate(monday.getDate() + i);
const ds = d.toISOString().slice(0,10);
const label = LABELS[i];
let q = 0, c = 0;
log.forEach(e => {
if (new Date(e[0]).toISOString().slice(0,10) === ds) { q += e[1]; c += e[2]; }
});
days.push({ ds, label, q, c, acc: q ? Math.round(c/q*100) : 0 });
}
return days;
}
function last30Days(log) {
const weeks = [];
for (let w = 3; w >= 0; w--) {
const endOffset   = w * 7;
const startOffset = endOffset + 6;
const endDate   = new Date(); endDate.setDate(endDate.getDate() - endOffset);
const startDate = new Date(); startDate.setDate(startDate.getDate() - startOffset);
const endDs   = endDate.toISOString().slice(0,10);
const startDs = startDate.toISOString().slice(0,10);
let q = 0, c = 0;
log.forEach(e => {
const ds = new Date(e[0]).toISOString().slice(0,10);
if (ds >= startDs && ds <= endDs) { q += e[1]; c += e[2]; }
});
const wkNum = 4 - w;
weeks.push({
label: `Wk${wkNum}`,
sublabel: startDate.toLocaleDateString('en-IN',{day:'numeric',month:'short'}) + '–' + endDate.toLocaleDateString('en-IN',{day:'numeric',month:'short'}),
q, c, acc: q ? Math.round(c/q*100) : 0
});
}
return weeks;
}
function monthlyStats(weeks) {
const totalQ = weeks.reduce((s,w) => s+w.q, 0);
const totalC = weeks.reduce((s,w) => s+w.c, 0);
const activeDays = (() => {
const log = loadLog();
const cutoff = new Date(); cutoff.setDate(cutoff.getDate()-30);
const set = new Set();
log.forEach(e => { if (e[0] > cutoff.getTime()) set.add(new Date(e[0]).toISOString().slice(0,10)); });
return set.size;
})();
return { totalQ, totalC, acc: totalQ ? Math.round(totalC/totalQ*100) : 0, activeDays };
}
function chapterStats(log) {
const map = {};
log.forEach(e => {
const k = e[3] || 'General';
if (!map[k]) map[k] = { q:0, c:0 };
map[k].q += e[1]; map[k].c += e[2];
});
return Object.entries(map)
.map(([name, v]) => ({ name, q:v.q, c:v.c, acc: v.q ? Math.round(v.c/v.q*100) : 0 }))
.sort((a,b) => b.q - a.q)
.slice(0, 12);
}
function fmtTime(sec) {
if (!sec) return '0m';
const h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60);
return h > 0 ? `${h}h ${m}m` : `${m}m`;
}
function buildInsights(log, days, stats) {
const msgs = [];
if (stats.streak === 0)
msgs.push({ type:'warn', icon:'⚠️', text:'You have no active streak. Attempt a quiz today to start one!' });
else if (stats.streak >= 7)
msgs.push({ type:'good', icon:'🔥', text:`${stats.streak}-day streak! You're on fire. Keep it going!` });
else
msgs.push({ type:'info', icon:'📅', text:`${stats.streak}-day streak active. Come back tomorrow to keep it alive!` });
const todayEntry = days[days.length - 1];
if (todayEntry.q >= 50)
msgs.push({ type:'good', icon:'💪', text:`You solved ${todayEntry.q} MCQs today. Incredible dedication!` });
else if (todayEntry.q > 0)
msgs.push({ type:'info', icon:'📝', text:`${todayEntry.q} MCQs done today. Aim for 25+ to build strong habits.` });
else
msgs.push({ type:'warn', icon:'😴', text:"No MCQs today yet. Even 10 questions keeps the momentum going!" });
const weekQ = days.reduce((s,d) => s + d.q, 0);
const prevWeekQ = (() => {
let s = 0;
for (let i = 7; i < 14; i++) {
const d = new Date(); d.setDate(d.getDate() - i);
const ds = d.toISOString().slice(0,10);
log.forEach(e => { if (new Date(e[0]).toISOString().slice(0,10) === ds) s += e[1]; });
}
return s;
})();
if (weekQ > prevWeekQ && prevWeekQ > 0)
msgs.push({ type:'good', icon:'📈', text:`This week: ${weekQ} MCQs vs last week: ${prevWeekQ}. Great improvement!` });
else if (weekQ < prevWeekQ && prevWeekQ > 0)
msgs.push({ type:'warn', icon:'📉', text:`This week: ${weekQ} MCQs vs last week: ${prevWeekQ}. Try to beat last week!` });
if (stats.acc >= 90)
msgs.push({ type:'good', icon:'🎯', text:`${stats.acc}% overall accuracy. You're mastering the material!` });
else if (stats.acc >= 70)
msgs.push({ type:'info', icon:'✅', text:`${stats.acc}% accuracy. Good! Focus on weak chapters to push above 80%.` });
else if (stats.acc > 0)
msgs.push({ type:'warn', icon:'📚', text:`${stats.acc}% accuracy. Review your solutions and try shorter quizzes first.` });
const activeDays = days.filter(d => d.q > 0).length;
if (activeDays >= 6)
msgs.push({ type:'good', icon:'🌟', text:`Active ${activeDays}/7 days this week. Near-perfect consistency!` });
else if (activeDays >= 3)
msgs.push({ type:'info', icon:'📆', text:`Active ${activeDays}/7 days. Try to practice every day for best results.` });
return msgs;
}
function svgLineGraph(data, labelKey, valueKey, color, title) {
const W=300,H=90,PL=28,PR=8,PT=8,PB=22;
const vals = data.map(d=>d[valueKey]);
const max = Math.max(...vals,1);
const xs = data.map((_,i)=>PL + i*(W-PL-PR)/(data.length-1||1));
const ys = vals.map(v=>PT + (1-v/max)*(H-PT-PB));
const pts = xs.map((x,i)=>x+','+ys[i]).join(' ');
const area = `M${xs[0]},${H-PB} `+xs.map((x,i)=>`L${x},${ys[i]}`).join(' ')+` L${xs[xs.length-1]},${H-PB} Z`;
const dots = xs.map((x,i)=>`<circle cx="${x}" cy="${ys[i]}" r="3.5" fill="${color}" stroke="#0f1724" stroke-width="1.5">
<title>${data[i][labelKey]}: ${vals[i]}</title></circle>`).join('');
const labels = data.map((d,i)=>`<text x="${xs[i]}" y="${H-2}" text-anchor="middle" font-size="7" fill="#7a8fa8">${d[labelKey]}</text>`).join('');
const yticks = [0,Math.round(max/2),max].map(v=>{
const y=PT+(1-v/max)*(H-PT-PB);
return `<text x="${PL-3}" y="${y+2.5}" text-anchor="end" font-size="6.5" fill="#5a6e88">${v}</text>
<line x1="${PL}" y1="${y}" x2="${W-PR}" y2="${y}" stroke="rgba(255,255,255,.05)" stroke-width="0.7"/>`;
}).join('');
return `<div class="pd-card-title">${title}</div>
<svg viewBox="0 0 ${W} ${H}" style="width:100%;height:auto;display:block;margin-bottom:4px" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="lg${color.replace('#','')}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0%" stop-color="${color}" stop-opacity="0.35"/>
<stop offset="100%" stop-color="${color}" stop-opacity="0.03"/>
</linearGradient></defs>
${yticks}
<path d="${area}" fill="url(#lg${color.replace('#','')})" />
<polyline points="${pts}" fill="none" stroke="${color}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
${dots}
${labels}
</svg>`;
}
function barChart(data, colorClass, labelKey, valueKey, unit) {
const max = Math.max(...data.map(d => d[valueKey]), 1);
const bars = data.map(d => {
const pct = Math.round(d[valueKey] / max * 100);
const cls = d[valueKey] > 0 ? colorClass : 'empty';
return `<div class="pd-bar-wrap">
<div class="pd-bar-val">${d[valueKey]}${unit||''}</div>
<div class="pd-bar ${cls}" style="height:${Math.max(pct,3)}%"></div>
<div class="pd-bar-lbl">${d[labelKey]}</div>
</div>`;
}).join('');
return `<div class="pd-bar-row">${bars}</div>`;
}
function renderOverview(log, days, stats) {
document.getElementById('pdStatCards').innerHTML = `
<div class="pd-stat"><div class="pd-stat-val">${stats.totalQ.toLocaleString()}</div><div class="pd-stat-lbl">MCQs Attempted</div></div>
<div class="pd-stat green"><div class="pd-stat-val">${stats.totalC.toLocaleString()}</div><div class="pd-stat-lbl">Correct</div></div>
<div class="pd-stat blue"><div class="pd-stat-val">${stats.acc}%</div><div class="pd-stat-lbl">Accuracy</div></div>
<div class="pd-stat"><div class="pd-stat-val">${stats.streak}🔥</div><div class="pd-stat-lbl">Current Streak</div></div>
<div class="pd-stat pink"><div class="pd-stat-val">${stats.bestStreak}</div><div class="pd-stat-lbl">Best Streak</div></div>
<div class="pd-stat blue"><div class="pd-stat-val">${days.filter(d=>d.q>0).length}/7</div><div class="pd-stat-lbl">Active Days</div></div>`;
const dots = days.map(d =>
`<div class="pd-dot ${d.q>0?'active':'inactive'}">
<div class="pd-dot-day">${d.label}</div>
<div class="pd-dot-count">${d.q>0?d.q:'–'}</div>
</div>`).join('');
document.getElementById('pdConsistency').innerHTML =
`<div class="pd-card-title">📅 This Week (Mon–Sun)</div><div class="pd-dot-row">${dots}</div>`;
const t = loadTime();
document.getElementById('pdTimeCard').innerHTML =
`<div class="pd-card-title">⏱️ Time Spent</div>
<div class="pd-time-row">
<div class="pd-time-pill"><div class="pd-time-val">${fmtTime(t.todaySec||0)}</div><div class="pd-time-lbl">Today</div></div>
<div class="pd-time-pill"><div class="pd-time-val">${fmtTime(t.weekSec||0)}</div><div class="pd-time-lbl">This Week</div></div>
</div>`;
const lineData = days.map(d=>({label:d.label, q:d.q, time:d.timeSec||0}));
document.getElementById('pdOverviewGraph').innerHTML =
svgLineGraph(lineData,'label','q','#f59e0b','📈 MCQs Attempted — This Week');
}
function renderWeekly(days) {
document.getElementById('pdWeeklyBar').innerHTML =
svgLineGraph(days,'label','q','#3b82f6','📊 MCQs Attempted Per Day — This Week');
document.getElementById('pdAccuracyBar').innerHTML =
barChart(days, 'green', 'label', 'acc', '%')+"<div class='pd-card-title' style='margin-top:4px'>🎯 Accuracy Per Day (%)</div>";
}
function renderMonthly(log) {
const weeks = last30Days(log);
const ms    = monthlyStats(weeks);
document.getElementById('pdMonthlyBar').innerHTML =
`<div class="pd-card-title">📅 MCQs Per Week — Last 30 Days</div>` +
barChart(weeks, 'accent', 'label', 'q', '') +
`<div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:6px;">` +
weeks.map(w => `<div style="flex:1;font-size:.58rem;color:var(--muted);text-align:center;min-width:0;">${w.sublabel}</div>`).join('') +
`</div>`;
document.getElementById('pdMonthlyAcc').innerHTML =
`<div class="pd-card-title">🎯 Accuracy Per Week (%)</div>` +
barChart(weeks, 'green', 'label', 'acc', '%');
document.getElementById('pdMonthlyStats').innerHTML =
`<div class="pd-card-title">📋 30-Day Summary</div>
<div class="pd-stats-row" style="grid-template-columns:repeat(2,1fr);">
<div class="pd-stat"><div class="pd-stat-val">${ms.totalQ.toLocaleString()}</div><div class="pd-stat-lbl">MCQs Done</div></div>
<div class="pd-stat green"><div class="pd-stat-val">${ms.acc}%</div><div class="pd-stat-lbl">Avg Accuracy</div></div>
<div class="pd-stat blue"><div class="pd-stat-val">${ms.activeDays}</div><div class="pd-stat-lbl">Active Days</div></div>
<div class="pd-stat pink"><div class="pd-stat-val">${ms.totalC.toLocaleString()}</div><div class="pd-stat-lbl">Correct Answers</div></div>
</div>`;
}
function renderChapters(log) {
const chs = chapterStats(log);
if (!chs.length) {
document.getElementById('pdChapterList').innerHTML =
`<div class="pd-card-title">📚 Chapter Performance</div><div class="pd-empty"><span class="big">📖</span>No chapter data yet. Attempt some MCQs!</div>`;
return;
}
const weak = chs.filter(c => c.acc < 60 && c.q >= 5);
const strong = chs.filter(c => c.acc >= 80 && c.q >= 5);
let html = `<div class="pd-card-title">📚 Chapter Performance</div>`;
if (weak.length)
html += `<div class="pd-insight warn" style="margin-bottom:10px"><span class="pd-insight-icon">⚠️</span><div><strong>Focus more on:</strong> ${weak.slice(0,3).map(c=>c.name).join(', ')}</div></div>`;
if (strong.length)
html += `<div class="pd-insight good" style="margin-bottom:10px"><span class="pd-insight-icon">⭐</span><div><strong>Strong areas:</strong> ${strong.slice(0,3).map(c=>c.name).join(', ')}</div></div>`;
chs.forEach(c => {
const color = c.acc >= 80 ? '#10b981' : c.acc >= 50 ? '#f59e0b' : '#ef4444';
html += `<div class="pd-ch-item">
<div class="pd-ch-name" title="${c.name}">${c.name}</div>
<div class="pd-ch-bar-wrap"><div class="pd-ch-bar" style="width:${c.acc}%;background:${color}"></div></div>
<div class="pd-ch-pct" style="color:${color}">${c.acc}%</div>
<div class="pd-stat-lbl" style="min-width:28px;text-align:right">${c.q}q</div>
</div>`;
});
document.getElementById('pdChapterList').innerHTML = html;
}
function renderInsights(log, days, stats) {
const insights = buildInsights(log, days, stats);
const html = insights.map(m =>
`<div class="pd-insight ${m.type==='warn'?'warn':m.type==='good'?'good':''}">
<span class="pd-insight-icon">${m.icon}</span>
<div>${m.text}</div>
</div>`).join('');
document.getElementById('pdInsightsList').innerHTML = html ||
`<div class="pd-empty"><span class="big">💡</span>Attempt some quizzes to generate insights!</div>`;
}
let _cachedData = null;
function tab(btn, id) {
document.querySelectorAll('.pd-tab').forEach(t => t.classList.remove('active'));
document.querySelectorAll('.pd-panel').forEach(p => p.classList.remove('active'));
btn.classList.add('active');
document.getElementById('pd-panel-' + id).classList.add('active');
if (_cachedData) renderTab(id, _cachedData);
}
function renderTab(id, data) {
if      (id === 'overview')  renderOverview(data.log, data.days, data.stats);
else if (id === 'weekly')    renderWeekly(data.days);
else if (id === 'monthly')   renderMonthly(data.log);
else if (id === 'chapters')  renderChapters(data.log);
else if (id === 'insights')  renderInsights(data.log, data.days, data.stats);
}
function open() {
const overlay = document.getElementById('pdOverlay');
overlay.classList.add('open');
document.body.style.overflow = 'hidden';
requestAnimationFrame(() => {
const log   = loadLog();
const days  = last7Days(log);
const stats = calcStats(log);
_cachedData = { log, days, stats };
const activeTab = document.querySelector('.pd-tab.active');
const tabId = activeTab ? activeTab.dataset.tab : 'overview';
renderTab(tabId, _cachedData);
});
}
function close() {
document.getElementById('pdOverlay').classList.remove('open');
document.body.style.overflow = '';
_cachedData = null;
}
document.getElementById('pdOverlay').addEventListener('click', function(e) {
if (e.target === this) close();
});
return { open, close, tab, recordSession, quizStart };
})();

/* inline block extracted from BP_clean-2.html */
(function(){
  function initFB(){
    window.FeedbackSystem = (() => {
function open() {
const overlay = document.getElementById('fbkOverlay');
if (!overlay) return;
overlay.classList.add('open');
document.body.style.overflow = 'hidden';
}
function close() {
const overlay = document.getElementById('fbkOverlay');
if (!overlay) return;
overlay.classList.remove('open');
document.body.style.overflow = '';
}
function recordClick(type) {
const banner = document.getElementById('fbkBanner');
if (banner) { banner.style.opacity = '0'; setTimeout(()=>{ banner.style.display='none'; }, 300); }
try {
  if (typeof BadgeSystem !== 'undefined') {
    var s = BadgeSystem._ls();
    if (type === 'short' && !s.fbkShortFilled) { s.fbkShortFilled = true; BadgeSystem._ss(s); BadgeSystem._cb(s); }
    if (type === 'long'  && !s.fbkLongFilled)  { s.fbkLongFilled  = true; BadgeSystem._ss(s); BadgeSystem._cb(s); }
  }
} catch(e) {}
}
return { open, close, recordClick };
})();
  }
  if('requestIdleCallback' in window){
    requestIdleCallback(initFB, {timeout:500});
  } else {
    setTimeout(initFB, 50);
  }
})();

/* inline block extracted from BP_clean-2.html */
(function(){
  var ACCESS_KEY = 'a4ea2a83-10f2-473c-ba41-f21e6b4ec004';
  var btn   = document.getElementById('rprtFab');
  var toast = document.getElementById('rprtToast');
  var _t;
  function showToast(msg, isErr){
    clearTimeout(_t);
    toast.textContent = msg;
    toast.style.borderColor = isErr ? 'rgba(239,68,68,.5)' : 'rgba(16,185,129,.5)';
    toast.style.color        = isErr ? '#fca5a5' : '#6ee7b7';
    toast.classList.add('show');
    _t = setTimeout(function(){ toast.classList.remove('show'); }, 3500);
  }
  function toPlainText(value){
    var helper = document.createElement('div');
    helper.innerHTML = String(value == null ? '' : value);
    return (helper.textContent || helper.innerText || '').trim();
  }
  function getClientInfo(){
    var ua = navigator.userAgent || '';
    var browser = 'Unknown browser';
    var os = 'Unknown OS';
    var device = /Mobile|Android|iPhone|iPad|iPod/i.test(ua) ? 'Mobile/Tablet' : 'Desktop';
    var browserMatch = ua.match(/EdgA?\/([\d.]+)/i)
      || ua.match(/OPR\/([\d.]+)/i)
      || ua.match(/CriOS\/([\d.]+)/i)
      || ua.match(/Chrome\/([\d.]+)/i)
      || ua.match(/FxiOS\/([\d.]+)/i)
      || ua.match(/Firefox\/([\d.]+)/i)
      || ua.match(/Version\/([\d.]+).*Safari/i);
    if(/EdgA?\//i.test(ua)) browser = 'Microsoft Edge ' + (browserMatch?.[1] || '');
    else if(/OPR\//i.test(ua)) browser = 'Opera ' + (browserMatch?.[1] || '');
    else if(/CriOS\//i.test(ua)) browser = 'Chrome iOS ' + (browserMatch?.[1] || '');
    else if(/Chrome\//i.test(ua)) browser = 'Google Chrome ' + (browserMatch?.[1] || '');
    else if(/FxiOS\//i.test(ua)) browser = 'Firefox iOS ' + (browserMatch?.[1] || '');
    else if(/Firefox\//i.test(ua)) browser = 'Firefox ' + (browserMatch?.[1] || '');
    else if(/Safari\//i.test(ua)) browser = 'Safari ' + (browserMatch?.[1] || '');
    var android = ua.match(/Android\s([\d.]+)/i);
    var ios = ua.match(/OS\s([\d_]+)/i);
    var windows = ua.match(/Windows NT\s([\d.]+)/i);
    if(android) os = 'Android ' + android[1];
    else if(/iPhone|iPad|iPod/i.test(ua)) os = 'iOS ' + (ios?.[1] || '').replace(/_/g,'.');
    else if(windows) os = 'Windows ' + windows[1];
    else if(/Mac OS X/i.test(ua)) os = 'macOS';
    else if(/Linux/i.test(ua)) os = 'Linux';
    if(/Android/i.test(ua)) device = /Mobile/i.test(ua) ? 'Android phone' : 'Android tablet';
    else if(/iPhone/i.test(ua)) device = 'iPhone';
    else if(/iPad/i.test(ua)) device = 'iPad';
    var connection = navigator.connection || navigator.mozConnection || navigator.webkitConnection;
    return {
      browser: browser.trim(),
      os: os.trim(),
      device: device,
      viewport: window.innerWidth + '×' + window.innerHeight + ' CSS px (DPR ' + (window.devicePixelRatio || 1) + ')',
      language: navigator.language || 'N/A',
      network: connection?.effectiveType || 'N/A',
      userAgent: ua.substring(0, 240)
    };
  }
  function getPageContext(){
    var url   = window.location.href;
    var title = document.title || 'BachelorPulse';
    var activeScreen = 'N/A';
    var screens = document.querySelectorAll('.screen.active');
    if(screens.length){ activeScreen = screens[0].id || 'N/A'; }
    var questionText = 'N/A';
    var questionNum  = 'N/A';
    var jsonFile     = 'N/A';
    var selectedAnswer = 'Not answered';
    var correctAnswer = 'N/A';
    var activeQuestion = null;
    var activeQuestionIndex = -1;
    try {
      var isPollMode = !!document.querySelector('.poll-qcard');
      activeQuestionIndex = isPollMode ? pollIdx : currentIdx;
      if (Array.isArray(questions) && questions[activeQuestionIndex]) {
        activeQuestion = questions[activeQuestionIndex];
      }
    } catch(e) {}
    if(activeQuestion){
      questionText = toPlainText(activeQuestion.question || activeQuestion.q || '') || 'N/A';
      questionNum = 'Q' + (activeQuestionIndex + 1);
      if(activeQuestion._sourceFile) jsonFile = activeQuestion._sourceFile;
      if(Array.isArray(activeQuestion.options)){
        var chosenIndex = Array.isArray(userAnswers) ? userAnswers[activeQuestionIndex] : null;
        var correctIndex = Number(activeQuestion.correct);
        if(chosenIndex !== null && chosenIndex !== undefined && activeQuestion.options[chosenIndex] !== undefined){
          selectedAnswer = String.fromCharCode(65 + chosenIndex) + ') ' + toPlainText(activeQuestion.options[chosenIndex]);
        }
        if(Number.isInteger(correctIndex) && activeQuestion.options[correctIndex] !== undefined){
          correctAnswer = String.fromCharCode(65 + correctIndex) + ') ' + toPlainText(activeQuestion.options[correctIndex]);
        }
      }
    }
    var curQEl   = document.querySelector('.qcard .q-text');
    var curNumEl = document.querySelector('.qcard .q-num');
    if(questionText === 'N/A' && curQEl) questionText = curQEl.textContent.trim();
    if(curNumEl) questionNum  = curNumEl.textContent.trim();
    if(questionText === 'N/A'){
      var pollQ   = document.querySelector('.poll-q-text');
      var pollNum = document.querySelector('.poll-q-num');
      if(pollQ)   questionText = pollQ.textContent.trim();
      if(pollNum) questionNum  = pollNum.textContent.trim();
    }
    var questionOptions = 'N/A';
    if(activeQuestion && Array.isArray(activeQuestion.options)){
      questionOptions = activeQuestion.options.map(function(option, index){
        return String.fromCharCode(65 + index) + ') ' + toPlainText(option);
      }).join('\n');
    }
    try {
      if(typeof selClass !== 'undefined' && selClass &&
         typeof selSubject !== 'undefined' && selSubject &&
         typeof selChapter !== 'undefined' && selChapter &&
         selChapter !== ALL_KEY && typeof buildURL === 'function'){
        var fullUrl = buildURL(selClass, selSubject, selChapter, 'mcq');
        if(fullUrl && jsonFile === 'N/A') jsonFile = fullUrl.split('/').pop();
      }
    } catch(e){}
    var client = getClientInfo();
    return {
      questionNum:  questionNum,
      questionText: questionText,
      questionOptions: questionOptions,
      selectedAnswer: selectedAnswer,
      correctAnswer: correctAnswer,
      jsonFile:     jsonFile,
      className:    typeof selClass !== 'undefined' && selClass ? 'Class ' + selClass : 'N/A',
      subjectName:  typeof selSubject !== 'undefined' && selSubject ? (subjectNames[selSubject] || selSubject) : 'N/A',
      chapterName:  activeQuestion?._chapter || (typeof selChapter !== 'undefined' && selChapter ? selChapter : 'N/A'),
      activeScreen: activeScreen,
      pageUrl:      url,
      pageTitle:    title,
      reportTime:   new Date().toLocaleString('en-IN', {timeZone:'Asia/Kolkata'}),
      browser:      client.browser,
      os:           client.os,
      device:       client.device,
      viewport:     client.viewport,
      language:     client.language,
      network:      client.network,
      userAgent:    client.userAgent
    };
  }
  function sendReport(){
    // Silent rate limit: max 10 reports per day
    var RPT_KEY = 'bp_rpt_daily';
    var today = new Date().toISOString().slice(0,10);
    var rptData = {};
    try { rptData = JSON.parse(localStorage.getItem(RPT_KEY) || '{}'); } catch(e) {}
    if (rptData.date !== today) { rptData = { date: today, count: 0 }; }
    if (rptData.count >= 10) {
      // Silently show success toast without actually sending
      showToast('✅ Thank you! Report received 🙏', false);
      return;
    }
    rptData.count = (rptData.count || 0) + 1;
    try { localStorage.setItem(RPT_KEY, JSON.stringify(rptData)); } catch(e) {}
    btn.disabled = true;
    btn.style.opacity = '0.5';
    var ctx = getPageContext();
    var reporterEmail = window.BPAuth?.getEmail?.() || '';
    var message =
      'BachelorPulse — Problem Report\n' +
      '================================\n\n' +
      'Page Title : ' + ctx.pageTitle    + '\n' +
      'Page URL   : ' + ctx.pageUrl      + '\n' +
      'Screen     : ' + ctx.activeScreen + '\n' +
      (reporterEmail ? 'Reporter Email: ' + reporterEmail + '\n' : '') +
      '\n' +
      '--- Reported Question ---\n' +
      'Class      : ' + ctx.className      + '\n' +
      'Subject    : ' + ctx.subjectName    + '\n' +
      'Chapter    : ' + ctx.chapterName    + '\n' +
      'Question No: ' + ctx.questionNum  + '\n' +
      'Question   : ' + ctx.questionText + '\n' +
      'Options    :\n' + ctx.questionOptions + '\n' +
      'Selected   : ' + ctx.selectedAnswer + '\n' +
      'Correct    : ' + ctx.correctAnswer  + '\n' +
      'JSON File  : ' + ctx.jsonFile     + '\n\n' +
      '--- Device Details ---\n' +
      'Device     : ' + ctx.device       + '\n' +
      'OS         : ' + ctx.os           + '\n' +
      'Browser    : ' + ctx.browser      + '\n' +
      'Viewport   : ' + ctx.viewport     + '\n' +
      'Language   : ' + ctx.language     + '\n' +
      'Network    : ' + ctx.network      + '\n\n' +
      'Time       : ' + ctx.reportTime   + '\n' +
      'User Agent : ' + ctx.userAgent;
    var payload = {
      access_key: ACCESS_KEY,
      subject:    '🚩 BachelorPulse — ' + ctx.questionNum + ' — ' + ctx.jsonFile,
      from_name:  'BachelorPulse User',
      'Question Number': ctx.questionNum,
      'Full Question': ctx.questionText,
      'Options': ctx.questionOptions,
      'Selected Answer': ctx.selectedAnswer,
      'Correct Answer': ctx.correctAnswer,
      'Database File': ctx.jsonFile,
      'Class': ctx.className,
      'Subject': ctx.subjectName,
      'Chapter': ctx.chapterName,
      'Device': ctx.device,
      'Operating System': ctx.os,
      'Browser': ctx.browser,
      'Viewport': ctx.viewport,
      message:    message
    };
    if (reporterEmail) payload['Reporter Email'] = reporterEmail;
    fetch('https://api.web3forms.com/submit', {
      method:  'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body:    JSON.stringify(payload)
    })
    .then(function(res){ return res.json(); })
    .then(function(data){
      if(data.success){
        showToast('✅ Thank you! Report received 🙏', false);
      } else {
        showToast('⚠️ Could not send, please try again.', true);
      }
    })
    .catch(function(){
      showToast('⚠️ Network error — please try again.', true);
    })
    .finally(function(){
      setTimeout(function(){
        btn.disabled = false;
        btn.style.opacity = '1';
      }, 4000);
    });
  }
  if(btn){ btn.addEventListener('click', sendReport); }
})();

/* module-compatible block extracted from BP_clean-2.html */
let _authModule = null;
async function getAuthModule() {
  if (_authModule) return _authModule;
  const [appMod, authMod] = await Promise.all([
    import('https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js'),
    import('https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js')
  ]);
  const app = appMod.initializeApp({
    apiKey:            "AIzaSyCI-9CiHyIYgVZ1F4N-7jcmTx3GdRSw8_0",
    authDomain:        "bachelorpulse19.firebaseapp.com",
    projectId:         "bachelorpulse19",
    storageBucket:     "bachelorpulse19.firebasestorage.app",
    messagingSenderId: "784421328477",
    appId:             "1:784421328477:web:dfdba9bd894de03a52dfb4"
  });
  const auth = authMod.getAuth(app);
  _authModule = { app, auth, ...authMod };
  return _authModule;
}
let db = null;
async function getDB() {
  if (db) return db;
  const { app } = await getAuthModule();
  const { getFirestore } = await import('https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js');
  db = getFirestore(app);
  return db;
}
async function getFirestoreFns() {
  return import('https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js');
}
async function syncDataToCloud() {
  if (!_user) return;
  try {
    const { doc, setDoc, serverTimestamp } = await getFirestoreFns();
    const _db = await getDB();

    const get = (key, fallback) => {
      try { return JSON.parse(localStorage.getItem(key) || fallback); }
      catch(e) { return JSON.parse(fallback); }
    };

    const bpComplete = {};
    Object.keys(localStorage).forEach(k => {
      if (k.startsWith('bp_done_')) {
        bpComplete[k] = localStorage.getItem(k);
      }
    });

    await setDoc(doc(_db, 'users', _user.uid), {
      bp_stats:           get('bp_stats',         '{}'),
      bp_badges:          get('bp_badges',         '{}'),
      badgeSchemaVersion: 2,
      bp_bookmarks:       get('bp_bookmarks',      '[]'),
      bp_strike:          get('bp_strike',         '{}'),
      bp_pd_log:          get('bp_pd_log',         '[]'),
      bp_pd_time:         get('bp_pd_time',        '{}'),
      bp_subjects_done:   get('bp_subjects_done',  '[]'),
      bp_guide_done:      localStorage.getItem('bp_guide_done') || null,
      bp_chal_prog:       get('bp_chal_prog',      '{}'),
      bp_chal_gen:        get('bp_chal_gen',       'null'),
      bp_complete:        bpComplete,
      lastSync:           serverTimestamp()
    }, { merge: true });

  } catch(err) {
    console.error('Sync failed:', err);
  }
}
async function loadDataFromCloud(uid) {
  try {
    const { doc, getDoc } = await getFirestoreFns();
    const _db = await getDB();
    const snap = await getDoc(doc(_db, 'users', uid));
    if (!snap.exists()) return;
    const data = snap.data();

    const set = (key, val, isArray) => {
      if (isArray ? Array.isArray(val) : (val && typeof val === 'object'))
        localStorage.setItem(key, JSON.stringify(val));
    };

    set('bp_stats',          data.bp_stats,         false);
    set('bp_badges',         data.bp_badges,         false);
    set('bp_bookmarks',      data.bp_bookmarks,      true);
    set('bp_strike',         data.bp_strike,         false);
    set('bp_pd_log',         data.bp_pd_log,         true);
    set('bp_pd_time',        data.bp_pd_time,        false);
    set('bp_subjects_done',  data.bp_subjects_done,  true);
    set('bp_chal_prog',      data.bp_chal_prog,      false);
    set('bp_chal_gen',       data.bp_chal_gen,       false);

    if (data.bp_guide_done)
      localStorage.setItem('bp_guide_done', data.bp_guide_done);

    if (data.bp_complete && typeof data.bp_complete === 'object') {
      Object.entries(data.bp_complete).forEach(([k, v]) => {
        localStorage.setItem(k, v);
      });
    }

    if (typeof BadgeSystem    !== 'undefined') {
      const mig = BadgeSystem.init({ fromCloud: true, cloudData: data });
      if (mig && mig.migrated && typeof syncDataToCloud === 'function') {
        await syncDataToCloud();
      }
    }
    if (typeof BookmarkSystem !== 'undefined') { try { BookmarkSystem._refreshUI(); } catch(_) {} }
    if (typeof StrikeManager  !== 'undefined') StrikeManager.init();

  } catch(err) {
    console.error('Load failed:', err);
  }
}
window._bpSyncToCloud = syncDataToCloud;
let _user     = null;   // Firebase user object
let _uname    = null;   // confirmed username
let _valid    = false;  // current typed username passed availability check
let _debounce    = null;   // debounce timer
let _charWarnTimer = null;   // invalid-char warning auto-clear timer
let _busy     = false;  // true while signInGoogle is handling Firestore itself
let _sessionId       = null;   // Is device ka unique session ID
let _sessionUnsub    = null;   // onSnapshot unsubscribe function
let _kickedOut       = false;  // Ek baar kicked hone ke baad dobara fire na ho
function _genSessionId() {
  return 'sess_' + Math.random().toString(36).slice(2, 9) + '_' + Date.now().toString(36);
}
function _showKickedScreen() {
  if (_kickedOut) return;
  _kickedOut = true;
  document.querySelectorAll('.bp-auth-overlay, .bp-profile-overlay').forEach(el => {
    el.classList.remove('open');
  });
  document.body.style.overflow = 'hidden';
  let kicked = document.getElementById('bpKickedOverlay');
  if (!kicked) {
    kicked = document.createElement('div');
    kicked.id = 'bpKickedOverlay';
    kicked.style.cssText = `
      position:fixed;inset:0;z-index:9999;
      background:rgba(3,6,18,0.97);
      display:flex;flex-direction:column;
      align-items:center;justify-content:center;
      padding:32px;text-align:center;
      backdrop-filter:blur(8px);
      animation:fadeUp .35s ease both;
    `;
    kicked.innerHTML = `
      <div style="font-size:3.5rem;margin-bottom:16px;filter:drop-shadow(0 0 24px rgba(239,68,68,.5))">📵</div>
<div style="font-family:Arial,sans-serif;font-size:1.5rem;font-weight:900;
        background:linear-gradient(135deg,#ef4444,#f87171);
        -webkit-background-clip:text;-webkit-text-fill-color:transparent;
        background-clip:text;margin-bottom:10px;line-height:1.2;">
        You're Active on Another Device!
      </div>
<div style="font-size:.95rem;color:#93a8c0;max-width:320px;line-height:1.6;margin-bottom:8px;">
        Your account was just signed in on <strong style="color:#fbbf24">another device</strong> using the same ID at the same time.
      </div>
<div style="font-size:.82rem;color:#64748b;max-width:300px;line-height:1.55;margin-bottom:28px;">
        For your security, this session has been automatically ended.<br>
        Only one device is allowed at a time. 🔒
      </div>
<button id="bpKickedReloginBtn"
        style="padding:13px 32px;background:linear-gradient(90deg,#2563eb,#4f46e5);
        border:none;border-radius:14px;color:#fff;font-family:Arial,sans-serif;
        font-size:1rem;font-weight:800;cursor:pointer;
        box-shadow:0 6px 24px rgba(59,130,246,.4);
        transition:transform .2s,box-shadow .2s;letter-spacing:.02em;">
        🔄 Login on This Device
      </button>
<div style="margin-top:14px;font-size:.75rem;color:#475569;">
        Close the other tab or device, then log in here
      </div>
    `;
    document.body.appendChild(kicked);
  }
  kicked.style.display = 'flex';
  document.getElementById('bpKickedReloginBtn').onclick = async () => {
    _kickedOut = false;
    kicked.style.display = 'none';
    document.body.style.overflow = '';
    try { const { auth: _a, signOut: _so } = await getAuthModule(); await _so(_a); } catch(_) {}
    showSection('login');
  };
}
async function _registerSession(uid) {
  _sessionId = _genSessionId();
  _kickedOut = false;
  try {
    const { doc, updateDoc, setDoc } = await getFirestoreFns();
    const _db = await getDB();
    try {
      await updateDoc(doc(_db, 'users', uid), { activeSessionId: _sessionId });
    } catch(e) {
      try { await setDoc(doc(_db, 'users', uid), { activeSessionId: _sessionId }, { merge: true }); } catch(e2) {}
    }
  } catch(e) {}
  _startSessionWatch(uid);
}
async function _startSessionWatch(uid) {
  if (_sessionUnsub) { _sessionUnsub(); _sessionUnsub = null; }
  const { doc, onSnapshot } = await getFirestoreFns();
  const _db = await getDB();
  _sessionUnsub = onSnapshot(doc(_db, 'users', uid), (snap) => {
    if (!snap.exists() || !_sessionId) return;
    const cloudSession = snap.data().activeSessionId;
    if (cloudSession && cloudSession !== _sessionId) {
      _stopSessionWatch();
      try { getAuthModule().then(({auth:_a,signOut:_so})=>_so(_a)); } catch(_) {}
      _showKickedScreen();
    }
  });
}
function _stopSessionWatch() {
  if (_sessionUnsub) { _sessionUnsub(); _sessionUnsub = null; }
  _sessionId = null;
}
const $ = id => document.getElementById(id);
const GOOGLE_SVG = `<svg class="bp-google-icon" viewBox="0 0 48 48">
<path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/>
<path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/>
<path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/>
<path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.18 1.48-4.97 2.35-8.16 2.35-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/>
</svg>Continue with Google`;
if (!$('bpSpinStyle')) {
  const s = document.createElement('style');
  s.id = 'bpSpinStyle';
  s.textContent = '@keyframes spin{to{transform:rotate(360deg)}}';
  document.head.appendChild(s);
}
function showSection(name) {
  const loginOv = $('bpLoginOverlay');
  const unameOv = $('bpUsernameOverlay');
  const btn     = $('authBtn');
  const btnTxt  = $('authBtnText');
  if (loginOv) loginOv.classList.remove('open');
  if (unameOv) unameOv.classList.remove('open');
  document.body.style.overflow = '';
  if (name === 'login') {
    const gb = $('bpGoogleBtn');
    if (gb) { gb.disabled = false; gb.innerHTML = GOOGLE_SVG; }
    if (loginOv) {
      loginOv.classList.add('open');
      document.body.style.overflow = 'hidden';
    }
  } else if (name === 'setup') {
    if (_user) {
      const firstName = _user.displayName?.split(' ')[0] || 'there';
      const greet = $('bpUnameGreeting');
      if (greet) greet.textContent = `Hey ${firstName}, almost there!`;
      const avatar = $('bpUnameAvatar');
      const wrap   = $('bpUnameAvatarWrap');
      if (_user.photoURL && avatar) {
        avatar.src           = _user.photoURL;
        avatar.style.display = 'block';
        if (wrap) wrap.style.display = 'none';
      } else {
        if (avatar) avatar.style.display = 'none';
        if (wrap)   wrap.style.display   = 'flex';
      }
    }
    const inp = $('bpUnameInput');
    const sv  = $('bpUnameSave');
    if (inp) { inp.value = ''; inp.disabled = false; }
    if (sv)  { sv.disabled = true; sv.textContent = 'Confirm Username ✓'; }
    setUnameStatus('', '');
    _valid = false;
    const pb = $('bpUnameProgressBar');
    if (pb) pb.style.width = '66%';
    if (unameOv) {
      unameOv.classList.add('open');
      document.body.style.overflow = 'hidden';
    }
    setTimeout(() => $('bpUnameInput')?.focus(), 350);
  } else if (name === 'dashboard') {
    if (btn && btnTxt) {
      btnTxt.textContent = _uname
        ? '@' + _uname
        : (_user?.displayName?.split(' ')[0] || 'You');
      btn.disabled = false;
      btn.classList.add('logged-in');
    }
    if ($('bpProfileName'))  $('bpProfileName').textContent  = _uname ? '@' + _uname : '';
    if ($('bpProfileEmail')) $('bpProfileEmail').textContent = _user?.email || '';
  } else if (name === 'loading') {
    if (btn && btnTxt) {
      btnTxt.textContent = '...';
      btn.disabled = true;
      btn.classList.remove('logged-in');
    }
  } else if (name === 'out') {
    if (btn && btnTxt) {
      btnTxt.textContent = 'Login';
      btn.disabled = false;
      btn.classList.remove('logged-in');
    }
  }
}
async function checkAndRoute(user) {
  showSection('loading');
  try {
    const { doc, getDoc } = await getFirestoreFns();
    const _db = await getDB();
    const snap = await getDoc(doc(_db, 'users', user.uid));
    if (snap.exists() && snap.data().username) {
      _uname = snap.data().username;
      await loadDataFromCloud(user.uid);
      await _registerSession(user.uid);
      showSection('dashboard');
      if (typeof BadgeSystem !== 'undefined') BadgeSystem.init();
      if (typeof StrikeManager !== 'undefined') StrikeManager.init();
      if (typeof BookmarkSystem !== 'undefined') {
        try { BookmarkSystem._refreshUI(); } catch(_) {}
      }
    } else {
      showSection('setup');
    }
  } catch (err) {
    showErr('bpAuthError', 'Connection error. Please try again.');
    showSection('login');
  }
}
// Setup auth listener — initialised immediately so login works on first click
(async function initAuthListener() {
  const { auth, onAuthStateChanged } = await getAuthModule();
  onAuthStateChanged(auth, async (user) => {
    if (!user) {
      _user  = null;
      _uname = null;
      _stopSessionWatch();
      showSection('out');
      return;
    }
    _user = user;
    if (_busy) { _busy = false; return; }
    await checkAndRoute(user);
  });
})();
async function signInGoogle() {
  const btn = $('bpGoogleBtn');
  if (btn) { btn.disabled = true; btn.textContent = 'Signing in…'; }
  try {
    const { auth, signInWithPopup, GoogleAuthProvider } = await getAuthModule();
    const result = await signInWithPopup(auth, new GoogleAuthProvider());
    _user  = result.user;
    _busy  = true;
    await checkAndRoute(_user);
  } catch (err) {
    _busy = false;
    if (btn) { btn.disabled = false; btn.innerHTML = GOOGLE_SVG; }
    if (err.code !== 'auth/popup-closed-by-user') {
      showErr('bpAuthError', 'Sign-in failed. Please try again.');
    }
  }
}
async function saveUsername() {
  const inp = $('bpUnameInput');
  const val = inp?.value.trim().toLowerCase();
  if (!_valid || !_user || !val) return;
  const sv = $('bpUnameSave');
  if (sv) { sv.disabled = true; sv.textContent = 'Saving…'; }
  try {
    const { doc, getDoc, writeBatch, serverTimestamp } = await getFirestoreFns();
    const _db = await getDB();
    const guard = await getDoc(doc(_db, 'usernames', val));
    if (guard.exists()) {
      setUnameStatus('@' + val + ' abhi abhi kisi ne le liya! Doosra try karo.', 'err');
      if (sv) { sv.disabled = false; sv.textContent = 'Confirm Username ✓'; }
      _valid = false;
      return;
    }
    const batch = writeBatch(_db);
    batch.set(doc(_db, 'usernames', val), { uid: _user.uid, createdAt: serverTimestamp() });
    batch.set(doc(_db, 'users', _user.uid), {
      username:           val,
      email:              _user.email,
      photoURL:           _user.photoURL || '',
      points:             0,
      isPremium:          false,
      streak:             0,
      badgeSchemaVersion: 2,
      createdAt:          serverTimestamp()
    });
    await batch.commit();
    _uname = val;
    await syncDataToCloud();
    showSection('dashboard');
  } catch (err) {
    showErr('bpUnameError', 'Save nahi hua — please try again.');
    if (sv) { sv.disabled = false; sv.textContent = 'Confirm Username ✓'; }
  }
}
async function checkUname(val) {
  const sv = $('bpUnameSave');
  _valid = false;
  if (sv) sv.disabled = true;
  if (!val)           { setUnameStatus('', '');                                      return; }
  if (val.length < 3) { setUnameStatus('Kam se kam 3 characters chahiye.', 'err'); return; }
  if (!/^[a-z0-9_]+$/.test(val)) {
    setUnameStatus('Sirf lowercase letters, numbers aur _ allowed hain.', 'err');
    return;
  }
  setUnameStatus('', 'checking');
  try {
    const { doc, getDoc } = await getFirestoreFns();
    const _db = await getDB();
    const snap = await getDoc(doc(_db, 'usernames', val));
    if (snap.exists()) {
      setUnameStatus('@' + val + ' pehle se liya hua hai.', 'err');
    } else {
      setUnameStatus(val, 'ok');
      _valid = true;
      if (sv) sv.disabled = false;
    }
  } catch (err) {
    setUnameStatus('Check nahi ho pa raha — dobara try karo.', 'err');
  }
}
function loginOrProfile() {
  if (!_user) {
    showSection('login');
  } else {
    const dd   = $('bpProfileDropdown');
    const ov   = $('bpProfileOverlay');
    const open = dd?.style.display === 'block';
    if (dd) dd.style.display = open ? 'none' : 'block';
    if (ov) ov.style.display = open ? 'none' : 'block';
  }
}
function closeLogin() {
  const loginOv = $('bpLoginOverlay');
  if (loginOv) loginOv.classList.remove('open');
  document.body.style.overflow = '';
  const gb = $('bpGoogleBtn');
  if (gb) { gb.disabled = false; gb.innerHTML = GOOGLE_SVG; }
}
function closeProfile() {
  const dd = $('bpProfileDropdown');
  const ov = $('bpProfileOverlay');
  if (dd) dd.style.display = 'none';
  if (ov) ov.style.display = 'none';
}
async function doSignOut() {
  closeProfile();
  _uname = null;
  _stopSessionWatch();
  try { const { auth, signOut } = await getAuthModule(); await signOut(auth); } catch (_) {}
}
function showErr(id, msg) {
  const el = $(id);
  if (!el) return;
  el.textContent = msg;
  el.classList.add('show');
  setTimeout(() => el.classList.remove('show'), 5000);
}
function setUnameStatus(msg, type) {
  const st = $('bpUnameStatus');
  if (!st) return;
  st.className = 'bp-uname-status' + (type ? ' ' + type : '');
  if      (type === 'checking') st.innerHTML  = '<span style="display:inline-block;animation:spin .7s linear infinite">⏳</span> Check ho raha hai…';
  else if (type === 'ok')       st.innerHTML  = '✅ <strong>@' + msg + '</strong> available hai!';
  else if (type === 'err')      st.innerHTML  = '❌ ' + msg;
  else                          st.textContent = msg;
}
const inp = $('bpUnameInput');
if (inp) {
  inp.addEventListener('input', () => {
    const cursor  = inp.selectionStart;
    const raw     = inp.value;
    const cleaned = raw.replace(/[^a-z0-9_]/g, '').toLowerCase();
    if (cleaned !== raw) {
      inp.value = cleaned;
      try { inp.setSelectionRange(cursor - 1, cursor - 1); } catch (_) {}
      setUnameStatus('Only lowercase letters, numbers and _ allowed.', 'err');
      clearTimeout(_charWarnTimer);
      _charWarnTimer = setTimeout(() => {
        if (inp.value.trim()) setUnameStatus('', '');
      }, 2000);
    }
    const v  = inp.value.trim();
    const sv = $('bpUnameSave');
    clearTimeout(_debounce);
    _valid = false;
    if (sv) sv.disabled = true;
    if (!v) { setUnameStatus('', ''); return; }
    const pb  = $('bpUnameProgressBar');
    const pct = Math.min(66 + Math.floor((v.length / 20) * 34), 100);
    if (pb) pb.style.width = pct + '%';
    _debounce = setTimeout(() => checkUname(v), 500);
  });
  inp.addEventListener('keydown', e => {
    if (e.key === 'Enter' && _valid) saveUsername();
  });
}
$('bpLoginOverlay')?.addEventListener('click', e => {
  if (e.target === $('bpLoginOverlay')) closeLogin();
});
window.BPAuth = {
  getEmail: () => _authModule?.auth?.currentUser?.email || '',
  loginOrProfile,
  closeLogin,
  signInGoogle,
  saveUsername,
  closeProfile,
  signOut: doSignOut
};

/* inline block extracted from BP_clean-2.html */
/* ════════════════════════════════════════════════════════
   BP BADGE UNLOCK ANIMATION SYSTEM
════════════════════════════════════════════════════════ */
const BPBadgeUnlock = (() => {
  const ov  = document.getElementById('bpBadgeUnlockOverlay');
  const card = document.getElementById('bpBadgeUnlockCard');
  let _queue = [], _showing = false, _timer = null;

  const CAT_COLORS = {
    'MCQ'      : { border:'#3b82f6', glow:'rgba(59,130,246,.5)',  text:'#93c5fd' },
    'Accuracy' : { border:'#10b981', glow:'rgba(16,185,129,.5)',  text:'#6ee7b7' },
    'Streak'   : { border:'#f59e0b', glow:'rgba(245,158,11,.5)',  text:'#fbbf24' },
    'Focus'    : { border:'#8b5cf6', glow:'rgba(139,92,246,.5)',  text:'#c4b5fd' },
    'Special'  : { border:'#ec4899', glow:'rgba(236,72,153,.5)',  text:'#f9a8d4' },
    'Session'  : { border:'#f59e0b', glow:'rgba(245,158,11,.5)',  text:'#fbbf24' },
  };

  function _burstParticles(color) {
    const wrap = document.getElementById('bpBadgeUnlockBurst');
    wrap.innerHTML = '';
    const COLORS = [color, '#fbbf24', '#fff', '#a78bfa', '#34d399'];
    for (let i = 0; i < 22; i++) {
      const el = document.createElement('div');
      el.className = 'bpBurst';
      const sz = 6 + Math.random() * 10;
      const angle = Math.random() * 360;
      const dist  = 60 + Math.random() * 100;
      const tx = Math.cos(angle * Math.PI/180) * dist;
      const ty = Math.sin(angle * Math.PI/180) * dist;
      el.style.cssText = `
        width:${sz}px;height:${sz}px;
        background:${COLORS[Math.floor(Math.random()*COLORS.length)]};
        left:calc(50% - ${sz/2}px);top:calc(50% - ${sz/2}px);
        transform:translate(${tx}px,${ty}px);
        animation:bpBadgeBurst .8s ease-out ${i*0.03}s both;
        opacity:0;
      `;
      wrap.appendChild(el);
    }
  }

  function show(badge) {
    const col = CAT_COLORS[badge.cat] || CAT_COLORS['Special'];
    card.style.borderColor = col.border;
    card.style.boxShadow   = `0 30px 80px rgba(0,0,0,.7), 0 0 60px ${col.glow}`;
    document.getElementById('bpBadgeUnlockCat').textContent  = badge.cat + ' — Achievement Unlocked! 🎉';
    document.getElementById('bpBadgeUnlockCat').style.color   = col.text;
    const iconEl = document.getElementById('bpBadgeUnlockIcon');
    if (badge.id && typeof getBadgeImgUrl === 'function') {
      iconEl.innerHTML = `<img class="bp-unlock-badge-img" src="${getBadgeImgUrl(badge.id)}" alt="${badge.name}" />`;
    } else {
      iconEl.textContent = badge.icon || '🏆';
    }
    document.getElementById('bpBadgeUnlockName').textContent  = badge.name;
    document.getElementById('bpBadgeUnlockName').style.color  = col.text;
    document.getElementById('bpBadgeUnlockSub').textContent   = badge.sub;
    card.style.animation = 'none';
    ov.style.display = 'flex';
    requestAnimationFrame(() => {
      card.style.animation = 'bpBadgePopIn .55s cubic-bezier(.34,1.56,.64,1) both';
    });
    iconEl.style.animation = 'none';
    requestAnimationFrame(() => {
      iconEl.style.animation = 'bpBadgeIconBounce 1.2s ease .45s infinite';
    });
    _burstParticles(col.border);
    fireConfetti && fireConfetti();
    _timer = setTimeout(close, 5000);
    _showing = true;
  }

  function close() {
    clearTimeout(_timer);
    ov.style.display = 'none';
    _showing = false;
    if (_queue.length) setTimeout(() => show(_queue.shift()), 300);
  }

  function queue(badge) {
    if (_showing) { _queue.push(badge); return; }
    show(badge);
  }

  return { show, queue, close };
})();
window.BPBadgeUnlock = BPBadgeUnlock;

/* ════════════════════════════════════════════════════════
   SESSION MILESTONE BADGES (1, 10, 25, 50, 100 correct)
════════════════════════════════════════════════════════ */
const BPSessionMilestone = (() => {
  const MILESTONES = [
    { at:1,   cls:'s1',  icon:'🌱', title:'First One!',       sub:'You answered your first MCQ correctly!' },
    { at:10,  cls:'s10', icon:'🎯', title:'Perfect 10!',      sub:'10 correct answers in this session!' },
    { at:25,  cls:'s25', icon:'⚡', title:'Silver Shield',    sub:'25 correct! You\'re halfway to greatness!' },
    { at:50,  cls:'s50', icon:'🏅', title:'Golden 50!',       sub:'50 correct answers — Board exam ready!' },
    { at:100, cls:'s100',icon:'👑', title:'Century King!',    sub:'100 correct! You\'re an absolute legend!' },
  ];

  function showToast(m) {
    const toast = document.getElementById('bpMilestoneBadgeToast');
    document.getElementById('bpMilestoneIcon').textContent  = m.icon;
    document.getElementById('bpMilestoneTitle').textContent = m.title;
    document.getElementById('bpMilestoneSub').textContent   = m.sub;
    toast.style.opacity   = '1';
    toast.style.transform = 'translateX(-50%) translateY(0)';
    clearTimeout(toast._t);
    toast._t = setTimeout(() => {
      toast.style.opacity   = '0';
      toast.style.transform = 'translateX(-50%) translateY(80px)';
    }, 3500);
  }

  function getBadgesEarned(correct) {
    return MILESTONES.filter(m => correct >= m.at);
  }

  function renderOnResults(correct, containerEl) {
    const earned = getBadgesEarned(correct);
    if (!earned.length) return;
    const html = `
      <div style="text-align:center;margin-bottom:6px;">
        <div style="font-size:.72rem;text-transform:uppercase;letter-spacing:.12em;color:#93a8c0;font-weight:700;margin-bottom:8px;">🏅 Session Badges Earned</div>
        <div class="bp-session-badges">
          ${earned.map((m,i) => `
            <div class="bp-session-badge ${m.cls}" style="animation-delay:${i*0.12}s">
              <span>${m.icon}</span>
              <span>${m.title}</span>
            </div>
          `).join('')}
        </div>
      </div>`;
    containerEl.innerHTML = html;
    containerEl.style.display = 'block';
  }

  function checkAndToast(correct) {
    MILESTONES.forEach(m => {
      if (correct === m.at) setTimeout(() => showToast(m), 600);
    });
  }

  return { checkAndToast, renderOnResults, MILESTONES };
})();

/* ════════════════════════════════════════════════════════
   DAILY CHALLENGE SYSTEM — Auto-generated, Ego-hitting
════════════════════════════════════════════════════════ */
const BPChallengeSystem = (() => {
  const KEY_PROG  = 'bp_chal_prog';
  const KEY_DATE  = 'bp_chal_date';
  const KEY_GEN   = 'bp_chal_gen';

  // Challenge templates — ego-hitting, designed so students MUST try
  const TEMPLATES = [
    // Accuracy challenges
    { id:'acc_80',  icon:'🎯', cat:'Accuracy Challenge', reward:'🏅 Sharpshooter Badge',
      title:'Prove you\'re not average.',
      desc:'80% of students fail to score 80%+ on their first try. Bet you can\'t either.',
      tasks:[
        { id:'t1', label:'Score 80%+ in any MCQ quiz today', type:'accuracy', target:80 },
        { id:'t2', label:'Attempt at least 25 questions', type:'mcq_count', target:25 },
      ]
    },
    { id:'acc_90',  icon:'🔥', cat:'Elite Challenge', reward:'💎 Top 1% Badge',
      title:'Only 1 in 10 students can do this.',
      desc:'Score 90%+ in two back-to-back quizzes. Easy? Then prove it.',
      tasks:[
        { id:'t1', label:'Score 90%+ in any quiz', type:'accuracy', target:90 },
        { id:'t2', label:'Complete a 50-question quiz', type:'mcq_count', target:50 },
      ]
    },
    // Volume challenges
    { id:'vol_50',  icon:'⚡', cat:'Hustle Challenge', reward:'🚀 Grinder Badge',
      title:'50 MCQs. Can you even?',
      desc:'Your classmates averaged 12 questions yesterday. Think you can do 50 today?',
      tasks:[
        { id:'t1', label:'Attempt 50 MCQs total today', type:'mcq_total', target:50 },
        { id:'t2', label:'Don\'t skip more than 5 questions', type:'no_skip', target:5 },
      ]
    },
    { id:'vol_100', icon:'💯', cat:'Century Challenge', reward:'👑 Century King Badge',
      title:'100 MCQs or nothing.',
      desc:'Board exams have 80 questions in 3 hours. If you can\'t do 100 now, you\'re not ready.',
      tasks:[
        { id:'t1', label:'Attempt 100 MCQs in one session', type:'mcq_single_session', target:100 },
        { id:'t2', label:'Score at least 60%+', type:'accuracy', target:60 },
      ]
    },
    // Subject challenges
    { id:'sci',     icon:'🔬', cat:'Science Duel', reward:'🧪 Science Nerd Badge',
      title:'Science is for the brave.',
      desc:'Most students avoid Science MCQs. Are you in that crowd, or do you stand out?',
      tasks:[
        { id:'t1', label:'Complete a Science MCQ quiz today', type:'subject', target:'science' },
        { id:'t2', label:'Score 70%+ in Science', type:'accuracy', target:70 },
      ]
    },
    { id:'math',    icon:'➗', cat:'Maths Gauntlet', reward:'📐 Maths Master Badge',
      title:'Maths separates toppers from the rest.',
      desc:'75% of Class 10 students score below 70% in Maths. Where do you stand?',
      tasks:[
        { id:'t1', label:'Attempt a Maths MCQ quiz', type:'subject', target:'math' },
        { id:'t2', label:'Score 75%+ in Maths', type:'accuracy', target:75 },
      ]
    },
    { id:'sst',     icon:'🌍', cat:'SST Showdown', reward:'🗺️ History Buff Badge',
      title:'Social Science is actually hard.',
      desc:'Everyone thinks SST is easy. Prove you\'re not one of them.',
      tasks:[
        { id:'t1', label:'Complete a Social Science quiz', type:'subject', target:'social' },
        { id:'t2', label:'Score 80%+ in SST', type:'accuracy', target:80 },
      ]
    },
    // Streak challenges
    { id:'str',     icon:'🔥', cat:'Streak Builder', reward:'⚡ Fire Starter Badge',
      title:'One day means nothing. Two days means something.',
      desc:'You practiced yesterday? Cool. Come back again today to build a real streak.',
      tasks:[
        { id:'t1', label:'Complete any quiz today', type:'any_quiz', target:1 },
        { id:'t2', label:'Maintain your daily streak', type:'streak', target:2 },
      ]
    },
    // Perfect score challenge
    { id:'perfect', icon:'🏆', cat:'Perfection Challenge', reward:'💫 Perfectionist Badge',
      title:'Can you actually score 100%?',
      desc:'Less than 3% of students get a perfect score. It\'s probably too hard for you anyway.',
      tasks:[
        { id:'t1', label:'Score 100% in a 10-question quiz', type:'perfect_score', target:100 },
        { id:'t2', label:'Do it without skipping any question', type:'no_skip', target:0 },
      ]
    },
    // All-rounder challenge
    { id:'allaround',icon:'⭐',cat:'All-Rounder Test', reward:'🌟 All-Rounder Badge',
      title:'Topper material? Prove it.',
      desc:'Toppers don\'t avoid subjects. Attempt all 3 subjects today and we\'ll believe you.',
      tasks:[
        { id:'t1', label:'Attempt Science MCQs', type:'subject', target:'science' },
        { id:'t2', label:'Attempt Maths MCQs', type:'subject', target:'math' },
        { id:'t3', label:'Attempt Social Science MCQs', type:'subject', target:'social' },
      ]
    },
  ];

  function todayStr() { return new Date().toISOString().slice(0,10); }

  function loadProgress() {
    try { return JSON.parse(localStorage.getItem(KEY_PROG)) || {}; } catch(e) { return {}; }
  }
  function saveProgress(p) { localStorage.setItem(KEY_PROG, JSON.stringify(p)); }

  function getTodayChallenge() {
    const today = todayStr();
    // Check if we already generated one today
    const stored = (() => { try { return JSON.parse(localStorage.getItem(KEY_GEN)); } catch { return null; } })();
    if (stored && stored.date === today) return stored.challenge;
    // Pick based on day-of-year for determinism + some randomness
    const doy = Math.floor((new Date() - new Date(new Date().getFullYear(),0,0)) / 86400000);
    const idx = doy % TEMPLATES.length;
    const challenge = TEMPLATES[idx];
    localStorage.setItem(KEY_GEN, JSON.stringify({ date:today, challenge }));
    return challenge;
  }

  function getChallengeProgress() {
    const p = loadProgress();
    const today = todayStr();
    if (p.date !== today) return {};
    return p.tasks || {};
  }

  function updateTask(taskId, done) {
    const today = todayStr();
    const p = loadProgress();
    if (p.date !== today) { saveProgress({ date:today, tasks:{} }); return updateTask(taskId, done); }
    p.tasks = p.tasks || {};
    p.tasks[taskId] = done;
    saveProgress(p);
    BPChallengeSystem.refresh();
    _checkAllComplete();
  }

  function _checkAllComplete() {
    const ch = getTodayChallenge();
    const prog = getChallengeProgress();
    const allDone = ch.tasks.every(t => prog[t.id]);
    if (allDone) {
      const doneKey = 'bp_chal_done_' + todayStr();
      if (!localStorage.getItem(doneKey)) {
        localStorage.setItem(doneKey, '1');
        setTimeout(() => {
          BPBadgeUnlock.queue({
            icon:'🎖️', name:'Daily Challenge Complete!', cat:'Special',
            sub:"You crushed today's challenge. India's toppers would be proud! 🇮🇳"
          });
          fireConfetti && fireConfetti();
        }, 400);
      }
    }
  }

  function _taskAutoCheck(quizCorrect, quizTotal, quizAccuracy, quizSubject) {
    const ch = getTodayChallenge();
    const prog = getChallengeProgress();
    ch.tasks.forEach(t => {
      if (prog[t.id]) return; // already done
      let done = false;
      if (t.type === 'accuracy'            && quizAccuracy >= t.target) done = true;
      if (t.type === 'mcq_count'           && quizTotal >= t.target)    done = true;
      if (t.type === 'mcq_total'           && quizTotal >= t.target)    done = true;
      if (t.type === 'mcq_single_session'  && quizTotal >= t.target)    done = true;
      if (t.type === 'any_quiz'            && quizTotal > 0)            done = true;
      if (t.type === 'perfect_score'       && quizAccuracy === 100)     done = true;
      if (t.type === 'subject'             && quizSubject === t.target) done = true;
      if (done) updateTask(t.id, true);
    });
  }

  function _buildWidget(containerId, compact) {
    const el = document.getElementById(containerId);
    if (!el) return;
    const ch   = getTodayChallenge();
    const prog = getChallengeProgress();
    const completed = ch.tasks.filter(t => prog[t.id]).length;
    const total     = ch.tasks.length;
    const pct       = Math.round(completed / total * 100);
    const allDone   = completed === total;

    const taskHtml = ch.tasks.map(t => {
      const done = !!prog[t.id];
      return `<li class="bp-chal-item ${done ? 'completed' : ''}" onclick="BPChallengeSystem._clickTask('${t.id}','${containerId}')">
        <span class="bp-chal-check">${done ? '✓' : ''}</span>
        <span style="flex:1">${t.label}</span>
        ${done ? '<span style="font-size:.8rem">✅</span>' : '<span style="font-size:.7rem;color:#6366f1">→ Try it</span>'}
      </li>`;
    }).join('');

    el.style.display = 'block';
    el.innerHTML = `
      <div class="bp-chal-card ${allDone ? '' : ''}" id="bpChalCard_${containerId}">
        <div class="bp-chal-header">
          <span class="bp-chal-badge-label">⚡ Daily Challenge</span>
          <span style="font-size:1.4rem">${ch.icon}</span>
          <span class="bp-chal-reward">${ch.reward}</span>
        </div>
        <div class="bp-chal-title">${ch.title}</div>
        <div class="bp-chal-exp">${ch.desc}</div>
        <ul class="bp-chal-list">${taskHtml}</ul>
        <div class="bp-chal-progress-wrap">
          <div class="bp-chal-progress-meta">
            <span>${allDone ? '🎉 All tasks complete!' : `${completed} / ${total} tasks done`}</span>
            <span style="font-weight:700;color:${pct===100?'#10b981':'#6366f1'}">${pct}%</span>
          </div>
          <div class="bp-chal-progress-bar">
            <div class="bp-chal-progress-fill" style="width:${pct}%;${pct===100?'background:linear-gradient(90deg,#10b981,#059669)':''}"></div>
          </div>
        </div>
        ${allDone ? `<div style="text-align:center;margin-top:12px;font-size:.85rem;font-weight:700;color:#10b981;background:rgba(16,185,129,.1);border:1px solid rgba(16,185,129,.3);border-radius:12px;padding:8px;">🏆 Challenge Crushed! See you tomorrow for more! 💪</div>` : ''}
      </div>`;
  }

  function _clickTask(taskId, containerId) {
    // Manual mark — user taps to acknowledge
    const prog = getChallengeProgress();
    if (prog[taskId]) return;
    // Shake the card as a fun ego-prod
    const card = document.getElementById('bpChalCard_' + containerId);
    if (card) {
      card.classList.remove('bp-chal-shake');
      void card.offsetWidth;
      card.classList.add('bp-chal-shake');
    }
    // Redirect to home to attempt
    if (typeof goHome === 'function') { goHome(); }
  }

  function refresh() {
    _buildWidget('bpChallengeWidget', false);
    _buildWidget('bpResultChallengeWidget', true);
  }

  function showOnHome() { _buildWidget('bpChallengeWidget', false); }
  function showOnResults() { _buildWidget('bpResultChallengeWidget', true); }

  function recordQuizResult(correct, total, accuracy, subject) {
    _taskAutoCheck(correct, total, accuracy, subject);
    refresh();
  }

  return { refresh, showOnHome, showOnResults, recordQuizResult, updateTask, _clickTask, getTodayChallenge, getChallengeProgress };
})();

/* ════════════════════════════════════════════════════════
   HOOK INTO EXISTING SYSTEMS
════════════════════════════════════════════════════════ */

// 1. Show challenge on home screen on load
window.addEventListener('DOMContentLoaded', () => {
  setTimeout(() => BPChallengeSystem.showOnHome(), 300);
});
// Also refresh when goHome is called
const _origGoHome = window.goHome;
if (typeof goHome === 'function') {
  window.goHome = function() {
    _origGoHome && _origGoHome();
    setTimeout(() => BPChallengeSystem.showOnHome(), 350);
  };
}

// 2. Hook into showResults to show session badges + challenge + trigger milestone
const _origShowResults = window.showResults;
if (typeof showResults === 'function') {
  window.showResults = function() {
    _origShowResults && _origShowResults.apply(this, arguments);
    // After results render, inject session badges and challenge
    setTimeout(() => {
      const correct     = userAnswers.filter((a,i) => a !== null && a === questions[i].correct).length;
      const total       = userAnswers.filter(a => a !== null).length;
      const accuracy    = total ? Math.round(correct / total * 100) : 0;
      const subject     = typeof selSubject !== 'undefined' ? selSubject : '';

      // Session milestone badges — insert above result hero
      const resultHero = document.getElementById('bpResultHero');
      if (resultHero) {
        const sessDiv = document.createElement('div');
        sessDiv.id = 'bpSessionBadgeWrap';
        BPSessionMilestone.renderOnResults(correct, sessDiv);
        resultHero.parentNode.insertBefore(sessDiv, resultHero.nextSibling);
      }

      // Challenge widget after results
      const resultWrap = document.querySelector('.result-wrap');
      if (resultWrap) {
        const chalDiv = document.getElementById('bpResultChallengeWidget');
        if (chalDiv) { chalDiv.style.margin='16px 0 0'; resultWrap.appendChild(chalDiv); }
        BPChallengeSystem.showOnResults();
      }

      // Milestone toast check
      BPSessionMilestone.checkAndToast(correct);

      // Record challenge progress
      BPChallengeSystem.recordQuizResult(correct, total, accuracy, subject);
    }, 200);
  };
}

// 3. Session milestone toast during poll mode too
const _origPollAnswer = window.pollAnswer;
if (typeof pollAnswer === 'function') {
  window.pollAnswer = function(idx, oi) {
    _origPollAnswer && _origPollAnswer(idx, oi);
    const correct = userAnswers.filter((a,i) => a !== null && a === questions[i].correct).length;
    BPSessionMilestone.checkAndToast(correct);
  };
}

// Initial challenge widget render
setTimeout(() => BPChallengeSystem.showOnHome(), 500);

/* inline block extracted from BP_clean-2.html */
// Defer AdSense until first interaction or 4s fallback
(function () {
  let _adsLoaded = false;
  function _loadAds() {
    if (_adsLoaded) return;
    _adsLoaded = true;
    const s = document.createElement('script');
    s.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7620622498248402';
    s.async = true;
    s.crossOrigin = 'anonymous';
    document.head.appendChild(s);
  }
  ['pointerdown', 'keydown', 'scroll', 'touchstart'].forEach(evt =>
    addEventListener(evt, _loadAds, { once: true, passive: true })
  );
  setTimeout(_loadAds, 4000);
})();

/* inline block extracted from BP_clean-2.html */
// Google Analytics deferred
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', 'G-8HB9BRCDNP');
(function () {
  let _gaLoaded = false;
  function _loadGA() {
    if (_gaLoaded) return;
    _gaLoaded = true;
    const s = document.createElement('script');
    s.src = 'https://www.googletagmanager.com/gtag/js?id=G-8HB9BRCDNP';
    s.async = true;
    document.head.appendChild(s);
  }
  ['pointerdown', 'keydown', 'scroll', 'touchstart'].forEach(evt =>
    addEventListener(evt, _loadGA, { once: true, passive: true })
  );
  setTimeout(_loadGA, 4000);
})();

/* inline block extracted from BP_clean-2.html */
// Text Protection — blocks copy/right-click/shortcuts BUT allows login/input fields
(function() {
  function isInput(el) { return el && el.matches && el.matches('input, textarea, button, [contenteditable], a, .auth-btn, .bp-google-btn, .bp-uname-input, .bp-uname-submit, .bp-auth-close, [onclick], [role="button"]'); }
  document.addEventListener('copy', e => { if (!isInput(e.target)) e.preventDefault(); });
  document.addEventListener('cut', e => { if (!isInput(e.target)) e.preventDefault(); });
  document.addEventListener('contextmenu', e => { if (!isInput(e.target)) e.preventDefault(); });
  document.addEventListener('keydown', e => {
    if (!isInput(e.target) && (e.ctrlKey || e.metaKey)) {
      if (['c','x','a','u','s'].includes(e.key.toLowerCase())) { e.preventDefault(); return false; }
    }

  });
  document.addEventListener('selectstart', e => { if (!isInput(e.target)) e.preventDefault(); });
})();

/* ═══════════════════════════════════════════════════
   BP AI Navigation
═══════════════════════════════════════════════════ */
function selectBPAI() {
  updateBreadcrumb('bpai');
  showScreen('bpai');
}
function selectSkills() {
  updateBreadcrumb('skills');
  showScreen('skills');
}
window.BPQuizUtils = {
  normalizeMCQ,
  selectQuizQuestions,
  fisherYatesShuffle,
  resolveMCQImage,
  normalizeOptions,
  resolveCorrectIndex,
  extractMCQArray
};
