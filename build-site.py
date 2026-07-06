# Build site.html (the web version) from index.html: screen-only styling,
# scroll-reveal + back-to-top, and embedded doc iframes where the site allows framing.
# Run: python3 build-site.py
src = open("index.html", encoding="utf-8").read()

screen_css = """
  /* ===== SCREEN (web) enhancements only; @media print is untouched ===== */
  @media screen{
    html{ scroll-behavior:smooth; }
    body{ background:#e9e9eb; font-size:15.5px; }
    .page{ background:#fff; max-width:860px; margin:30px auto; padding:52px 60px;
      border-radius:8px; box-shadow:0 1px 2px rgba(20,22,34,.06), 0 14px 50px rgba(20,22,34,.09); }
    a{ transition:color .15s ease; }
    a:hover{ color:#000; }
    .figbox,.about,.gcard,.toc,.roadmap,.appendix,.safety{ transition:box-shadow .25s ease, transform .25s ease; }
    .figbox:hover{ box-shadow:0 8px 30px rgba(20,22,34,.10); transform:translateY(-2px); }
    .gcard:hover{ box-shadow:0 6px 22px rgba(20,22,34,.08); }
    .step .num{ transition:transform .15s ease; }
    .step:hover .num{ transform:scale(1.09); }
    .pill{ transition:background .15s ease; }
    .pill:hover{ background:#e9eaef; }
    .toc a{ transition:padding-left .15s ease, color .15s ease; }
    .toc a:hover{ padding-left:4px; color:var(--accent); }
    .reveal{ opacity:0; transform:translateY(12px); transition:opacity .7s ease, transform .7s ease; }
    .reveal.in{ opacity:1; transform:none; }
    #totop{ position:fixed; right:24px; bottom:24px; width:44px; height:44px; border-radius:50%;
      background:var(--accent); color:#fff; display:flex; align-items:center; justify-content:center;
      text-decoration:none; font-size:19px; opacity:0; pointer-events:none; transition:opacity .25s ease;
      box-shadow:0 6px 18px rgba(20,22,34,.25); border:none; }
    #totop.show{ opacity:1; pointer-events:auto; }
    #totop:hover{ background:#1c1f28; }
    details.docs{ border:1px solid var(--line); border-radius:10px; margin:12px 0 6px; background:#fbfbfc; }
    details.docs summary{ cursor:pointer; padding:10px 14px; font-size:12.5px; font-weight:700; color:var(--accent); list-style:none; }
    details.docs summary::-webkit-details-marker{ display:none; }
    details.docs summary::before{ content:"\\25B8  "; color:var(--muted); }
    details.docs[open] summary::before{ content:"\\25BE  "; }
    details.docs .dbody{ padding:0 12px 13px; }
    details.docs iframe{ width:100%; height:480px; border:1px solid var(--line); border-radius:8px; background:#fff; }
    details.docs .dopen{ display:inline-block; margin-top:9px; font-size:12px; font-weight:600; }
    .doclink{ font-size:12.5px; margin:9px 0 5px; color:var(--muted); }
    .doclink a{ font-weight:600; }
  }
"""

def iframe(title, url):
    return ('\n  <details class="docs"><summary>Live docs, embedded: ' + title + ' &#8599;</summary>'
            '<div class="dbody"><iframe src="' + url + '" loading="lazy" referrerpolicy="no-referrer" '
            'title="' + title + ' documentation"></iframe>'
            '<a class="dopen" href="' + url + '" target="_blank" rel="noopener">Open ' + title + ' docs in a new tab &#8599;</a></div></details>')

def link(title, url):
    return ('\n  <p class="doclink"><a href="' + url + '" target="_blank" rel="noopener">Documentation: '
            + title + ' &#8599;</a> <span>opens in a new tab</span></p>')

inserts = [
    ("Never paste it directly into your code.</p></div></div>", link("Claude / Anthropic", "https://docs.anthropic.com")),
    ("run your own mail server.</p></div></div>",               iframe("AgentMail", "https://docs.agentmail.to")),
    ("webhook (about 20 seconds).</p></div></div>",             link("ngrok", "https://ngrok.com/docs")),
    ("you are live.</p></div></div>",                           iframe("Railway", "https://docs.railway.com")),
    ("Railway is the main path here.</p></div></div>",          link("Vercel", "https://vercel.com/docs")),
    ("turn a one shot responder into a real assistant.</p></div></div>", link("Supabase", "https://supabase.com/docs")),
]
for anchor, html in inserts:
    if src.count(anchor) == 1:
        src = src.replace(anchor, anchor + html, 1)
    else:
        print("WARN anchor x" + str(src.count(anchor)) + ": " + anchor[:40])

script = """
<script>
(function(){
  var els = document.querySelectorAll('figure, h2, .about, .glance, .roadmap, .appendix, table.ba, table.dns, .termwrap, details.docs');
  els.forEach(function(el){ el.classList.add('reveal'); });
  if ('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold:0.06, rootMargin:'0px 0px -40px 0px' });
    els.forEach(function(el){ io.observe(el); });
  } else { els.forEach(function(el){ el.classList.add('in'); }); }
  var btn = document.createElement('a');
  btn.id='totop'; btn.href='#cover'; btn.textContent='\\u2191'; btn.setAttribute('aria-label','Back to top');
  document.body.appendChild(btn);
  addEventListener('scroll', function(){ btn.classList.toggle('show', window.scrollY > 520); });
})();
</script>
"""

out = src.replace("</style>", screen_css + "</style>", 1).replace("</body>", script + "</body>", 1)
import os
os.makedirs("docs", exist_ok=True)
open("site.html", "w", encoding="utf-8").write(out)
open("docs/index.html", "w", encoding="utf-8").write(out)   # GitHub Pages landing
print("site.html + docs/index.html written:", len(out), "bytes")
