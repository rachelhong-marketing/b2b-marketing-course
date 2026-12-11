#!/usr/bin/env python3
"""Build the course into site/. Python standard library only.

    python3 build.py          the free version for GitHub: site/
    python3 build.py --web    the website version with the email-gated download: site-web/

content/modules.py     the nine modules, in English and 中文
content/articles/      the English articles the course links to (read/ pages)
attribution/           the interactive attribution mini course (module 4)
Output: site/index.html (the course), site/read/*.html (articles), site/attribution/ (interactive lessons)."""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEB = "--web" in sys.argv
OUT = ROOT / ("site-web" if WEB else "site")
sys.path.insert(0, str(ROOT / "content"))
from modules import MODULES, SITE  # noqa: E402
from tools import TOOLS  # noqa: E402
from translations_long import ARTICLES as LONG  # noqa: E402
from translations_short import ARTICLES as SHORT  # noqa: E402

esc = html.escape
AUTHOR = "Rachel Hong"
LINKEDIN = "https://www.linkedin.com/in/rachelhongatbaruch/"
DROP = re.compile(r"(?i)^©|coaching client|mentee|book a (call|session)|schedule a (call|chat)|reach out if|rewrite their resumes|building a resume for")
RENAME = {"en-ai-marketing-tools": "ai-marketing-tools-b2b-uses", "en-ai-creative-tools": "ai-creative-tools", "en-ai-creators-to-follow": "ai-creators-to-follow"}


def load_articles():
    arts = {a["slug"]: a for a in LONG + SHORT}
    for f in sorted((ROOT / "content" / "articles").glob("_en_*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        blocks, ul = [], []
        for tag, txt in d["blocks"]:
            if DROP.search(txt):
                continue
            if tag == "li":
                ul.append(txt)
                continue
            if ul:
                blocks.append(("ul", ul)); ul = []
            blocks.append((tag, txt))
        if ul:
            blocks.append(("ul", ul))
        slug = RENAME.get(d["slug"], d["slug"])
        arts[slug] = dict(slug=slug, title=d["title"], blocks=blocks)
    return arts


READ_CSS = """
:root{--ink:#0f1a2e;--navy:#0f2245;--gold:#b8944a;--paper:#fbfaf7;--muted:#5f6b82;--line:rgba(15,34,69,.14)}
*{box-sizing:border-box;margin:0;padding:0}body{font-family:'Outfit',system-ui,sans-serif;background:var(--paper);color:var(--ink);line-height:1.7;font-size:17px}
h1,h2,h3{font-family:'Fraunces',Georgia,serif;font-weight:400;color:var(--navy);letter-spacing:-.01em;line-height:1.15}
.top{border-bottom:1px solid var(--line);padding:1rem 22px;display:flex;justify-content:space-between;gap:1rem}.top a{color:var(--muted);text-decoration:none;font-size:.78rem;letter-spacing:.12em;text-transform:uppercase}.top a:hover{color:var(--navy)}
main{max-width:700px;margin:0 auto;padding:3rem 22px 4rem}h1{font-size:clamp(2rem,5vw,3rem);margin-bottom:1.6rem}h2{font-size:1.6rem;margin:2.2rem 0 .6rem}h3{font-size:1.25rem;margin:1.6rem 0 .4rem}
p{margin-bottom:1.1rem;font-size:1.05rem}ul,ol{margin:0 0 1.3rem 1.4rem}li{margin-bottom:.5rem}main>p:first-of-type{font-size:1.18rem;color:#25314a}
.foot{margin-top:3rem;padding-top:1rem;border-top:1px solid var(--line);color:var(--muted);font-size:.88rem}
"""
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300;9..144,400;9..144,600&family=Outfit:wght@300;400;500;600&display=swap" rel="stylesheet">'


def blocks_html(blocks):
    out = []
    for tag, val in blocks:
        if tag in ("ul", "ol"):
            out.append(f"<{tag}>" + "".join(f"<li>{esc(x)}</li>" for x in val) + f"</{tag}>")
        elif tag in ("h2", "h3", "h4"):
            t = "h3" if tag == "h4" else tag
            out.append(f"<{t}>{esc(val)}</{t}>")
        else:
            out.append(f"<p>{esc(val)}</p>")
    return "\n".join(out)


def read_page(a, module_id):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(a['title'])}</title>{FONTS}<style>{READ_CSS}</style></head>
<body><div class="top"><a href="../index.html#m-{module_id}">&larr; Back to the course</a><a href="{LINKEDIN}" target="_blank" rel="noopener">{AUTHOR}</a></div>
<main><h1>{esc(a['title'])}</h1>{blocks_html(a['blocks'])}<p class="foot">From the B2B Marketing course by {AUTHOR}.</p></main></body></html>"""


UI = {
 "en": dict(title="B2B Marketing from Zero to Pipeline", tag="A bilingual mini course", lead="Nine short modules on how B2B marketing really works: the software and teams behind it, the channels, the tools, the measurement and the people. Built from my own articles and 14+ years of working in digital marketing and analytics. Pick a module, try the exercise, check yourself, then go deeper.",
  made="Examples are illustrative.", live="Try it live", watch="Watch: Lead vs. Contact in 34 seconds", getCheck="Get the free cheat sheet", gT="Free cheat sheet + monthly audit checklist", gD="A two-page PDF: the attribution chain, the rules that keep it intact, the models, and a monthly data audit you can run in Salesforce. Enter your name and email to download it.", gN="First name", gE="Email", gC="Also email me new lessons and tips. I can unsubscribe at any time.", gBEn="Download the English PDF", gBZh="Download the Chinese PDF", gOk="Thanks! Your download should start now. If it did not, use the links below.", gEn="English PDF", gZh="Chinese PDF", gErr="Please enter your name and a valid email.", progress="complete", why="Why it matters", ideas="Key ideas", real="In real life", todo="Try it", quiz="Check yourself", deeper="Go deeper", enL="Read in English", zhL="阅读中文原文",
  done="Mark module complete", undone="Completed ✓", min="min", score="Score", reset="Reset", openI="Open the interactive lessons", print="Print or save as PDF", plan="Your plan", start="Start", about="About", footer="Made by Rachel Hong. MIT license.", moreT="Want more?", moreD="Read the blog, browse the resources, or see how I can help.", moreBlog="Read the blog", moreRes="Browse the resources", moreHome="Visit Accelerator Consulting", modules="Modules"),
 "zh": dict(title="B2B 营销入门课：从 0 到 1", tag="中英双语迷你课", lead="九个短模块，讲清楚 B2B 营销到底是怎么运转的：背后的软件和团队、渠道、工具、衡量和人。内容来自我自己写的文章，以及我在数字营销和数据分析领域 14 年以上的工作经验。选一个模块，做练习，测一测，再深入阅读。",
  made="示例仅作说明。", live="现场试试", watch="看一看：34 秒讲清 Lead 和 Contact", getCheck="获取免费速查表", gT="免费速查表 + 每月数据体检清单", gD="一份两页的 PDF：归因链条、保持链条完整的规则、归因模型，以及一个可以在 Salesforce 里做的月度数据体检。填写姓名和邮箱即可下载。", gN="名字", gE="邮箱", gC="同时邮件通知我新的课程和技巧。我可以随时退订。", gBEn="下载英文版 PDF", gBZh="下载中文版 PDF", gOk="谢谢！下载应该已经开始。如果没有，请点下面的链接。", gEn="英文版 PDF", gZh="中文版 PDF", gErr="请填写姓名和有效的邮箱。", progress="已完成", why="为什么重要", ideas="核心要点", real="真实工作里", todo="动手试试", quiz="测一测", deeper="深入阅读", enL="Read in English", zhL="阅读中文原文",
  done="标记本模块已完成", undone="已完成 ✓", min="分钟", score="得分", reset="重置", openI="打开互动课", print="打印或存为 PDF", plan="你的计划", start="开始", about="关于", footer="作者：Rachel Hong。MIT 许可。", moreT="想了解更多？", moreD="看看博客文章、浏览资源，或者了解我能怎么帮你。", moreBlog="阅读博客", moreRes="浏览资源", moreHome="访问 Accelerator Consulting", modules="模块"),
}

PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>B2B Marketing from Zero to Pipeline | A bilingual mini course</title>
<meta name="description" content="Nine short, bilingual (English and Chinese) modules on how B2B marketing really works, built from Rachel Hong's own articles. Free.">
<meta property="og:type" content="website"><meta property="og:title" content="B2B Marketing from Zero to Pipeline | A bilingual mini course"><meta property="og:description" content="Nine short, bilingual (English and Chinese) modules on how B2B marketing really works, with hands-on activities. Free.">__OG__
__FONTS__
<style>
:root{--ease:cubic-bezier(.23,1,.32,1);--ink:#0f1a2e;--navy:#0f2245;--gold:#b8944a;--paper:#fbfaf7;--soft:#f3f0ea;--muted:#5f6b82;--line:rgba(15,34,69,.14);--ok:#15803d;--ok-bg:#e8f5ec;--bad:#c2410c;--bad-bg:#fdeee6}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:74px}
body{font-family:'Outfit','PingFang SC','Noto Sans SC','Microsoft YaHei',system-ui,sans-serif;background:var(--paper);color:var(--ink);line-height:1.65;font-size:17px;-webkit-text-size-adjust:100%}
h1,h2,h3{font-family:'Fraunces',Georgia,'Songti SC',serif;font-weight:400;color:var(--navy);letter-spacing:-.01em;line-height:1.15}
a{color:inherit}.wrap{max-width:1120px;margin:0 auto;padding:0 22px}
.label{font-size:.74rem;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);font-weight:600}html[lang=zh] .label{letter-spacing:.1em}
header.bar{position:sticky;top:0;z-index:30;background:rgba(251,250,247,.93);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
header.bar .wrap{display:flex;align-items:center;justify-content:space-between;gap:1rem;height:56px}
.brand{font-family:'Fraunces',serif;color:var(--navy);text-decoration:none;font-size:1.05rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
main{min-width:0}
.bar .right{display:flex;align-items:center;gap:1rem}.bar .prog{font-size:.8rem;color:var(--muted);white-space:nowrap}
.lang{display:flex;border:1px solid var(--navy)}.lang button{white-space:nowrap;font:inherit;font-size:.78rem;padding:.2rem .7rem;border:0;background:transparent;color:var(--navy);cursor:pointer;transition:background-color 160ms var(--ease),color 160ms var(--ease)}.lang button[aria-pressed=true]{background:var(--navy);color:var(--paper)}
.meter{height:3px;background:var(--line)}.meter i{display:block;height:100%;width:0;background:var(--gold);transition:width 400ms var(--ease)}
.hero{padding:4.5rem 22px 3rem}.hero h1{font-size:clamp(2.3rem,6vw,4.2rem);font-weight:300;margin:.8rem 0 1.1rem;max-width:13em}.hero p{color:var(--muted);max-width:640px;font-size:1.05rem}.hero .meta{margin-top:1.2rem;font-size:.84rem;color:var(--muted)}
.layout{display:grid;grid-template-columns:230px 1fr;gap:3.5rem;align-items:start}
.side{position:sticky;top:78px}.side ol{list-style:none;border-left:1px solid var(--line)}
.side a{display:flex;gap:.7rem;padding:.45rem .8rem;text-decoration:none;font-size:.9rem;color:var(--muted);margin-left:-1px;border-left:2px solid transparent;transition:color 160ms var(--ease),border-color 160ms var(--ease)}
.side a.on{color:var(--navy);border-left-color:var(--gold)}.side a .n{color:var(--gold);font-weight:600;min-width:1.1rem}.side a .tick{margin-left:auto;color:var(--ok);opacity:0}.side a.done .tick{opacity:1}
@media (hover:hover) and (pointer:fine){.side a:hover{color:var(--navy)}}
.module{padding:3rem 0;border-top:1px solid var(--line)}.module:first-child{border-top:0;padding-top:0}
.module h2{font-size:clamp(1.8rem,4vw,2.5rem);margin:.5rem 0 1rem}
.block{margin:1.8rem 0}.block h3{font-family:'Outfit',sans-serif;font-size:.74rem;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);font-weight:600;margin-bottom:.6rem}html[lang=zh] .block h3{letter-spacing:.08em}
.why{font-size:1.1rem;color:#25314a;max-width:42em}
.ideas{margin-left:1.2rem;max-width:44em}.ideas li{margin-bottom:.55rem}.ideas li::marker{color:var(--gold)}
.real{border-left:3px solid var(--gold);background:var(--soft);padding:1rem 1.2rem;max-width:44em;font-size:1rem}
.todo label{display:flex;gap:.7rem;align-items:flex-start;padding:.45rem 0;border-bottom:1px solid var(--line);cursor:pointer;max-width:44em}.todo input{margin-top:.35rem;accent-color:var(--navy);width:1rem;height:1rem;flex:none}
.todo input:checked+span{color:var(--muted);text-decoration:line-through}
.q{margin-bottom:1.3rem;max-width:44em}.q p.qt{font-weight:600;margin-bottom:.5rem}.q .opts{display:grid;gap:.4rem}
.opt{font:inherit;text-align:left;padding:.55rem .85rem;border:1px solid var(--line);background:#fff;cursor:pointer;color:var(--ink);transition:border-color 160ms var(--ease),background-color 160ms var(--ease),transform 160ms var(--ease)}.opt:active{transform:scale(.98)}
@media (hover:hover) and (pointer:fine){.opt:not(:disabled):hover{border-color:var(--navy)}}
.opt.right{border-color:var(--ok);background:var(--ok-bg)}.opt.wrong{border-color:var(--bad);background:var(--bad-bg)}.opt:disabled{cursor:default}
.expl{font-size:.9rem;color:#25314a;margin-top:.4rem}.scoreline{font-family:'Fraunces',serif;font-size:1.2rem;color:var(--navy)}
.deeper{display:grid;gap:.4rem;max-width:44em}.deeper a{display:flex;justify-content:space-between;gap:1rem;padding:.6rem .8rem;border:1px solid var(--line);background:#fff;text-decoration:none;font-size:.94rem;transition:border-color 160ms var(--ease)}
@media (hover:hover) and (pointer:fine){.deeper a:hover{border-color:var(--navy)}}.deeper small{color:var(--gold);font-weight:600;white-space:nowrap;font-size:.74rem;letter-spacing:.1em;text-transform:uppercase}
.btn{display:inline-block;font:inherit;cursor:pointer;border:1px solid var(--navy);background:var(--navy);color:var(--paper);padding:.6rem 1.3rem;font-size:.8rem;letter-spacing:.1em;text-transform:uppercase;text-decoration:none;transition:background-color 160ms var(--ease),transform 160ms var(--ease)}html[lang=zh] .btn{letter-spacing:.05em}.btn:active{transform:scale(.97)}.btn.ghost{background:transparent;color:var(--navy)}
@media (hover:hover) and (pointer:fine){.btn:hover{background:var(--gold);border-color:var(--gold);color:#fff}.btn.ghost:hover{background:transparent;color:var(--gold)}}
.actions{display:flex;gap:.7rem;flex-wrap:wrap;margin-top:1.6rem}
.interactive{padding:1.1rem 1.2rem;border:1px solid var(--navy);background:#fff;max-width:44em}
.tool{border:1px solid var(--line);background:#fff;padding:1.2rem 1.3rem;max-width:44em;overflow-x:auto}.slabel{min-width:15em}
.tool .tt{font-weight:600;margin-bottom:.4rem;color:var(--navy)}.tool .ti{font-size:.92rem;color:var(--muted);margin-bottom:.8rem}
.trow{padding:.8rem 0;border-top:1px solid var(--line)}.trow>p{font-size:.97rem}.chipsrow{display:flex;flex-wrap:wrap;gap:.4rem;margin-top:.45rem}
.opt.sm{padding:.35rem .75rem;font-size:.86rem;width:auto}.opt.sel{border-color:var(--navy);background:var(--navy);color:var(--paper)}
.tool table{width:100%;border-collapse:collapse;font-size:.92rem;margin-top:.7rem}.tool td,.tool th{padding:.45rem .4rem;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}.tool th{color:var(--navy);font-weight:600}
.yes{color:var(--ok);font-weight:600}.no{color:var(--bad);font-weight:600}
.step{display:flex;align-items:center;gap:.6rem;margin:.3rem 0;font-size:.92rem}.step b{min-width:2.4rem;text-align:center;font-size:1.05rem;color:var(--navy)}.step .opt{padding:.15rem .6rem;width:auto}
.pass{color:var(--ok);font-weight:600}.hold{color:var(--muted)}.warnline{display:block;color:var(--bad);font-size:.8rem}
.result{margin-top:.9rem;padding:.9rem 1rem;border-left:3px solid var(--gold);background:var(--soft)}.result h4{font-family:'Fraunces',serif;font-weight:400;font-size:1.15rem;color:var(--navy);margin-bottom:.2rem}
.gbtns{display:flex;flex-wrap:wrap;gap:.6rem}.gate{display:grid;gap:.8rem;max-width:26em;margin-top:1.2rem}.gf{display:grid;gap:.2rem;font-size:.84rem;color:var(--muted)}.gf input{font:inherit;padding:.55rem .65rem;border:1px solid var(--line);background:#fff}.gf input:focus{outline:2px solid var(--gold);outline-offset:1px}.gc{display:flex;gap:.6rem;align-items:flex-start;font-size:.86rem;color:#25314a}.gc input{margin-top:.3rem;accent-color:var(--navy)}.gerr{color:var(--bad);font-size:.86rem;min-height:1.2em}.gok{margin-top:1.2rem}
.stl{margin:.4rem 0 .6rem 1.1rem;font-size:.92rem}.stl li{margin:.25rem 0}.cmp{overflow-x:auto}.cmp th.cmpb,.cmp td.cmpb{background:var(--soft)}.cmp th[scope=row]{color:var(--gold);font-weight:600;white-space:nowrap}.tmap{margin-top:.6rem}.mrow{display:grid;grid-template-columns:7.5rem 1fr;gap:.6rem;align-items:center}.mlabel{font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);font-weight:600}html[lang=zh] .mlabel{letter-spacing:.06em}
.mnodes{display:flex;flex-wrap:wrap;gap:.4rem}.mnode{font:inherit;font-size:.86rem;padding:.4rem .8rem;border:1px solid var(--navy);background:#fff;color:var(--navy);cursor:pointer;transition:background-color 160ms var(--ease),color 160ms var(--ease),opacity 160ms var(--ease),transform 160ms var(--ease)}.mnode:active{transform:scale(.97)}
.mnode.sys{border-style:dashed;background:var(--soft)}.mnode.sel{background:var(--navy);color:var(--paper)}.mnode.link{border-color:var(--gold);background:#fbf3df}.mnode.dim{opacity:.35}
.marrow{text-align:center;color:var(--gold);line-height:1;padding:.2rem 0 .2rem 7.5rem}
@media (hover:hover) and (pointer:fine){.mnode:hover{border-color:var(--gold)}}
@media (max-width:860px){.mrow{grid-template-columns:1fr;gap:.3rem}.marrow{padding-left:0}}
.jtrack{list-style:none;position:relative;display:grid;grid-template-columns:repeat(var(--n),1fr);margin:1rem 0 .4rem;padding-top:.2rem}
.jtrack::before{content:"";position:absolute;left:calc(50%/var(--n));right:calc(50%/var(--n));top:1.3rem;height:3px;background:var(--line)}
.jst{position:relative;text-align:center;display:flex;flex-direction:column;align-items:center;gap:.4rem}
.jst button{font:inherit;width:2.2rem;height:2.2rem;border-radius:50%;border:2px solid var(--navy);background:#fff;color:var(--navy);cursor:pointer;display:grid;place-items:center;position:relative;z-index:1;transition:background-color 300ms var(--ease),color 300ms var(--ease)}
.jst.past button,.jst.on button{background:var(--navy);color:var(--paper)}.jn{font-weight:600;font-size:.9rem}
.jl{font-size:.78rem;line-height:1.25;color:var(--muted);padding:0 .15rem}.jst.on .jl{color:var(--navy);font-weight:600}
.jtoken{position:absolute;z-index:0;left:calc(var(--p)*100% - 1.5rem);top:-.2rem;width:3rem;height:3rem;border-radius:50%;border:2px solid var(--gold);background:rgba(184,148,74,.18);transition:left 800ms var(--ease);list-style:none}
.jctl{display:flex;gap:.5rem;margin:.8rem 0 .2rem}.jctl .btn{padding:.4rem .9rem;font-size:.78rem}
.jcap{margin-top:.6rem;padding:.9rem 1rem;border-left:3px solid var(--gold);background:var(--soft);animation:fadeup 500ms var(--ease)}.jcap h4{font-family:'Fraunces',serif;font-weight:400;font-size:1.15rem;color:var(--navy);margin-bottom:.15rem}.jcap p{font-size:.95rem}.jcap .miss{margin-top:.4rem;color:var(--bad);font-size:.88rem}
.funnel{display:grid;gap:.3rem;margin-top:.6rem}.tier{margin:0 auto;width:var(--w);padding:.7rem 1rem;text-align:center;border:1px solid var(--line);background:#fff;transition:background-color 300ms var(--ease),color 300ms var(--ease)}.tier b{display:block;font-family:'Fraunces',serif;font-weight:400;font-size:1.05rem}.tier span{font-size:.82rem;color:var(--muted)}
.tier.on{background:var(--navy);color:var(--paper);border-color:var(--navy);animation:pop 450ms var(--ease)}.tier.on span{color:rgba(251,250,247,.8)}
.sbar{position:relative;height:.7rem;background:var(--soft);margin-top:.25rem}.sbar i{display:block;height:100%;background:var(--muted);transform-origin:left;animation:grow 700ms var(--ease)}.sbar i.ok{background:var(--ok)}.sbar u{position:absolute;top:-.25rem;bottom:-.25rem;border-left:2px dashed var(--navy)}.snum{font-weight:600;color:var(--navy)}
.mart{display:block;width:100%;height:clamp(110px,18vw,190px);object-fit:cover;margin:.2rem 0 1.2rem;border:1px solid var(--line);background:var(--soft)}
@keyframes grow{from{transform:scaleX(0)}}@keyframes pop{from{transform:scale(.96);opacity:.7}}@keyframes fadeup{from{opacity:0;transform:translateY(6px)}}
@media (max-width:860px){.jtrack{grid-template-columns:1fr;height:calc(var(--n)*3.4rem);padding-top:0}.jtrack::before{left:1.1rem;right:auto;top:1.7rem;bottom:1.7rem;width:3px;height:auto}.jst{flex-direction:row;height:3.4rem;gap:.8rem;text-align:left;justify-content:flex-start}.jl{font-size:.9rem}.jtoken{left:-.4rem;top:calc(var(--p)*100% - 1.5rem);transition:top 800ms var(--ease)}}
.clip{width:100%;max-width:44em;display:block;border:1px solid var(--line);background:#fff}
.week{margin-bottom:1.2rem}.week h4{font-family:'Fraunces',serif;font-weight:400;font-size:1.2rem;color:var(--navy);margin-bottom:.2rem}
.more{margin-bottom:1.6rem}.more h2{margin:0 0 .3rem;font-size:1.3rem}.more p{margin:0 0 .9rem;color:var(--ink)}.morelinks{display:flex;flex-wrap:wrap;gap:.6rem}.btn.alt{background:transparent;color:var(--navy)}
footer{padding:2.5rem 0;border-top:1px solid var(--line);color:var(--muted);font-size:.84rem}
@media (max-width:860px){.slabel{min-width:0;flex:1}.layout{grid-template-columns:1fr}.side{display:none}.bar .prog{display:none}.hero{padding:3rem 22px 2rem}}
@media print{header.bar,.side,.actions,.hero,footer,.meter{display:none!important}.layout{display:block}.module:not(.printme){display:none}.module.printme{border:0}.js-only{display:none}body{font-size:14px}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style></head>
<body>
<header class="bar"><div class="wrap"><a class="brand" href="#top" id="brand"></a><div class="right"><span class="prog" id="prog"></span><div class="lang" role="group" aria-label="Language"><button id="b-en" aria-pressed="true">EN</button><button id="b-zh" aria-pressed="false">中文</button></div></div></div><div class="meter"><i id="meter"></i></div></header>
<div class="wrap hero" id="top"><span class="label" id="h-tag"></span><h1 id="h-title"></h1><p id="h-lead"></p><p class="meta" id="h-meta"></p></div>
<div class="wrap"><div class="layout"><aside class="side"><ol id="side"></ol></aside><main id="mods"></main></div></div>
<footer><div class="wrap" id="foot"></div></footer>
__STATICFORMS__
<script>
"use strict";
const UI = __UI__, MODULES = __MODULES__, TOOLS = __TOOLS__, WEB = __WEB__;
let lang = (function(){try{return localStorage.getItem("lang")}catch(e){return null}})() || ((navigator.language||"").toLowerCase().startsWith("zh") ? "zh" : "en");
let ST = (function(){try{return JSON.parse(localStorage.getItem("b2bcourse")||"{}")}catch(e){return {}}})();
ST.done = ST.done||{}; ST.todo = ST.todo||{}; ST.ans = ST.ans||{};
const save = () => { try{localStorage.setItem("b2bcourse", JSON.stringify(ST))}catch(e){} };
const u = k => UI[lang][k], esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
function deeperHtml(m){
  return m.deeper.map(d => {
    let h = "";
    if (WEB && lang === "zh" && d.zh) h += `<a href="${esc(d.zhUrl)}" target="_blank" rel="noopener"><span>${esc(d.t_zh)}</span><small>${u("zhL")}</small></a>`;
    if (lang === "zh" && d.en && !d.zh) h += `<a href="read/${esc(d.en)}.html"><span>${esc(d.t_en)}</span><small>EN</small></a>`;
    if (lang === "zh" && d.en && d.zh) h += `<a href="read/${esc(d.en)}.html"><span>${esc(d.t_en)}</span><small>EN</small></a>`;
    if (lang === "en") { if (d.en) h += `<a href="read/${esc(d.en)}.html"><span>${esc(d.t_en)}</span><small>${u("enL")}</small></a>`; }
    return h;
  }).join("");
}
function moduleHtml(m, i){
  const L = x => x[lang], id = m.id, done = !!ST.done[id];
  const todo = (m.weeks ? [] : L(m.todo)).map((t,k)=>{const key=id+":"+k;return `<label><input type="checkbox" data-todo="${key}" ${ST.todo[key]?"checked":""}><span>${esc(t)}</span></label>`}).join("");
  const weeks = m.weeks ? m.weeks.map((w,wi)=>`<div class="week"><h4>${esc(L(w.title))}</h4><div class="todo">${L(w.items).map((t,k)=>{const key=id+":w"+wi+":"+k;return `<label><input type="checkbox" data-todo="${key}" ${ST.todo[key]?"checked":""}><span>${esc(t)}</span></label>`}).join("")}</div></div>`).join("") : "";
  const qs = m.quiz.map((q,qi)=>{const a = (ST.ans[id]||[])[qi]; const has = a!==undefined && a!==null;
    return `<div class="q"><p class="qt">${qi+1}. ${esc(L(q.q))}</p><div class="opts">${L(q.o).map((o,oi)=>{let c=""; if(has){ if(oi===q.a) c="right"; else if(oi===a) c="wrong"; } return `<button class="opt ${c}" data-q="${id}:${qi}:${oi}" ${has?"disabled":""}>${esc(o)}</button>`}).join("")}</div>${has?`<p class="expl">${a===q.a?"✓":"✕"} ${esc(L(q.e))}</p>`:""}</div>`}).join("");
  const ans = ST.ans[id]||[]; const all = m.quiz.length && m.quiz.every((q,qi)=>ans[qi]!==undefined && ans[qi]!==null);
  const sc = all ? `<p class="scoreline">${u("score")}: ${m.quiz.filter((q,qi)=>ans[qi]===q.a).length} / ${m.quiz.length} · <button class="btn ghost" data-resetq="${id}">${u("reset")}</button></p>` : "";
  const inter = m.interactive ? `<div class="block"><div class="interactive"><a class="btn" href="${esc(m.interactive)}">${u("openI")} →</a></div></div>` : "";
  return `<section class="module ${m.plan?"printme":""}" id="m-${id}"><span class="label">${lang==="zh"?"模块":"Module"} ${i} · ~${m.minutes} ${u("min")}</span><h2>${esc(L(m.title))}</h2>${m.art?`<img class="mart" src="${esc(m.art)}" alt="" >`:""}
  <div class="block"><h3>${u("why")}</h3><p class="why">${esc(L(m.why))}</p></div>
  <div class="block"><h3>${u("ideas")}</h3><ul class="ideas">${L(m.ideas).map(x=>`<li>${esc(x)}</li>`).join("")}</ul></div>
  <div class="block"><h3>${u("real")}</h3><div class="real">${esc(L(m.real))}</div></div>
  ${m.clip?`<div class="block"><h3>${u("watch")}</h3><video class="clip" controls playsinline preload="metadata" src="${esc(m.clip)}-${lang}.mp4"></video></div>`:""}
  ${(m.tools||[]).map((tid,ti)=>`<div class="block">${ti===0?`<h3>${u("live")}</h3>`:""}<div class="tool" id="tool-${tid}"></div></div>`).join("")}
  ${inter}
  <div class="block"><h3>${m.plan?u("plan"):u("todo")}</h3><div class="todo">${todo}</div>${weeks}${m.plan?`<div class="actions js-only"><button class="btn" data-print>${u("print")}</button></div>`:""}</div>
  ${m.quiz.length?`<div class="block"><h3>${u("quiz")}</h3>${qs}${sc}</div>`:""}
  <div class="block"><h3>${u("deeper")}</h3><div class="deeper">${deeperHtml(m)}</div></div>
  <div class="actions"><button class="btn ${done?"ghost":""}" data-done="${id}">${done?u("undone"):u("done")}</button>${WEB&&(id==="measure-and-attribute"||id==="thirty-day-plan")?`<a class="btn ghost" href="#get-checklist">${u("getCheck")}</a>`:""}</div></section>`;
}
function gateHtml(){
  return `<section class="module" id="get-checklist"><span class="label">PDF</span><h2>${u("gT")}</h2><p class="why">${u("gD")}</p>
  <form id="gate" class="gate" name="b2b-course-checklist" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="javascript:void(0)">
   <input type="hidden" name="form-name" value="b2b-course-checklist"><input type="hidden" name="language" value="${lang}"><p style="display:none"><label>Don't fill this out <input name="bot-field"></label></p>
   <label class="gf"><span>${u("gN")}</span><input type="text" name="name" required autocomplete="given-name"></label>
   <label class="gf"><span>${u("gE")}</span><input type="email" name="email" required autocomplete="email"></label>
   <label class="gc"><input type="checkbox" name="consent" value="yes"> <span>${u("gC")}</span></label>
   <div class="gbtns"><button class="btn" type="submit" name="pdf" value="en">${u("gBEn")}</button><button class="btn" type="submit" name="pdf" value="zh">${u("gBZh")}</button></div><p class="gerr" id="gerr"></p></form>
  <div class="gok" id="gok" hidden><p>${u("gOk")}</p><div class="deeper"><a href="${GATE_EN}" download><span>${u("gEn")}</span><small>PDF</small></a><a href="${GATE_ZH}" download><span>${u("gZh")}</span><small>PDF</small></a></div></div></section>`;
}
function render(){
  document.documentElement.lang = lang;
  document.title = u("title");
  $("#brand").textContent = u("title"); $("#h-tag").textContent = u("tag"); $("#h-title").textContent = u("title"); $("#h-lead").textContent = u("lead"); $("#h-meta").textContent = u("made");
  $("#b-en").setAttribute("aria-pressed", lang==="en"); $("#b-zh").setAttribute("aria-pressed", lang==="zh");
  $("#side").innerHTML = MODULES.map((m,i)=>`<li><a href="#m-${m.id}" data-side="${m.id}" class="${ST.done[m.id]?"done":""}"><span class="n">${i}</span>${esc(m.title[lang])}<span class="tick">✓</span></a></li>`).join("");
  $("#mods").innerHTML = MODULES.map(moduleHtml).join("") + (WEB ? gateHtml() : "");
  if(WEB && ST.gate){ const f=$("#gate"), ok=$("#gok"); if(f&&ok){ f.hidden=true; ok.hidden=false; } }
  const n = MODULES.filter(m=>ST.done[m.id]).length;
  $("#prog").textContent = `${n} / ${MODULES.length} ${u("progress")}`; $("#meter").style.width = (n/MODULES.length*100)+"%";
  const SITE = "__SITE__", q = "?utm_source=course&utm_medium=referral&utm_campaign=b2b-course";
  $("#foot").innerHTML = !WEB ? `<p>${u("footer")}</p>` : `<div class="more"><h2>${u("moreT")}</h2><p>${u("moreD")}</p><div class="morelinks"><a class="btn" href="${SITE}${lang==="zh"?"blog-zh.html":"blog-en.html"}${q}">${u("moreBlog")}</a><a class="btn" href="${SITE}${lang==="zh"?"resources-zh.html":"resources.html"}${q}">${u("moreRes")}</a><a class="btn alt" href="${SITE}${q}">${u("moreHome")}</a></div></div><p>${u("footer")}</p>`;
  Object.keys(TOOLS).forEach(toolRender);
  observe();
}

/* ---------- hands-on activities ---------- */
const TS = {};
const Lx = x => x[lang];
function tinit(t){ return t.kind==="journey" ? {i:0,timer:null,started:false} : t.kind==="stages" ? {sel:0} : (t.kind==="themes"||t.kind==="teams"||t.kind==="funnel") ? {sel:null} : t.kind==="score" ? {p:[20,40,20],th:100} : {ans:[]}; }
function toolRender(id){ const t = TOOLS[id], el = document.getElementById("tool-"+id); if(!el) return; const s = TS[id] = TS[id] || tinit(t);
  if(t.kind==="journey" && s.timer){ clearInterval(s.timer); s.timer=null; }
  el.innerHTML = ({match:rPick,scenarios:rPick,themes:rThemes,teams:rTeams,funnel:rFunnel,journey:rJourney,score:rScore,chooser:rChoose,stages:rStages,compare:rCompare})[t.kind](id,t,s);
  if(t.kind==="journey") journeyWatch(id,el); }
function okAns(k, a){ return Array.isArray(k.a) ? k.a.includes(a) : k.a === a; }
function rPick(id,t,s){
  const opts = t.kind==="match" ? Lx(t.teams) : Lx(t.channels);
  const rows = t.kind==="match" ? t.tasks : t.items;
  const rowsH = rows.map((k,i)=>{ const a = s.ans[i], has = a!==undefined;
    const bs = opts.map((n,oi)=>{ let c=""; if(has){ if(okAns(k,oi)) c="right"; else if(oi===a) c="wrong"; } return `<button class="opt sm ${c}" data-tool="${id}" data-act="m:${i}:${oi}" ${has?"disabled":""}>${esc(n)}</button>`}).join("");
    return `<div class="trow"><p>${esc(Lx(k.t))}</p><div class="chipsrow">${bs}</div>${has?`<p class="expl">${okAns(k,a)?"✓ "+Lx(t.right):"✕ "+Lx(t.wrong)}${lang==="zh"?"。":". "}${esc(Lx(k.e))}</p>`:""}</div>`}).join("");
  const done = rows.every((k,i)=>s.ans[i]!==undefined);
  const sc = done ? `<p class="scoreline" style="margin-top:.8rem">${Lx(t.score)} ${rows.filter((k,i)=>okAns(k,s.ans[i])).length} ${Lx(t.of)} ${rows.length} · <button class="btn ghost" data-tool="${id}" data-act="reset">${Lx(t.reset)}</button></p>` : "";
  return `<p class="tt">${esc(Lx(t.title))}</p>${rowsH}${sc}`;
}
function rThemes(id,t,s){
  const btns = t.themes.map((th,i)=>`<button class="opt sm ${s.sel===i?"sel":""}" data-tool="${id}" data-act="t:${i}">${esc(Lx(th.t))}</button>`).join("");
  let detail = `<p class="ti" style="margin-top:.8rem">${Lx(t.pick)}</p>`;
  if(s.sel!==null){ const th = t.themes[s.sel];
    detail = `<table><tr><th colspan="2">“${esc(Lx(th.t))}”</th></tr>${Lx(t.tests).map((n,i)=>`<tr><td>${esc(n)}</td><td class="${th.r[i]?"yes":"no"}">${th.r[i]?"✓ "+Lx(t.yes):"✕ "+Lx(t.no)}</td></tr>`).join("")}</table><p class="expl" style="margin-top:.6rem">${esc(Lx(th.e))}</p>`; }
  return `<p class="tt">${esc(Lx(t.title))}</p><p class="ti">${esc(Lx(t.intro))}</p><div class="chipsrow">${btns}</div>${detail}<p class="expl" style="margin-top:.8rem">${esc(Lx(t.takeaway))}</p>`;
}

/* ---------- animated journey, funnel ---------- */
function jCaption(t,s){ const st = t.steps[s.i]; return `<div class="jcap"><h4>${s.i+1}. ${esc(Lx(st.n))}</h4><p>${esc(Lx(st.d))}</p>${st.m?`<p class="miss"><b>${Lx(t.miss)}</b> ${esc(Lx(st.m))}</p>`:""}</div>`; }
function rJourney(id,t,s){
  const N = t.steps.length;
  const st = t.steps.map((x,i)=>`<li class="jst ${i<s.i?"past":""} ${i===s.i?"on":""}"><button data-tool="${id}" data-act="j:${i}" aria-label="${i+1}. ${esc(Lx(x.n))}"><span class="jn">${i+1}</span></button><span class="jl">${esc(Lx(x.n))}</span></li>`).join("");
  return `<p class="tt">${esc(Lx(t.title))}</p><ol class="jtrack" style="--n:${N};--p:${(s.i+.5)/N}"><li class="jtoken" aria-hidden="true"></li>${st}</ol>
  <div class="jctl"><button class="btn ghost" data-tool="${id}" data-act="jb">←</button><button class="btn" data-tool="${id}" data-act="jplay">${s.timer?Lx(t.pause):Lx(t.play)}</button><button class="btn ghost" data-tool="${id}" data-act="jf">→</button></div>
  <div id="jcap-${id}" aria-live="polite">${jCaption(t,s)}</div>`;
}
function jSet(id,i){
  const t = TOOLS[id], s = TS[id], el = document.getElementById("tool-"+id); if(!el) return;
  s.i = Math.max(0, Math.min(t.steps.length-1, i));
  const tr = el.querySelector(".jtrack"); tr.style.setProperty("--p", (s.i+.5)/t.steps.length);
  tr.querySelectorAll(".jst").forEach((n,k)=>{ n.classList.toggle("on", k===s.i); n.classList.toggle("past", k<s.i); });
  document.getElementById("jcap-"+id).innerHTML = jCaption(t,s);
  if(s.i>=t.steps.length-1) jStop(id);
}
function jStop(id){ const s = TS[id], el = document.getElementById("tool-"+id); if(s.timer){ clearInterval(s.timer); s.timer=null; } const b = el && el.querySelector('[data-act="jplay"]'); if(b) b.textContent = Lx(TOOLS[id].play); }
function jPlay(id){
  const t = TOOLS[id], s = TS[id], el = document.getElementById("tool-"+id); if(s.timer){ jStop(id); return; }
  if(s.i>=t.steps.length-1) jSet(id,0);
  const b = el.querySelector('[data-act="jplay"]'); if(b) b.textContent = Lx(t.pause);
  s.timer = setInterval(()=>{ jSet(id, s.i+1); }, 2600);
}
function journeyWatch(id,el){
  const s = TS[id]; if(s.started || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const o = new IntersectionObserver(es=>{ if(es[0].isIntersecting){ o.disconnect(); if(!s.started){ s.started = true; setTimeout(()=>jPlay(id), 700); } } },{threshold:.6});
  o.observe(el);
}
function rFunnel(id,t,s){
  const ch = s.sel===null ? null : t.channels[s.sel];
  const tiers = t.tiers.map((x,i)=>`<div class="tier ${ch && ch.t.includes(i)?"on":""}" style="--w:${[100,78,56][i]}%"><b>${esc(Lx(x.n))}</b><span>${esc(Lx(x.d))}</span></div>`).join("");
  const btns = t.channels.map((c,i)=>`<button class="opt sm ${s.sel===i?"sel":""}" data-tool="${id}" data-act="f:${i}">${esc(Lx(c.n))}</button>`).join("");
  const info = ch ? `<div class="result"><h4>${esc(Lx(ch.n))}</h4><p>${esc(Lx(ch.d))}</p><p class="expl" style="margin-top:.5rem"><b>${Lx(t.formats)}:</b> ${esc(Lx(ch.f))}</p></div>` : `<p class="ti" style="margin-top:.8rem">${Lx(t.pick)}</p>`;
  return `<p class="tt">${esc(Lx(t.title))}</p><div class="funnel">${tiers}</div><div class="chipsrow" style="margin-top:.8rem">${btns}</div>${info}`;
}
function rStages(id,t,s){
  const st = t.stages[s.sel], lb = t.labels;
  const btns = t.stages.map((x,i)=>`<button class="opt sm ${s.sel===i?"sel":""}" data-tool="${id}" data-act="t:${i}">${esc(x.s)}</button>`).join("");
  const tiers = t.stages.map((x,i)=>`<div class="tier ${s.sel===i?"on":""}" style="--w:${[100,78,56][i]}%"><b>${esc(x.s)}</b><span>${esc(Lx(x.n).split(/[:：]/).pop().trim())}</span></div>`).join("");
  const types = st.types.map(x=>`<li><b>${esc(Lx(x.n))}</b> — ${esc(Lx(x.d))}</li>`).join("");
  return `<p class="tt">${esc(Lx(t.title))}</p><div class="funnel">${tiers}</div><div class="chipsrow" style="margin-top:.8rem">${btns}</div><div class="result"><h4>${esc(Lx(st.n))}</h4><p><b>${Lx(lb.mind)}:</b> ${esc(Lx(st.mind))}</p><p class="expl"><b>${Lx(lb.goal)}:</b> ${esc(Lx(st.goal))}</p><p class="expl" style="margin-top:.6rem"><b>${Lx(lb.types)}</b></p><ul class="stl">${types}</ul><p class="expl"><b>${Lx(lb.measure)}:</b> ${esc(Lx(st.measure))}</p><p class="expl"><b>${Lx(lb.cta)}:</b> ${esc(Lx(st.cta))}</p></div>`;
}
function rCompare(id,t,s){
  const rows = t.rows.map(r=>`<tr><th scope="row">${esc(Lx(r.l))}</th><td>${esc(Lx(r.a))}</td><td class="cmpb">${esc(Lx(r.b))}</td></tr>`).join("");
  return `<p class="tt">${esc(Lx(t.title))}</p><div class="cmp"><table><thead><tr><th></th><th>${esc(Lx(t.cols[0]))}</th><th class="cmpb">${esc(Lx(t.cols[1]))}</th></tr></thead><tbody>${rows}</tbody></table></div>`;
}
function rTeams(id,t,s){
  const byId = {}; t.nodes.forEach(n => byId[n.id] = n);
  const sel = s.sel ? byId[s.sel] : null, nb = sel ? sel.w : [];
  const rows = t.rows.map(Lx).map((rl, r) => {
    const btns = t.nodes.filter(n => n.row === r).map(n => `<button class="mnode ${sel && sel.id===n.id ? "sel" : sel && nb.includes(n.id) ? "link" : sel ? "dim" : ""} ${n.id==="mapp"||n.id==="crm" ? "sys" : ""}" data-tool="${id}" data-act="n:${n.id}">${esc(Lx(n.n))}</button>`).join("");
    return `<div class="mrow"><span class="mlabel">${esc(rl)}</span><div class="mnodes">${btns}</div></div>` + (r < 4 ? '<div class="marrow" aria-hidden="true">↓</div>' : "");
  }).join("");
  const panel = sel ? `<div class="result"><h4>${esc(Lx(sel.n))}</h4><p>${esc(Lx(sel.d))}</p><p class="expl" style="margin-top:.5rem"><b>${Lx(t.works)}:</b> ${nb.map(x => esc(Lx(byId[x].n))).join(", ")}</p></div>` : `<p class="ti" style="margin-top:.8rem">${Lx(t.pick)}</p>`;
  return `<p class="tt">${esc(Lx(t.title))}</p><div class="tmap">${rows}</div>${panel}<p class="expl" style="margin-top:.8rem">${esc(Lx(t.takeaway))}</p>`;
}
function rScore(id,t,s){
  const [pr,pa,pv] = s.p; let n = 0;
  const rows = t.leads.map(l=>{ const sc = l.r*pr + l.a*pa + l.v*pv; const go = sc >= s.th; if(go) n++; const kinds = (l.r?1:0)+(l.a?1:0)+(l.v?1:0);
    const did = [l.r?Lx(t.actions)[0]:"", l.a?Lx(t.actions)[1]:"", l.v?`${Lx(t.actions)[2]} ×${l.v}`:""].filter(Boolean).join(", ");
    const mx = Math.max(200, s.th + 40), bar = `<div class="sbar"><i class="${go?"ok":""}" style="width:${Math.min(100, sc/mx*100)}%"></i><u style="left:${s.th/mx*100}%"></u></div>`;
    return `<tr><td><b>${esc(l.n)}</b></td><td>${esc(did)}</td><td style="min-width:7rem"><span class="snum">${sc}</span>${bar}</td><td class="${go?"pass":"hold"}">${go?Lx(t.toSales):Lx(t.nurture)}${go&&kinds===1?`<span class="warnline">${Lx(t.warn)}</span>`:""}</td></tr>`}).join("");
  const st = (lab,idx,val,step)=>`<div class="step"><span class="slabel">${esc(lab)}</span><button class="opt" data-tool="${id}" data-act="${idx}:-10" aria-label="-10">−</button><b>${val}</b><button class="opt" data-tool="${id}" data-act="${idx}:10" aria-label="+10">+</button></div>`;
  const steppers = Lx(t.actions).map((a,i)=>st(a,"p"+i,s.p[i])).join("") + st(Lx(t.th),"h",s.th);
  return `<p class="tt">${esc(Lx(t.title))}</p><p class="ti">${esc(Lx(t.intro))}</p>${steppers}<table><tr><th>${Lx(t.lead)}</th><th>${Lx(t.did)}</th><th>${Lx(t.pts)}</th><th></th></tr>${rows}</table><p class="scoreline" style="margin-top:.8rem">${n} / ${t.leads.length} ${Lx(t.summary)}</p><p class="expl">${esc(Lx(t.takeaway))}</p>`;
}
function chooseResult(a){
  if(a[0]===0) return "early";
  if(a[1]===2) return a[3]===2 ? "fulltime" : "mismatch";
  if(a[1]===0) return a[2]===1 ? "nodir" : "contractor";
  return a[3]===0 ? "mismatch" : "agency";
}
function rChoose(id,t,s){
  const qs = t.qs.map((q,qi)=>`<div class="trow"><p>${esc(Lx(q.q))}</p><div class="chipsrow">${Lx(q.o).map((o,oi)=>`<button class="opt sm ${s.ans[qi]===oi?"sel":""}" data-tool="${id}" data-act="c:${qi}:${oi}">${esc(o)}</button>`).join("")}</div></div>`).join("");
  const done = t.qs.every((q,qi)=>s.ans[qi]!==undefined);
  const r = done ? t.res[chooseResult(s.ans)] : null;
  return `<p class="tt">${esc(Lx(t.title))}</p>${qs}${r?`<div class="result"><div class="label">${Lx(t.result)}</div><h4>${esc(Lx(r.h))}</h4><p>${esc(Lx(r.b))}</p></div><p class="expl" style="margin-top:.7rem">${esc(Lx(t.takeaway))} <button class="btn ghost" data-tool="${id}" data-act="reset">${Lx(t.reset)}</button></p>`:""}`;
}
function toolClick(b){
  const id = b.dataset.tool, t = TOOLS[id], s = TS[id] = TS[id] || tinit(t), p = b.dataset.act.split(":");
  if(p[0]==="j"){ jStop(id); jSet(id,+p[1]); return; }
  if(p[0]==="jb"){ jStop(id); jSet(id,s.i-1); return; }
  if(p[0]==="jf"){ jStop(id); jSet(id,s.i+1); return; }
  if(p[0]==="jplay"){ jPlay(id); return; }
  if(p[0]==="f"){ s.sel = s.sel===+p[1] ? null : +p[1]; toolRender(id); return; }
  if(p[0]==="reset"){ TS[id] = tinit(t); }
  else if(p[0]==="m"){ if(s.ans[+p[1]]===undefined) s.ans[+p[1]] = +p[2]; }
  else if(p[0]==="t"){ s.sel = +p[1]; }
  else if(p[0]==="n"){ s.sel = s.sel === p[1] ? null : p[1]; }
  else if(p[0]==="c"){ s.ans[+p[1]] = +p[2]; }
  else if(p[0][0]==="p"){ const k = +p[0][1]; s.p[k] = Math.max(0, Math.min(100, s.p[k] + +p[1])); }
  else if(p[0]==="h"){ s.th = Math.max(10, Math.min(200, s.th + +p[1])); }
  toolRender(id);
}

function $(s){return document.querySelector(s)}
let io; function observe(){ if(io) io.disconnect(); io = new IntersectionObserver(es=>{es.forEach(e=>{ if(e.isIntersecting){ document.querySelectorAll(".side a").forEach(a=>a.classList.toggle("on", a.dataset.side===e.target.id.slice(2))) } })},{rootMargin:"-30% 0px -60% 0px"}); document.querySelectorAll(".module").forEach(s=>io.observe(s)); }
function keep(fn){ const y = scrollY; fn(); render(); scrollTo(0,y); }
document.addEventListener("click", e => {
  const b = e.target.closest("button"); if(!b) return;
  if(b.dataset.tool){ toolClick(b); return; }
  if(b.id==="b-en"||b.id==="b-zh"){ lang = b.id==="b-zh"?"zh":"en"; try{localStorage.setItem("lang",lang)}catch(_){} keep(()=>{}); return; }
  if(b.dataset.done){ keep(()=>{ ST.done[b.dataset.done] = !ST.done[b.dataset.done]; save(); }); }
  else if(b.dataset.q){ const [id,qi,oi] = b.dataset.q.split(":"); keep(()=>{ (ST.ans[id] = ST.ans[id]||[])[+qi] = +oi; save(); }); }
  else if(b.dataset.resetq){ keep(()=>{ delete ST.ans[b.dataset.resetq]; save(); }); }
  else if(b.dataset.print!==undefined){ window.print(); }
});
document.addEventListener("submit", e => {
  const f = e.target; if(f.id !== "gate") return; e.preventDefault();
  const pick = (e.submitter && e.submitter.value) === "zh" ? "zh" : "en"; const d = new FormData(f); d.set("pdf", pick); const email = String(d.get("email")||"").trim(), name = String(d.get("name")||"").trim();
  if(!name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)){ $("#gerr").textContent = u("gErr"); return; }
  if(String(d.get("bot-field")||"")) return;
  fetch("/", {method:"POST", headers:{"Content-Type":"application/x-www-form-urlencoded"}, body:new URLSearchParams(d).toString()}).catch(()=>{});
  ST.gate = true; save(); f.hidden = true; $("#gok").hidden = false;
  const link = document.querySelectorAll("#gok a")[pick === "zh" ? 1 : 0]; if(link) link.click();
});
document.addEventListener("change", e => { const el = e.target; if(el.dataset.todo){ ST.todo[el.dataset.todo] = el.checked; save(); } });
render();
</script></body></html>
"""


def build():
    arts = load_articles()
    # resolve titles for deeper links and check every local article exists
    mods = []
    module_of = {}
    ORDER = ["teams-and-roles", "pick-the-channels", "content-strategy", "account-based-marketing", "how-b2b-works", "tools-and-automation", "measure-and-attribute", "run-the-team", "thirty-day-plan"]
    for m in sorted(MODULES, key=lambda x: ORDER.index(x["id"])):
        m = json.loads(json.dumps(m))
        if m["id"] == "how-b2b-works" and (ROOT / "clips" / "lead-vs-contact-en.mp4").exists():
            m["clip"] = "clips/lead-vs-contact"
        for ext in ("svg", "jpg"):
            if (ROOT / "art" / f"{m['id']}.{ext}").exists():
                m["art"] = f"art/{m['id']}.{ext}"
                break
        for d in m["deeper"]:
            if d.get("en"):
                if d["en"] not in arts:
                    raise SystemExit(f"missing article: {d['en']}")
                d["t_en"] = arts[d["en"]]["title"]
                module_of.setdefault(d["en"], m["id"])
            if d.get("zh"):
                d["zhUrl"] = (SITE + d["zh"]) if WEB else ""
        mods.append(m)

    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "read").mkdir(parents=True)
    shutil.copytree(ROOT / "attribution", OUT / "attribution")
    if (ROOT / "art").exists():
        (OUT / "art").mkdir()
        for f in list((ROOT / "art").glob("*.jpg")) + list((ROOT / "art").glob("*.svg")):
            shutil.copy(f, OUT / "art" / f.name)
    if (ROOT / "clips").exists():
        shutil.copytree(ROOT / "clips", OUT / "clips")
    for slug, mid in module_of.items():
        (OUT / "read" / f"{slug}.html").write_text(read_page(arts[slug], mid), encoding="utf-8")
    gate_en = "downloads/b2b-attribution-cheatsheet-k7m3q9-en.pdf" if WEB else ""
    gate_zh = "downloads/b2b-attribution-cheatsheet-k7m3q9-zh.pdf" if WEB else ""
    static = ('<form name="b2b-course-checklist" netlify hidden><input type="text" name="name"><input type="email" name="email"><input type="text" name="language"><input type="text" name="pdf"><input type="text" name="consent"></form>' if WEB else "")
    page = PAGE.replace("__STATICFORMS__", static).replace("__FONTS__", FONTS).replace("__UI__", json.dumps(UI, ensure_ascii=False)).replace("__MODULES__", json.dumps(mods, ensure_ascii=False)).replace("__TOOLS__", json.dumps(TOOLS, ensure_ascii=False)).replace("__WEB__", "true" if WEB else "false").replace("__SITE__", SITE if WEB else "").replace("__OG__", "" if WEB else '<meta property="og:url" content="https://rachelhong-marketing.github.io/b2b-marketing-course/"><meta property="og:image" content="https://rachelhong-marketing.github.io/b2b-marketing-course/art/share-card.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">')
    page = page.replace("const UI =", f"const GATE_EN = {json.dumps(gate_en)}, GATE_ZH = {json.dumps(gate_zh)};\nconst UI =", 1)
    (OUT / "index.html").write_text(page, encoding="utf-8")
    if WEB:
        (OUT / "downloads").mkdir()
        for lang_, name in (("en", gate_en), ("zh", gate_zh)):
            src = ROOT / "gated" / f"b2b-attribution-cheatsheet-and-audit-{lang_}.pdf"
            if not src.exists():
                raise SystemExit(f"missing {src}. Run: python3 gated_src/make_checklist.py")
            shutil.copy(src, OUT / name)
        (OUT / "robots.txt").write_text("User-agent: *\nDisallow: /downloads/\n", encoding="utf-8")
    print(f"Built course: {len(mods)} modules, {len(module_of)} reading pages, attribution mini course")


if __name__ == "__main__":
    build()
