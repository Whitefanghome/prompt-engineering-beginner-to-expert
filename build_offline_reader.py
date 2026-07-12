from pathlib import Path
from html import escape
import re, json

ROOT = Path(__file__).parent
OUT = ROOT / 'prompt-engineering-offline-reader'
OUT.mkdir(exist_ok=True)

def inline(text):
    text = escape(text, quote=False)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', text)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)
    return text

def markdown_to_html(md):
    lines = md.replace('\r\n','\n').split('\n')
    out=[]; i=0; in_ul=False; in_ol=False; in_code=False; code=[]
    def close_lists():
        nonlocal in_ul,in_ol
        if in_ul: out.append('</ul>'); in_ul=False
        if in_ol: out.append('</ol>'); in_ol=False
    while i < len(lines):
        line=lines[i]
        if line.startswith('    '):
            if not in_code: close_lists(); in_code=True; code=[]
            code.append(line[4:]); i+=1; continue
        if in_code:
            out.append('<pre><code>'+escape('\n'.join(code))+'</code></pre>'); in_code=False; code=[]
        if not line.strip(): close_lists(); i+=1; continue
        if line.startswith('|') and i+1 < len(lines) and re.match(r'^\|?\s*:?-{3,}', lines[i+1]):
            close_lists(); headers=[x.strip() for x in line.strip().strip('|').split('|')]; i+=2; rows=[]
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([x.strip() for x in lines[i].strip().strip('|').split('|')]); i+=1
            out.append('<div class="table-wrap"><table><thead><tr>'+''.join('<th>'+inline(x)+'</th>' for x in headers)+'</tr></thead><tbody>')
            for row in rows: out.append('<tr>'+''.join('<td>'+inline(x)+'</td>' for x in row)+'</tr>')
            out.append('</tbody></table></div>'); continue
        m=re.match(r'^(#{1,6})\s+(.*)$', line)
        if m:
            close_lists(); level=len(m.group(1)); text=m.group(2).strip(); out.append(f'<h{level}>{inline(text)}</h{level}>'); i+=1; continue
        m=re.match(r'^[-*]\s+(.*)$', line)
        if m:
            if not in_ul: close_lists(); out.append('<ul>'); in_ul=True
            out.append('<li>'+inline(m.group(1))+'</li>'); i+=1; continue
        m=re.match(r'^\d+\.\s+(.*)$', line)
        if m:
            if not in_ol: close_lists(); out.append('<ol>'); in_ol=True
            out.append('<li>'+inline(m.group(1))+'</li>'); i+=1; continue
        if line.startswith('> '): close_lists(); out.append('<blockquote>'+inline(line[2:])+'</blockquote>'); i+=1; continue
        close_lists(); para=[line.strip()]; i+=1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#{1,6})\s|^[-*]\s|^\d+\.\s|^>\s|^\||^    ', lines[i]):
            para.append(lines[i].strip()); i+=1
        out.append('<p>'+inline(' '.join(para))+'</p>')
    if in_code: out.append('<pre><code>'+escape('\n'.join(code))+'</code></pre>')
    close_lists(); return '\n'.join(out)

def split_pages(html):
    parts=re.split(r'(?=<h1>Part\s+\d+\b)', html)
    pages=[]
    first=parts[0]
    if first.strip(): pages.append(('start','Start here',first))
    for idx,p in enumerate(parts[1:],1):
        m=re.search(r'<h1>(.*?)</h1>',p); title=re.sub('<[^>]+>','',m.group(1)) if m else f'Part {idx}'
        pages.append((f'part-{idx}',title,p))
    return pages

guide = (ROOT/'prompt-engineering-beginner-to-expert-guide.md').read_text(encoding='utf-8')
templates = (ROOT/'prompt-templates.md').read_text(encoding='utf-8')
exercises = (ROOT/'exercises-and-answer-key.md').read_text(encoding='utf-8')
html = markdown_to_html(guide)
pages = split_pages(html)
pages.append(('templates','Prompt templates',markdown_to_html(templates)))
pages.append(('assessment','Exercises and answer key',markdown_to_html(exercises)))

svg = '''<div class="visuals" aria-label="Prompting workflow diagrams">
<svg viewBox="0 0 900 150" role="img" aria-label="Prompt workflow"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#56d7c8"/><stop offset="1" stop-color="#6ea8ff"/></linearGradient></defs><g font-family="Inter,Arial" font-size="20" text-anchor="middle"><rect x="20" y="45" width="170" height="60" rx="16" fill="#15243d" stroke="#56d7c8"/><text x="105" y="81" fill="white">User prompt</text><path d="M195 75h65" stroke="url(#g)" stroke-width="5" marker-end="url(#a)"/><rect x="270" y="45" width="170" height="60" rx="16" fill="#15243d" stroke="#6ea8ff"/><text x="355" y="81" fill="white">AI processing</text><path d="M445 75h65" stroke="url(#g)" stroke-width="5"/><rect x="520" y="45" width="170" height="60" rx="16" fill="#15243d" stroke="#f6bd60"/><text x="605" y="81" fill="white">Response</text><path d="M695 75h65" stroke="url(#g)" stroke-width="5"/><rect x="770" y="45" width="110" height="60" rx="16" fill="#15243d" stroke="#ff8f8f"/><text x="825" y="81" fill="white">Review</text></g></svg>
<div class="compare"><div><span class="label bad">WEAK</span><code>Write about cybersecurity.</code></div><div><span class="label good">STRONG</span><code>Teach phishing to beginners in under 500 words. Include 3 examples, warning signs, and a safety checklist.</code></div></div></div>'''

page_objs=[]
for pid,title,content in pages:
    if pid=='start': content = content.replace('</h1>', '</h1>'+svg, 1)
    page_objs.append({'id':pid,'title':title,'html':content})

toc=''.join(f'<button class="toc-item" data-page="{p["id"]}">{escape(p["title"])}</button>' for p in page_objs)
payload=json.dumps(page_objs, ensure_ascii=False).replace('</','<\\/')

doc='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Offline reader for Prompt Engineering with AI: From Beginner to Expert"><title>Prompt Engineering with AI — Offline Reader</title><style>
:root{--bg:#f5f7fb;--panel:#fff;--ink:#17233b;--muted:#66738b;--line:#dfe5ef;--accent:#345cf5;--accent2:#14a89b;--shadow:0 12px 35px rgba(28,47,88,.12)}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}button,input{font:inherit}.app{min-height:100vh}.topbar{position:sticky;top:0;z-index:20;height:70px;display:flex;align-items:center;gap:14px;padding:12px 20px;background:rgba(255,255,255,.92);backdrop-filter:blur(16px);border-bottom:1px solid var(--line)}.brand{font-weight:800;letter-spacing:-.02em;white-space:nowrap}.brand span{color:var(--accent)}.icon-btn,.mode-btn{border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:10px;padding:9px 11px;cursor:pointer;transition:.2s}.icon-btn:hover,.mode-btn:hover,.toc-item:hover{border-color:var(--accent);color:var(--accent)}.search{flex:1;max-width:460px;margin-left:auto;position:relative}.search input{width:100%;padding:10px 38px 10px 14px;border:1px solid var(--line);border-radius:10px;background:var(--panel);outline:none}.search input:focus{border-color:var(--accent);box-shadow:0 0 0 3px rgba(52,92,245,.12)}.layout{display:grid;grid-template-columns:290px 1fr;min-height:calc(100vh - 70px)}.sidebar{position:sticky;top:70px;height:calc(100vh - 70px);overflow:auto;padding:22px 15px;border-right:1px solid var(--line);background:var(--panel);transition:transform .25s ease}.sidebar h2{font-size:12px;text-transform:uppercase;letter-spacing:.12em;color:var(--muted);margin:0 8px 12px}.toc-item{display:block;width:100%;text-align:left;padding:9px 10px;margin:3px 0;border:1px solid transparent;background:transparent;border-radius:9px;color:var(--ink);cursor:pointer}.toc-item.active{background:rgba(52,92,245,.1);color:var(--accent);font-weight:700;border-color:rgba(52,92,245,.2)}.content{max-width:970px;width:100%;margin:0 auto;padding:42px 38px 100px}.reader-controls{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:18px}.mode-switch{display:flex;gap:6px}.mode-btn.active{background:var(--accent);border-color:var(--accent);color:#fff}.progress{height:5px;background:var(--line);border-radius:9px;overflow:hidden;margin:0 0 34px}.progress i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--accent2),var(--accent));transition:width .25s}.page{display:none;background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:46px 54px;box-shadow:var(--shadow);animation:fade .22s ease}.page.active{display:block}@keyframes fade{from{opacity:.2;transform:translateY(5px)}to{opacity:1;transform:none}}h1,h2,h3,h4{line-height:1.2;letter-spacing:-.025em;color:var(--ink)}h1{font-size:clamp(30px,5vw,52px);margin:.1em 0 .45em}h2{font-size:clamp(25px,3.4vw,36px);margin:0 0 .65em;padding-bottom:.35em;border-bottom:1px solid var(--line)}h3{font-size:24px;margin-top:1.7em}h4{font-size:19px;margin-top:1.4em}p{margin:0 0 1.1em}a{color:var(--accent)}ul,ol{padding-left:1.4em}li{margin:.28em 0}blockquote{margin:1.2em 0;padding:13px 18px;border-left:4px solid var(--accent2);background:rgba(20,168,155,.08);border-radius:0 10px 10px 0}.table-wrap{overflow:auto;margin:1.25em 0}table{border-collapse:collapse;width:100%;min-width:570px}th,td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}th{background:rgba(52,92,245,.08);font-weight:750}code{font-family:"Cascadia Code",Consolas,monospace;font-size:.9em;background:rgba(52,92,245,.08);padding:.14em .35em;border-radius:5px}pre{overflow:auto;background:#111c2f;color:#eaf2ff;padding:18px;border-radius:12px;line-height:1.5}pre code{background:none;padding:0;color:inherit}.visuals{margin:24px 0 30px}.visuals svg{display:block;width:100%;height:auto;background:#0e1a2e;border-radius:14px;padding:10px}.compare{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px}.compare>div{display:flex;flex-direction:column;gap:8px;padding:15px;border:1px solid var(--line);border-radius:12px;background:var(--bg)}.label{font-size:11px;font-weight:800;letter-spacing:.14em}.label.bad{color:#d45252}.label.good{color:#138f83}.nav{display:flex;justify-content:space-between;gap:12px;margin-top:22px}.nav button{flex:1;padding:12px;border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--ink);cursor:pointer}.nav button.primary{background:var(--accent);border-color:var(--accent);color:#fff}.status{color:var(--muted);font-size:13px;text-align:center}.presentation .content{max-width:1180px}.presentation .page{min-height:calc(100vh - 190px);display:none;align-content:center}.presentation .page.active{display:grid}.presentation .page h2{font-size:clamp(34px,5vw,62px)}.presentation .page p,.presentation .page li{font-size:clamp(18px,2vw,24px)}.presentation .page h3{font-size:30px}.presentation .page .visuals{max-width:900px}.highlight{background:#fff09c;color:#332b00;padding:0 2px;border-radius:3px}.hidden{display:none!important}.dark{--bg:#0b1220;--panel:#111c2f;--ink:#eaf2ff;--muted:#a9b6ca;--line:#283852;--accent:#8ca8ff;--accent2:#56d7c8;--shadow:0 12px 35px rgba(0,0,0,.28)}.dark .topbar{background:rgba(17,28,47,.92)}.dark .search input{color:var(--ink)}.dark .compare>div{background:#0b1628}.dark .label.bad{color:#ff9c9c}.dark .label.good{color:#71e7da}.dark .highlight{background:#6d5d00;color:#fff4a5}@media(max-width:900px){.layout{grid-template-columns:1fr}.sidebar{position:fixed;z-index:15;left:0;top:70px;width:290px;transform:translateX(-102%);box-shadow:var(--shadow)}.sidebar.open{transform:translateX(0)}.content{padding:24px 16px 70px}.page{padding:30px 22px}.brand{font-size:14px}.search{max-width:none}.topbar{gap:8px;padding:10px 12px}.compare{grid-template-columns:1fr}.presentation .page{min-height:calc(100vh - 160px)}}@media(max-width:560px){.search input{font-size:13px}.topbar .mode-btn{display:none}.reader-controls{flex-wrap:wrap}.page{border-radius:14px;padding:24px 18px}table{min-width:470px}}
</style></head><body><div class="app"><header class="topbar"><button class="icon-btn" id="menuBtn" aria-label="Open table of contents">☰</button><div class="brand">Prompt Engineering <span>with AI</span></div><div class="search"><input id="search" type="search" placeholder="Search the guide…" aria-label="Search the guide"><button class="icon-btn" id="clearSearch" style="position:absolute;right:3px;top:3px;padding:6px 9px">×</button></div><button class="icon-btn" id="darkBtn" aria-label="Toggle dark mode">◐</button><button class="icon-btn" id="zoomBtn" aria-label="Zoom reader">A+</button><button class="icon-btn" id="fullBtn" aria-label="Toggle fullscreen">⛶</button></header><div class="layout"><aside class="sidebar" id="sidebar"><h2>Contents</h2><nav id="toc">'''+toc+'''</nav></aside><main class="content"><div class="reader-controls"><div class="mode-switch"><button class="mode-btn active" data-mode="continuous">Continuous reading</button><button class="mode-btn" data-mode="presentation">Presentation mode</button></div><span class="status" id="status"></span></div><div class="progress"><i id="progress"></i></div><section id="reader"></section><div class="nav"><button id="prev">← Previous</button><button id="next" class="primary">Next →</button></div></main></div></div><script>
const pages = '''+payload+''';
const reader=document.getElementById('reader'), toc=document.getElementById('toc'), status=document.getElementById('status'), progress=document.getElementById('progress'), sidebar=document.getElementById('sidebar');
let current=Number(localStorage.getItem('promptReaderPage')||0), mode=localStorage.getItem('promptReaderMode')||'continuous', zoom=Number(localStorage.getItem('promptReaderZoom')||100);
function render(){reader.innerHTML=pages.map((p,i)=>`<article class="page ${i===current?'active':''}" id="${p.id}" data-index="${i}">${p.html}</article>`).join(''); document.body.classList.toggle('presentation',mode==='presentation'); document.querySelectorAll('.mode-btn').forEach(b=>b.classList.toggle('active',b.dataset.mode===mode)); update(false);}
function update(focus=true){const p=pages[current]; document.querySelectorAll('.page').forEach((x,i)=>x.classList.toggle('active',mode==='presentation'?i===current:true)); document.querySelectorAll('.toc-item').forEach((b,i)=>b.classList.toggle('active',i===current)); status.textContent=`${current+1} of ${pages.length} · ${p.title}`; progress.style.width=((current+1)/pages.length*100)+'%'; localStorage.setItem('promptReaderPage',current); localStorage.setItem('promptReaderMode',mode); if(focus){if(mode==='presentation') window.scrollTo({top:0,behavior:'smooth'}); else document.getElementById(p.id)?.scrollIntoView({behavior:'smooth',block:'start'});}}
function go(n){current=Math.max(0,Math.min(pages.length-1,n));update(true);}
function applyZoom(){document.documentElement.style.fontSize=zoom+'%';localStorage.setItem('promptReaderZoom',zoom);}
document.getElementById('prev').onclick=()=>go(current-1);document.getElementById('next').onclick=()=>go(current+1);
document.querySelectorAll('.mode-btn').forEach(b=>b.onclick=()=>{mode=b.dataset.mode;render()});
document.querySelectorAll('.toc-item').forEach((b,i)=>b.onclick=()=>{go(i);sidebar.classList.remove('open')});
document.getElementById('menuBtn').onclick=()=>sidebar.classList.toggle('open'); document.getElementById('darkBtn').onclick=()=>{document.body.classList.toggle('dark');localStorage.setItem('promptReaderDark',document.body.classList.contains('dark'))};
document.getElementById('zoomBtn').onclick=()=>{zoom=zoom>=130?90:zoom+10;applyZoom()}; document.getElementById('fullBtn').onclick=()=>document.documentElement.requestFullscreen?.();
document.getElementById('clearSearch').onclick=()=>{document.getElementById('search').value='';document.querySelectorAll('.highlight').forEach(x=>x.outerHTML=x.textContent)};
document.getElementById('search').oninput=e=>{const q=e.target.value.trim();document.querySelectorAll('.page').forEach(a=>{a.innerHTML=pages[Number(a.dataset.index)].html;if(q){const re=new RegExp('('+q.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&')+')','gi');a.innerHTML=a.innerHTML.replace(re,'<mark class="highlight">$1</mark>')}})};
document.addEventListener('keydown',e=>{if(e.target.matches('input,textarea'))return;if(e.key==='ArrowRight')go(current+1);if(e.key==='ArrowLeft')go(current-1);if(e.key==='Escape')sidebar.classList.remove('open')});
if(localStorage.getItem('promptReaderDark')==='true')document.body.classList.add('dark');applyZoom();render();
</script></body></html>'''
(OUT/'index.html').write_text(doc,encoding='utf-8')
(OUT/'README.txt').write_text('Open index.html by double-clicking it. No server or internet connection is required. The reader includes the complete guide, templates, exercises, search, keyboard navigation, dark mode, zoom, fullscreen, continuous mode, presentation mode, and saved position.\n',encoding='utf-8')
print(f'Wrote {OUT / "index.html"} ({len(doc):,} bytes; {len(pages)} reader pages)')
