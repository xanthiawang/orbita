# 生成 ORBITA 的路演稿页面。版式按 Zixin 的幻灯片风格。
# 顺序：总，1 场景，2 产品，3 太空，4 商业，5 制作，总。每一部分先总览再分述。
# 用法：python3 build/deck.py        单页检查：index.html?only=页名
import re, pathlib, importlib.util

here = pathlib.Path(__file__).parent
root = here.parent
PARTS = ["场景", "产品", "太空", "商业", "制作"]
LOGO = '<svg class="logo" viewBox="0 0 36 36" aria-label="ORBITA"><ellipse cx="18" cy="18" rx="15" ry="7.2" fill="none" stroke="#000" stroke-width="2.2" transform="rotate(-28 18 18)"/><circle cx="18" cy="18" r="5.2" fill="#000"/><circle cx="29.6" cy="11.4" r="2.9" fill="#7DC8E8" stroke="#000" stroke-width="1.2"/></svg>'
CN = "零一二三四五六七八九十"


def U(css):
    return re.sub(r"(?<![\w.#%])(-?\d+(?:\.\d+)?)u(?![\w%])", r"calc(\1*var(--u))", css)


def hl(t, p=False):
    return f'<span class="hl{" p" if p else ""}">{t}</span>'


def st(t, k=""):
    return f'<span class="st {k}">{t}</span>'


def pic(name, fallback):
    return name if (root / name).exists() else fallback


def load(name):
    f = here / (name + ".py")
    spec = importlib.util.spec_from_file_location(name, f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


slides = []


def S(sid, inner, part=None, sub=None, block=None, bare=False, lab=None):
    chain = ""
    if part:
        chain = '<div class="chain">' + "".join(f'<a href="#p{i + 1}" class="{"on" if i + 1 == part else ""}">{p}</a>' for i, p in enumerate(PARTS)) + "</div>"
        lab = f"{part} {PARTS[part - 1]}" + (f"<span>{sub}</span>" if sub else "")
    head = "" if bare else (f'<div class="lab">{lab}</div>' if lab else "") + chain + LOGO
    blk = f'<div class="block {block}"></div>' if block is not None else ""
    slides.append((sid, f'{blk}{head}{inner}'))


def idx(items):
    return '<div class="idx">' + "".join(f'<a href="#{a}"><span class="num">{i + 1}</span><span><b>{t}</b> <span class="sub">{d}</span></span></a>' for i, (a, t, d) in enumerate(items)) + "</div>"


def OV(sid, part, img, alt, cap, main, items):
    S(sid, f'''<div class="b" style="flex-direction:row;gap:26u">
  <div class="col" style="width:56%;gap:6u;justify-content:center"><div class="scene" style="aspect-ratio:3/2"><img src="{img}" alt="{alt}"></div><p class="cap">{cap}</p></div>
  <div class="col grow" style="justify-content:center;gap:12u">
    <p class="main" style="font-size:21u">{main}</p>
    <p class="sm sub">这一部分讲{CN[len(items)]}件事</p>{idx(items)}
  </div>
</div>''', part=part, sub="总览")


# ================================================================ 总
S("cover", '''<div class="cover">
  <div class="wm ghost">ORBITA</div>
  <img class="hero" src="img/cut/s_stand.webp" alt="ORBITA 弦版效果图">
  <div class="wm">ORBITA</div>
  <p class="t1">能拆给朋友一起弹的 AI 吉他</p>
  <p class="bl">2026 年 12 月<br>产品与服务设计 太空乐队组</p>
  <div class="lines"><i style="width:8u"></i><i style="width:58u"></i><i style="width:70u"></i><i style="width:80u"></i></div>
</div>''', bare=True)

S("one", f'''<div class="one" style="top:112u;font-size:32u"><b>ORBITA</b> 是一把{hl("能拆给朋友一起弹")}的 AI 吉他。<br>哼一句，它写成一首歌。<br>拆开，你们一起弹。<br>录下来，发成{hl("自己的专辑", True)}。</div>
<p class="oneb" style="top:392u">地面卖琴和航天合作同时推进。合作谈成，就是这把琴的宣传 IP。</p>''', lab="一句话")

MAP = [("p1", "1 场景", "谁在什么时候需要它", "朋友聚在一起，一个人会弹，其他人只能听。"), ("p2", "2 产品", "它是什么，怎么玩", "三件乐器，加一个会伴奏、会教、会写歌的 AI。"),
       ("p3", "3 太空", "它从哪来", "上过太空的乐器，和它在轨道上的用法。"), ("p4", "4 商业", "怎么卖，怎么推", "地面卖琴，航天合作同时推进。"), ("p5", "5 制作", "怎么做出来，怎么测", "有图纸、物料和仿真，再做实物来测。")]
mp = '<span class="ar">→</span>'.join(f'<a class="box grow col {"sky" if i == 3 else ""}" href="#{a}" style="gap:5u;text-decoration:none"><span class="tagb" style="align-self:flex-start">{b}</span><b style="font-size:15u">{c}</b><p class="sm">{d}</p></a>' for i, (a, b, c, d) in enumerate(MAP))
S("map", f'''<div class="b" style="justify-content:center">
  <p class="mainc">全稿五个部分，一环接一环。</p>
  <div class="row" style="margin-top:22u;align-items:stretch;gap:6u;height:150u">{mp}</div>
  <div style="margin:0 9.5% 0;height:32u;border:1.5u solid #000;border-top:none;border-radius:0 0 14u 14u;position:relative">
    <svg viewBox="0 0 12 10" style="position:absolute;left:-6.4u;top:-3u;width:11u"><path d="M6 0 L12 10 L0 10 Z" fill="#000"/></svg>
    <span class="pill s2" style="position:absolute;left:50%;bottom:-11u;transform:translateX(-50%)">试用的结果回到第一环，校准场景和用户</span>
  </div>
  <p class="cap" style="margin-top:30u">每一部分的第一页是总览。点右上角的标签，可以直接跳到那一部分。</p>
</div>''', lab="全貌")

# ================================================================ 1 场景
OV("p1", 1, "img/sc_living.jpg", "三个朋友在客厅里各拿一件合奏", "场景示意图。会弹的人拿主体，朋友各拿一件。",
   f'需求最大的场景是{hl("朋友聚在一起")}。一个人会弹，其他人只能听。',
   [("who", "这些人是谁", "四类人，先做会弹的那一个"), ("peers", "对手卖给了谁", "五个品牌各自的用户"), ("gapmx", "对手没做到什么", "四类对手，没有一把能几个人同时弹")])

WHO = [("先做", "sky", "会弹、会写歌的人", "100 万", "网易云音乐的原创音乐人，2025 年底", "聚会里领奏的那个人。买琴的是他。"),
       ("由他带来", "", "想一起唱的朋友和家人", "685 亿元", "中国卡拉 OK 的市场，2025 年", "不会乐器，也想加入。"),
       ("第二步", "", "学过又放下的人", "1469 亿元", "中国音乐教育培训的总产值，2025 年", "还想学会，这次要学得下去。"),
       ("以后", "", "想马上弹唱的人", "130 万", "LiberLive 无弦吉他的累计用户，2026 年", "零基础，当天就想弹唱。对手最多。")]
who = "".join(f'<div class="box grow col {c}" style="gap:4u"><span class="tagb" style="align-self:flex-start">{a}</span><div class="big" style="font-size:36u;white-space:nowrap;margin-top:6u;{"color:#000" if c else ""}">{n}</div><p class="xs {"" if c else "sub"}">{nl}</p><b style="font-size:15.5u;margin-top:auto">{t}</b><p class="sm">{d}</p></div>' for a, c, t, n, nl, d in WHO)
S("who", f'''<div class="b" style="justify-content:center">
  <p class="main">用得上它的有四类人，{hl("先做会弹的那一个")}。</p>
  <div class="row" style="margin-top:16u;align-items:stretch;height:232u">{who}</div>
  <p class="cap" style="margin-top:14u">四个数都是中国的，来自中国传媒大学的音乐产业报告、网易云音乐的业绩和 LiberLive 公司的说法。中国有多少成年人会乐器，没有查到全国的数字。</p>
</div>''', part=1, sub="这些人是谁")

cn = load("deck_china")
ALBUM_WHY, ROAD_CAP = cn.ALBUM_WHY, cn.ROAD_CAP
peers = load("deck_peers")
pr = "".join(f'<div style="grid-template-columns:150u 1.1fr 1.1fr 0.9fr;padding:7u 0;font-size:11.5u"><span class="row" style="gap:8u;align-items:center"><img class="th" src="img/market/{im}.jpg" alt=""><b>{n}</b></span><span>{u}</span><span>{w}</span><span class="sub">{p}</span></div>' for im, n, u, w, p in peers.ROWS)
S("peers", f'''<div class="b" style="justify-content:center">
  <p class="main">{peers.MAIN.format(hl=hl(peers.HL))}</p>
  <div class="rows" style="margin-top:12u"><div style="grid-template-columns:150u 1.1fr 1.1fr 0.9fr"><span>品牌</span><span>它说的用户</span><span>为什么买，在哪用</span><span>价格和渠道</span></div>{pr}</div>
  <p class="cap" style="margin-top:10u">{peers.CAP}</p>
</div>''', part=1, sub="对手卖给了谁")

# 对手分四类。每类的产品各占一行，四个圆点按公开介绍填；右边两栏按类写
GC = [("无弦吉他", [("liberlive", "LiberLive C1", "y", "", "", ""), ("enya", "恩雅 Cyber-G", "y", "", "", "h"), ("lava", "Lava Genie", "y", "", "", ""), ("melod", "TemPolor Melo-D", "y", "", "", "")],
       "朋友来了拆开一起弹。换一截琴颈就能学真指法。", "销量和口碑。<br>它们已经卖开了。"),
      ("教真指法的<br>智能吉他", [("aeroband", "AeroBand", "y", "y", "", ""), ("jammy", "Jammy", "", "y", "", "")],
       "同样的真指法，多两件乐器和一支 AI 乐队。", "它们已经量产。"),
      ("掌上的<br>多乐器设备", [("orba2", "Artiphon Orba 2", "y", "", "", "")],
       "每一件按真乐器的按法做，接回去就是合奏。", "便携。它只有巴掌大。"),
      ("真吉他<br>加学琴应用", [("yousician", "Yousician、Fender Play", "", "y", "", "")],
       "AI 一步步教，还有乐队陪练。", "真弦的手感。")]
gc, r = "", 2
for cat, prods, ans, lose in GC:
    n = len(prods)
    gc += f'<span class="g1" style="grid-column:1;grid-row:{r}/span {n}"><b>{cat}</b></span>'
    for k, (im, name, *v) in enumerate(prods):
        t = "g1" if k == 0 else ""
        gc += f'<span class="row {t}" style="grid-column:2;grid-row:{r + k};gap:8u;align-items:center"><img class="th" src="img/market/{im}.jpg" alt="{name}">{name}</span>'
        gc += "".join(f'<span class="c {t} {"gap" if j == 2 else ""}" style="grid-column:{3 + j};grid-row:{r + k}"><span class="dot {x}"></span></span>' for j, x in enumerate(v))
    gc += f'<b class="g1" style="grid-column:7;grid-row:{r}/span {n}">{ans}</b><span class="g1 sub" style="grid-column:8;grid-row:{r}/span {n}">{lose}</span>'
    r += n
gc += f'<span class="me" style="grid-column:1/3;grid-row:{r}">ORBITA</span>' + "".join(f'<span class="c me" style="grid-column:{3 + j};grid-row:{r}"><span class="dot d"></span></span>' for j in range(4)) + f'<span class="me" style="grid-column:7/9;grid-row:{r};font-weight:400">四样都在设计里，还没有实物。</span>'
S("gapmx", f"""<div class="b" style="justify-content:center">
  <p class="main">对手分四类，{hl("都只照顾一个人")}。几个人同时弹那一列是空的。</p>
  <div class="grid5 cmp" style="grid-template-columns:92u 188u 58u 58u 58u 58u 1.25fr 1fr;margin-top:10u">
    <span class="h" style="grid-column:1;grid-row:1">对手</span><span class="h" style="grid-column:2;grid-row:1">产品</span><span class="h c" style="grid-column:3;grid-row:1">不会<br>也能弹</span><span class="h c" style="grid-column:4;grid-row:1">学到<br>真指法</span><span class="h c gap" style="grid-column:5;grid-row:1">几个人<br>同时弹</span><span class="h c" style="grid-column:6;grid-row:1">拆开每件<br>单独响</span><span class="h" style="grid-column:7;grid-row:1">ORBITA 的回答</span><span class="h" style="grid-column:8;grid-row:1">我们输在哪</span>
    {gc}
  </div>
  <div class="row" style="margin-top:9u;gap:16u;align-items:center;justify-content:center">
    <span class="row" style="gap:5u;align-items:center"><span class="dot y"></span><span class="sm">做到</span></span>
    <span class="row" style="gap:5u;align-items:center"><span class="dot h"></span><span class="sm">做到一部分</span></span>
    <span class="row" style="gap:5u;align-items:center"><span class="dot"></span><span class="sm">没有</span></span>
    <span class="row" style="gap:5u;align-items:center"><span class="dot d"></span><span class="sm">设计上有，还没有实物</span></span>
    <span class="sm sub">圆点按各产品的公开介绍填。下一部分的产品，就是来填中间那一列的。</span>
  </div>
</div>""", part=1, sub="对手没做到什么")

# ================================================================ 2 产品
P2 = [("three", "三件乐器", "每一件单买都有用处"), ("ai3", "AI 做的三件事", "伴奏、教、写歌"), ("parts", "弦版里面是什么", "十个零件，拼起来比 A4 纸小"), ("esplit", "电子版", "月环和蕉叶两种造型，液体窗跟着航行变")]
S("p2", f'''<div class="b" style="right:49%">
  <div class="col" style="justify-content:center;flex:1;gap:12u">
    <p class="main" style="font-size:22u">一把琴，拆开是{hl("三件乐器", True)}，里面的 AI 会伴奏、会教、会写歌。</p>
    <p class="sm sub">这一部分讲四件事</p>{idx(P2)}
  </div>
</div>
<div style="position:absolute;right:0;top:0;bottom:0;width:46%;padding:58u 22u 22u;display:flex;flex-direction:column;gap:6u">
  <div style="position:relative;flex:1;min-height:0"><img class="fig" src="img/cut/s_flat.webp" alt="ORBITA 拆成三件">
    <span class="pill s2" style="position:absolute;left:6%;top:88%">主体</span>
    <span class="pill s2" style="position:absolute;left:58%;top:3%">钢琴颈</span>
    <span class="pill s2" style="position:absolute;left:72%;top:89%">波纹鼓</span></div>
  <p class="cap">产品效果图。</p>
</div>''', part=2, sub="总览", block="l")

TH = [("img/cut/p_body.webp", "fit", "主体", "会打碟的短吉他。触屏在这一件上，一个人就能弹唱、学琴、写歌。"), ("img/pocket.jpg", "", "钢琴颈", "一面是 24 键的小钢琴。翻过来是口袋吉他，左手按住一品就是一个和弦，右手扫弦。"), ("img/drum_clear.jpg", "", "波纹鼓", "正面是乳白色的击打面。背面透明，看得见里面的机芯，还有一层能自己装东西的夹层。")]
th = "".join(f'<div class="tile grow"><div class="ti {c}"><img src="{f}" alt="{n}"></div><div class="tt"><b>{n}</b>{d}</div></div>' for f, c, n, d in TH)
S("three", f'''<div class="b">
  <p class="mainc">三件乐器，{hl("每一件单买都有用处")}。</p>
  <div class="row grow" style="margin-top:12u;align-items:stretch;gap:16u">{th}</div>
  <p class="cap" style="margin-top:8u">每一件都自带扬声器、电池和 AI 芯片，拿走能自己响。后两张是示意图。</p>
</div>''', part=2, sub="三件乐器")

FM = [("slab", "拼成一块", "三件并排，平放在桌上。短颈折进背面。"), ("stick", "只留琴身", "拆掉边框，转盘还在，长 651 毫米。"), ("guitar", "装上边框", "左弧框和右框扣上，就是吉他的外形，能搁在腿上弹。")]
fm = "".join(f'<div class="tile" style="flex:{1.42 if k == "slab" else 1};min-width:0"><div class="ti"{' style="padding:14u"' if k == "slab" else ""}><img src="img/{f}" alt="弦版{n}"{' style="object-fit:contain"' if k == "slab" else ""}></div><div class="tt" style="min-height:66u"><b>{n}</b>{d}</div></div>' for (k, n, d), f in zip(FM, ("form_slab.webp", "form_stick_s.jpg", "form_guitar_s.jpg")))
S("forms", f'''<div class="b">
  <p class="mainc">弦版有三种装法，{hl("桌上一块、手里一条、腿上一把吉他")}。</p>
  <div class="row grow" style="margin-top:12u;align-items:stretch;gap:16u">{fm}</div>
  <p class="cap" style="margin-top:8u">都是示意图。两侧边框里没有电路，装不装都能弹。</p>
</div>''', part=2, sub="三件乐器")

S("versions", f'''<div class="b">
  <p class="mainc">ORBITA 有两个版本，{hl("弦版学真指法，电子版放进包就走")}。</p>
  <div class="up" style="grid-template-columns:1fr 1fr;margin-top:10u">
    <div><span class="pill lime nob">弦版</span><div class="im"><img src="img/cut/s_stand.webp" alt="弦版效果图"></div><p>6 根短弦，指法和真吉他相同，能拆成三件。给会弹的人。</p></div>
    <div><span class="pill lime nob">电子版</span><div class="im" style="gap:34u"><img src="img/e/slim_full.webp" alt="电子版月环造型"><img src="img/e/leaf_full.webp" alt="电子版蕉叶造型"></div><p>一根手指一个和弦，拨片一拨就是扫弦，能拆成两件。给刚开始的人。</p></div>
  </div>
</div>''', part=2, sub="三件乐器")

FILL = [("颗粒", "细沙和珠子。摇起来沙沙响，鼓多出一种沙锤的声音。"), ("干花和植物", "压在夹层里不动，不出声。"), ("流苏", "挂在夹层里，跟着敲击晃。")]
fill = "".join(f'<div class="li"><span class="tagb">{a}</span><div class="sm">{b}</div></div>' for a, b in FILL)
S("drumwin", f'''<div class="b" style="flex-direction:row;gap:26u">
  <div class="col" style="width:60%;gap:6u;justify-content:center"><div class="scene" style="aspect-ratio:3/2"><img src="img/drum_window.jpg" alt="鼓的背面，夹层里分别装着细沙、干花和流苏"></div><p class="cap">示意图。夹层盖住下面三分之二，让开扬声器。</p></div>
  <div class="col grow" style="gap:10u;justify-content:center">
    <p class="main">鼓的背面再加一层透明的夹层，{hl("里面装什么由你定")}。</p>
    {fill}
    <div class="li" style="margin-top:4u">{st("已经核对", "done")}<div class="sm">鼓厚 20 毫米。夹层和电池、扬声器并排在一层，容积约 63 立方厘米。</div></div>
    <div class="li">{st("材料")}<div class="sm">用透明的聚碳酸酯，看起来像玻璃。真玻璃重一倍，敲的时候会碎。</div></div>
    <div class="li">{st("怎么卖")}<div class="sm">夹层能打开换。装的东西做成装饰包，单独卖。</div></div>
  </div>
</div>''', part=2, sub="三件乐器")

A3 = [(pic("img/sc_voice.jpg", "img/scene.jpg"), "", "伴奏", "没人弹的那几件，它来弹。"), (pic("img/sc_learn.jpg", "img/scene.jpg"), "", "教", "亮点告诉你按哪里，按对了才往下走。"), (pic("img/sc_compose.jpg", "img/sc_voice.jpg"), "", "写歌", "哼一句，吉他、钢琴和鼓各接着写自己的那一段。")]
a3 = "".join(f'<div class="tile grow"><div class="ti {c}"><img src="{f}" alt="{n}"></div><div class="tt"><b>{n}</b>{d}</div></div>' for f, c, n, d in A3)
S("ai3", f'''<div class="b">
  <p class="mainc">AI 在里面做三件事，{hl("伴奏、教、写歌")}。</p>
  <div class="row grow" style="margin-top:12u;align-items:stretch;gap:16u">{a3}</div>
  <p class="cap" style="margin-top:8u">三张都是场景示意图。亮着小灯的那几件，是 AI 在弹。</p>
</div>''', part=2, sub="AI 做的三件事")

CM = [("哼一句", "对着琴哼几个小节。"), ("它听出旋律和调", "话筒测出每个音有多高。"), ("三件各写一段", "吉他写和弦，钢琴接旋律，鼓配节奏。"), ("不满意就自己弹", "比如鼓写得不好，拿起鼓自己打一遍。"), ("录成一首歌", "自动录下，分轨都在。")]
cm = '<span class="ar">→</span>'.join(f'<div class="box thin grow col ctr" style="gap:4u;{"background:#B6E1F8" if i == 2 else ""}"><b style="font-size:14u">{a}</b><span class="xs">{b}</span></div>' for i, (a, b) in enumerate(CM))
S("compose", f'''<div class="b" style="justify-content:center">
  <p class="main">{hl("哼一句，三件乐器各接一段")}，就是一首歌。</p>
  <div class="row" style="margin-top:20u;align-items:stretch;gap:6u;height:104u">{cm}</div>
  <div class="row" style="margin-top:22u;gap:8u;align-items:baseline">{st("已经能用", "done")}<span class="sm">演示里的话筒能测出唱的音高，AI 模型能按和弦接着写键盘的旋律。</span></div>
  <div class="row" style="margin-top:8u;gap:8u;align-items:baseline">{st("有需求", "wip")}<span class="sm">腾讯音乐的 AI 作歌工具有超过一千万人用过。它靠图片、模板和对话来写，没有哼唱，也没有乐器。</span></div>
  <div class="row" style="margin-top:8u;gap:8u;align-items:baseline">{st("还没做")}<span class="sm">三件各写一段，还没有做进演示。</span></div>
</div>''', part=2, sub="AI 做的三件事")

def fb(lit):
    """一张 C 和弦的指法图。lit 是亮着的点数，其余的点画成虚线圈。"""
    X = lambda k: 12 + k * 13.2; Y = lambda f: 14 + (f - 0.5) * 19
    g = "".join(f'<line x1="{X(k)}" y1="14" x2="{X(k)}" y2="90" stroke="#000" stroke-width="0.9"/>' for k in range(6))
    g += "".join(f'<line x1="12" y1="{14 + f * 19}" x2="78" y2="{14 + f * 19}" stroke="#000" stroke-width="{2.6 if f == 0 else 0.9}"/>' for f in range(5))
    for i, (k, f) in enumerate([(1, 3), (2, 2), (4, 1)]):                    # C 和弦：5 弦 3 品，4 弦 2 品，2 弦 1 品
        on = i < lit
        g += f'<circle cx="{X(k)}" cy="{Y(f)}" r="5.6" fill="{"#FDDE03" if on else "#fff"}" stroke="{"#000" if on else "#959595"}" stroke-width="1.2" {"" if on else 'stroke-dasharray="2 2"'}/>'
    return f'<svg viewBox="0 0 90 96" style="width:100%;height:auto;display:block">{g}</svg>'

FBS = [(3, "新和弦", "三个点全亮"), (1, "弹熟了", "只亮一个"), (0, "会了", "不亮")]
fbs = '<span class="ar">→</span>'.join(f'<div class="col ctr" style="gap:3u;width:92u">{fb(n)}<b style="font-size:12.5u">{a}</b><span class="xs sub">{b}</span></div>' for n, a, b in FBS)
S("teach", f'''<div class="b" style="flex-direction:row;gap:30u">
  <div class="col" style="width:44%;gap:11u;justify-content:center">
    <p class="main">它教琴的办法是{hl("等你、跟你、最后放手")}。</p>
    <div class="li"><span class="pill s2">备课</span><div class="sm">你选歌。它把歌变到你会的和弦上，切成几小节一段。</div></div>
    <div class="li"><span class="pill s2">等你</span><div class="sm">亮点指出位置，按对了音乐才往下走。</div></div>
    <div class="li"><span class="pill s2">跟你</span><div class="sm">伴奏跟着你的速度，连续错两次就放慢。</div></div>
    <div class="li"><span class="pill s2 sky">放手</span><div class="sm">亮点一点点撤掉，最后你自己弹完。</div></div>
  </div>
  <div class="col grow" style="gap:12u;justify-content:center">
    <div class="box thin col" style="gap:8u">
      <p class="sm"><b>备课时，AI 自动变调</b></p>
      <div class="row" style="gap:8u;align-items:center">
        <div class="box thin grow" style="text-align:center;padding:7u 8u"><p class="xs sub">歌里的和弦，难按</p><b>E♭ A♭ B♭ Cm</b></div><span class="ar">→</span>
        <div class="box thin grow" style="text-align:center;padding:7u 8u"><p class="xs sub">你只按这四个，好按</p><b>C F G Am</b></div>
      </div>
      <p class="xs sub">琴发出来的还是这首歌本来的音高。真吉他上要夹一个变调夹才做得到，这里由 AI 来算。</p>
    </div>
    <div class="box thin col" style="gap:6u">
      <p class="sm"><b>放手时，指板上的亮点一点点撤掉</b></p>
      <div class="row" style="gap:10u;align-items:flex-start;justify-content:center">{fbs}</div>
    </div>
  </div>
</div>''', part=2, sub="AI 做的三件事")

SAYROWS = [("一个人弹吉他", "你", "AI", "AI"), ("一个人只弹钢琴", "AI", "你", "AI"), ("两个人", "你", "朋友", "AI"), ("三个人", "你", "朋友", "朋友")]
cell = lambda w: f'<span class="c"><span class="pill s2 {"sky" if w == "AI" else ""}" style="min-width:54u">{w}</span></span>'
sayrows = "".join(f'<b style="font-weight:400">{a}</b>{cell(b)}{cell(c)}{cell(d)}' for a, b, c, d in SAYROWS)
S("say", f'''<div class="b" style="justify-content:center">
  <p class="main">交互方式只有三种，{hl("说一句、点一下、拿走一件")}。</p>
  <div class="row" style="margin-top:14u;align-items:stretch;gap:14u">
    <div class="box grow col" style="gap:5u"><span class="tagb" style="align-self:flex-start">说一句</span><p style="font-size:14u">「我只想弹钢琴，你用吉他和鼓给我配。」</p></div>
    <div class="box grow col" style="gap:5u"><span class="tagb" style="align-self:flex-start">点一下</span><p style="font-size:14u">在触屏上点歌、变调、开关一件乐器。</p></div>
    <div class="box grow col" style="gap:5u"><span class="tagb" style="align-self:flex-start">拿走一件</span><p style="font-size:14u">拿走哪一件，哪一件就归你弹。</p></div>
  </div>
  <p style="margin-top:16u">不管用哪一种，结果都一样。{hl("没人弹的那几件，AI 来弹")}。</p>
  <div class="grid5" style="grid-template-columns:1.2fr 1fr 1fr 1fr;margin-top:6u">
    <span class="h"></span>
    <span class="h c" style="align-items:center;gap:6u"><img class="th" src="img/cut/p_body.webp" alt="">主体</span>
    <span class="h c" style="align-items:center;gap:6u"><img class="th" src="img/cut/p_keys.webp" alt="">钢琴颈</span>
    <span class="h c" style="align-items:center;gap:6u"><img class="th" src="img/cut/p_drum.webp" alt="">波纹鼓</span>
    {sayrows}
  </div>
</div>''', part=2, sub="AI 做的三件事")

PINS = {1: (44.4, 12.4), 2: (44.4, 29), 3: (34.9, 43.4), 4: (44.4, 84), 5: (34.3, 69.5), 6: (57.8, 54.8), 7: (83.9, 62), 8: (13.4, 54.6), 9: (70.4, 62), 10: (40.2, 66)}
pins = "".join(f'<span class="pin" data-k="{k}" style="left:{x}%;top:{y}%">{k}</span>' for k, (x, y) in PINS.items())
PARTLIST = [("钢琴颈", "一面是第 1 到 8 品，另一面是 24 个琴键"), ("短颈", "第 9 到 14 品。向后折，嵌进触屏背后"), ("触屏", "显示歌、和弦和谁在弹"), ("主体", "弦下面是 AI 主板和一块电池，下端一只扬声器"), ("右手模块", "6 根拨弦，右手在这里扫弦"),
            ("转盘", "打碟，也能手动变调。底座里两块电池、一只扬声器"), ("波纹鼓", "接着时 AI 来敲，拆下交给同伴"), ("左弧框", "扣上才是吉他的外形，随时可拆"), ("右框", "连着底部的弯月，同样可拆"), ("专辑片", "在主体背面，存录下的音乐，能取下带走")]
plist = "".join(f'<div class="li" data-k="{i + 1}"><span class="num">{i + 1}</span><div><b>{a}</b> <span>{b}</span></div></div>' for i, (a, b) in enumerate(PARTLIST))
S("parts", f'''<div class="b" style="right:49%">
  <div class="col parts" id="parts" style="justify-content:center;flex:1;gap:7.5u">
    <p class="main" style="margin-bottom:6u">整把琴拆开是{hl("十个零件", True)}。</p>{plist}
  </div>
</div>
<div style="position:absolute;right:0;top:0;bottom:0;width:46%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6u;padding:58u 18u 24u">
  <div class="anat" id="anat" style="width:100%;aspect-ratio:3/2;background:#fff;border-radius:14u;overflow:hidden"><img src="img/cut/s1.webp" alt="整体爆炸图" style="width:100%;height:100%;object-fit:contain">{pins}<span class="tagb" style="position:absolute;left:49.5%;top:25%">向后折</span><span class="tagb" style="position:absolute;left:3%;top:36%">可拆下</span><span class="tagb" style="position:absolute;left:62%;top:82%">可拆下</span></div>
  <p class="cap">弦版的爆炸示意图，比例不精确。专辑片装在背面，图上看不到。</p>
</div>''', part=2, sub="里面是什么", block="l")

INNER = [("钢琴颈", "s2", "短弦、指板、传感板、电池、扬声器、琴键"), ("主体", "s3", "触屏、主板、三块电池、转盘、两只扬声器"), ("波纹鼓", "s4", "击打面、传感膜、电池和扬声器"), ("右手模块", "s5_s", "6 根拨弦、传感板和底壳")]
inner = "".join(f'<div><span class="pill lime nob">{n}</span><div class="im"><img src="img/cut/{f}.webp" alt="{n}的分层结构"></div><p>{d}</p></div>' for n, f, d in INNER)
S("inner", f'''<div class="b">
  <p class="mainc">每一件里都有{hl("自己的扬声器、电池和芯片")}。</p>
  <div class="up" style="grid-template-columns:repeat(4,1fr);margin-top:10u;gap:14u">{inner}</div>
  <p class="cap" style="margin-top:6u">四张都是示意图，只表示零件和层次。</p>
</div>''', part=2, sub="里面是什么")

S("pack", f'''<div class="b">
  <p class="mainc">短颈折进屏背后，三件拼成一块，{hl("比一张 A4 纸还小")}。</p>
  <div class="row grow" style="margin-top:12u;align-items:stretch;gap:16u">
    <div class="tile grow"><div class="ti"><img src="img/pack_fold.jpg" alt="主体的背面，短颈折进凹槽"></div><div class="tt"><b>折进去</b>屏背后有一个凹槽，短颈折进去和背面齐平。拼好是 264 × 203 毫米，厚 20 毫米，转盘处 38 毫米。</div></div>
    <div class="tile grow"><div class="ti"><img src="img/pack_case.jpg" alt="拼好的一块和两条边框放在登机箱里"></div><div class="tt"><b>放进 20 寸的登机箱</b>拼好的一块和两条边框放在一侧，另一侧照常装行李。登机箱常见的限制是 55 × 40 厘米。</div></div>
  </div>
  <p class="cap" style="margin-top:8u">两张都是示意图。尺寸按 CAD 模型量出。</p>
</div>''', part=2, sub="里面是什么")

# ---------------- 电子版，月环和蕉叶两种造型。尺寸来自 电子版_极简不规则_2026-12-27/pack_check.json，图从 cutout 和 run5 来
ES = "电子版"
MM = {"slim_full": (82.4, 439.4), "slim_guitar": (75.2, 257.9), "slim_lower": (77.9, 229), "slim_piano": (77.9, 229), "leaf_full": (75.8, 441.9), "leaf_guitar": (76.1, 263.5), "leaf_lower": (68, 201.6), "leaf_piano": (67.7, 202.5)}
def img_mm(n, x, y): w, h = MM[n]; return f'<image href="img/e/{n}.webp" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none"/>'
def trio(k):                                                  # 插好、拔开、翻面，同一比例，1 单位等于 1 毫米
    lw, lh = MM[k + "_lower"]; y = 494 - lh; o = img_mm(k + "_full", 0, 10) + img_mm(k + "_guitar", 122, 10) + img_mm(k + "_lower", 122 + (MM[k + "_guitar"][0] - lw) / 2 + 6, y) + img_mm(k + "_piano", 246, y)
    return f'<svg viewBox="-4 0 336 530" style="height:100%;display:block">{o}' + "".join(f'<text x="{x}" y="524" font-size="19" text-anchor="middle">{t}</text>' for x, t in ((44, "插好"), (164, "拔开"), (285, "翻面"))) + "</svg>"
EF = [("slim", "月环", "圆窗外面的一圈能拧，下面的月牙托住吉他。只有银、灰、白。", "43.9 × 7.6 × 2 厘米"), ("leaf", "蕉叶", "外形取自古琴的蕉叶式。液体槽是叶脉，流苏挂在叶柄上。", "44.4 × 7.3 × 2 厘米")]
ef = "".join(f'<div class="row grow" style="gap:16u;align-items:center;min-height:0;min-width:0"><div style="height:330u;flex:none">{trio(k)}</div><div class="col" style="gap:9u"><span class="pill lime nob" style="align-self:flex-start">{n}</span><p class="sm">{d}</p><b style="font-size:13u;white-space:nowrap">{z}</b></div></div>' for k, n, d, z in EF)
S("esplit", f'''<div class="b">
  <p class="mainc">电子版有两种造型，{hl("都能拆成一把完整的吉他和一块小钢琴")}。</p>
  <div class="row grow" style="gap:20u;margin-top:10u;align-items:center">{ef}</div>
  <div class="li" style="justify-content:center"><div class="sm">上面一件有 7 个和弦点、液体窗、拨片、AI 主板和话筒。下面一件正面滑着弹，背面是 17 键钢琴，拔下来翻个面再插回去。</div></div>
  <p class="cap" style="margin-top:4u">示意图，两种造型同一比例。</p>
</div>''', part=2, sub=ES)

EC = [("和弦点", "左手按住一个，就是一个和弦。"), ("拨片", "左右一拨就是扫弦。"), ("滑动面", "手指滑过去，和弦的音一串响起来，怎么滑都在和弦里。"), ("旋钮", "月环是窗外那一圈，蕉叶是圆盘。左转空灵，右转电子。")]
ec = "".join(f'<div style="flex:{w};border-top:1.5u solid #000;padding-top:7u"><b style="font-size:14u">{a}</b><p class="sm" style="margin-top:3u">{b}</p></div>' for (a, b), w in zip(EC, (1, .75, 1.3, 1.35)))
S("eplay", f'''<div class="b" style="justify-content:center">
  <p class="mainc">一个人弹整根，{hl("两个人各拿一件就能合奏")}。</p>
  <div class="row" style="margin-top:14u;gap:16u">
    <div class="scene" style="flex:1;aspect-ratio:3/2"><img src="img/e/solo.jpg" alt="一个人把月环抱在胸前弹"></div>
    <div class="scene" style="flex:1;aspect-ratio:3/2"><img src="img/e/duo.jpg" alt="两个人把蕉叶拆开，各弹一件"></div>
  </div>
  <div class="row" style="gap:18u;margin-top:14u;align-items:stretch">{ec}</div>
  <p class="cap" style="margin-top:8u">左边是月环，右边是蕉叶，都是示意图。</p>
</div>''', part=2, sub=ES)

EZ = [("TemPolor Melo-D", 468.5, 243, 81), ("LiberLive C1", 416, 164, 81), ("Artiphon Chorda", 440, 59, 29), ("恩雅 Pocket", 231, 73, 95), ("ORBITA 月环", 258.5, 76.4, 40), ("ORBITA 蕉叶", 264.1, 73.1, 40)]
def esize_svg():                                              # 1 单位等于 1 毫米，左边是收起来的样子，右边是书包
    x, y, o = 10, 490, []; f = lambda v: f"{v / 10:.1f}".rstrip("0").rstrip(".")
    for n, l, w, t in EZ:
        k = {"ORBITA 月环": "slim_guitar", "ORBITA 蕉叶": "leaf_guitar"}.get(n); c = "#B6E1F8" if k else "#fff"; slot = max(w + t + 10, 176); x0 = x + (slot - w - t - 10) / 2
        o.append((img_mm(k, x0 + w - MM[k][0], y - l) if k else f'<rect x="{x0}" y="{y - l}" width="{w}" height="{l}" rx="9" fill="#fff" stroke="#000" stroke-width="2.4"/>') + f'<rect x="{x0 + w + 10}" y="{y - l}" width="{t}" height="{l}" rx="6" fill="{c}" stroke="#000" stroke-width="2.4"/>')
        o.append(f'<text x="{x + slot / 2}" y="{y + 34}" font-size="21" font-weight="700" text-anchor="middle">{n}</text><text x="{x + slot / 2}" y="{y + 62}" font-size="19.5" fill="#5A5A5A" text-anchor="middle">{f(l)} × {f(w)} × {f(t)}</text>'); x += slot + 26
    x += 26; o.append(f'<line x1="{x - 24}" y1="30" x2="{x - 24}" y2="{y + 60}" stroke="#D1CFCF" stroke-width="2"/><rect x="{x}" y="{y - 380}" width="270" height="380" rx="56" fill="#fff" stroke="#000" stroke-width="2.4"/>' + img_mm("slim_guitar", x + 38, y - 318) + img_mm("slim_lower", x + 142, y - 290))
    o.append(f'<text x="{x + 135}" y="{y + 34}" font-size="21" font-weight="700" text-anchor="middle">放进书包</text><text x="{x + 135}" y="{y + 62}" font-size="19.5" fill="#5A5A5A" text-anchor="middle">书包 38 × 27 × 13</text>')
    return f'<svg viewBox="0 0 {x + 280} 562" style="width:100%;height:100%;display:block">{"".join(o)}</svg>'
S("esize", f'''<div class="b">
  <p class="mainc">收起来约 26 厘米长、4 厘米厚，{hl("体积约是恩雅 Pocket 的一半")}。</p>
  <div class="grow" style="min-height:0;margin-top:12u">{esize_svg()}</div>
  <p class="cap" style="margin-top:6u">单位厘米，同一比例，每件画正面和侧面。对手的数字来自官网和零售商页面。恩雅 Pocket 的喇叭和电池比我们大。</p>
</div>''', part=2, sub=ES)

EW = [("ground.jpg", "地面，月环"), ("space.jpg", "太空，月环"), ("space_leaf.jpg", "太空，蕉叶")]
ew = "".join(f'<div class="col" style="flex:1;gap:6u;min-width:0"><div class="scene" style="aspect-ratio:2/3"><img src="img/e/{f}" alt="{t}"></div><p class="cap">{t}</p></div>' for f, t in EW)
S("ewin", f'''<div class="b" style="flex-direction:row;gap:22u;align-items:center">
  <div class="row" style="width:66%;gap:12u">{ew}</div>
  <div class="col grow" style="gap:12u;justify-content:center">
    <p class="main">中间是一扇透明的液体窗，{hl("在地面沉底，在太空浮起来")}。</p>
    <div class="li"><span class="tagb">是什么</span><div class="sm">两片玻璃夹着清水和一团黑色的磁流体，前后看得穿。</div></div>
    <div class="li"><span class="tagb">弹琴时</span><div class="sm">AI 把和弦名和教学提示显示在玻璃上，液体随鼓点轻轻跳。</div></div>
    <div class="li">{st("有来历", "done")}<div class="sm">磁流体是 1963 年 NASA 的工程师发明的，用来在失重时引导火箭燃料。</div></div>
    <p class="cap" style="text-align:left">三张都是示意图，还没做实物。</p>
  </div>
</div>''', part=2, sub=ES)

# 每段的受力和形状见 电子版_极简不规则_2026-12-27/pack_check.json 和 电子版_液态银_2026-12-27/voyage_check.json
EV = [("1pad", "发射台", "1 倍重力", "沉在底部，液面水平"), ("2up", "起飞", "最高约 4 倍", "被压平，火箭一震，起一层细波纹"), ("3orbit", "入轨", "没有重力", "缩成一颗圆球，浮在中间"), ("4burn", "变轨", "轻轻一推", "空间站点火抬高轨道，它约二十秒飘到一边"), ("5back", "返回", "最高约 4 倍", "重力回来，它斜着落回底部")]
ev = "".join(f'<div style="gap:5u"><span class="pill s2" style="{"background:#B6E1F8" if k == "3orbit" else ""}">{n}</span><div style="width:100%;aspect-ratio:1/1.5;border:1.5u solid #000;border-radius:12u;overflow:hidden"><img src="img/e/v{k}.jpg" alt="{n}时的液体窗" style="width:100%;height:100%;object-fit:cover;display:block"></div><b style="font-size:13u;margin-top:3u">{g}</b><p>{d}</p></div>' for k, n, g, d in EV)
S("evoyage", f'''<div class="b" style="justify-content:center">
  <p class="mainc">液体跟着重力和航行变，{hl("从发射台到返回，五段五个样子")}。</p>
  <div class="up" style="grid-template-columns:repeat(5,1fr);margin-top:10u;gap:14u;flex:none">{ev}</div>
  <div class="li" style="margin-top:12u;justify-content:center">{st("有先例", "done")}<div class="sm">航天员升空时常挂一个小玩偶，它飘起来就是入轨了。1961 年加加林就带了一个。液体窗和琴头的流苏，把它做进了琴里。</div></div>
  <p class="cap" style="margin-top:5u">示意图。液体的形状按每一段的受力算过。</p>
</div>''', part=2, sub=ES)

# ================================================================ 3 太空
OV("p3", 3, "img/scene.jpg", "三个人在太空舱里各拿一件合奏", "场景示意图。航天员在舱里各拿一件。",
   f'太空是这把琴的{hl("来处")}，航天员也用得上它。',
   [("wall", "六十多年里上过太空的乐器", "都是给地面设计的"), ("cases", "三个案例教给我们的", "三条设计上的约束"), ("orbit", "在轨道上怎么用", "不靠桌面，轨道给节拍")])

WALL = [("1965_harmonica", "1965 口琴", "Schirra，双子座 6A"), ("1965_bells", "1965 小铃铛", "Stafford，双子座 6A"), ("1978_ivanchenko_guitar", "1978 吉他", "Ivanchenko，礼炮 6 号"), ("1984_mcnair_sax", "1984 萨克斯", "McNair，航天飞机"),
        ("1993_ochoa_flute", "1993 长笛", "Ochoa，航天飞机"), ("1995_hadfield_soloette", "1995 能对折的吉他", "Hadfield，和平号"), ("2001_walz_tyurin", "2001 键盘和吉他", "国际空间站"), ("2010_yamazaki_koto", "2010 日本筝", "山崎直子，国际空间站"),
        ("2011_coleman_flutes", "2011 长笛", "Coleman，国际空间站"), ("2011_pettit_didgeridoo", "2011 迪吉里杜管", "Pettit，国际空间站"), ("2013_hadfield_cupola", "2013 吉他", "Hadfield，国际空间站"), ("2015_lindgren_bagpipe", "2015 风笛", "Lindgren，国际空间站"),
        ("2017_pesquet_sax", "2017 萨克斯", "Pesquet，国际空间站"), ("2018_gerst_kraftwerk", "2018 平板合成器", "Gerst，国际空间站"), ("2022_wang_guzheng", "2022 古筝", "王亚平，中国空间站"), ("2024_gillis_violin", "2024 小提琴", "Gillis，载人龙飞船")]
wall = "".join(f'<figure><div class="ph"><img src="img/real/{f}.jpg" alt="{t}"></div><figcaption><b>{t}</b>{w}</figcaption></figure>' for f, t, w in WALL)
S("wall", f'''<div class="b" style="justify-content:center">
  <p class="mainc">乐器上太空六十多年，上去的{hl("都是给地面设计的乐器")}。</p>
  <div class="wall" style="margin-top:10u">{wall}</div>
  <div class="row" style="margin-top:22u;justify-content:space-around;text-align:center;align-items:flex-end">
    <div><div class="big">19</div><p class="sm"><b>条有记录的太空演奏，都在近地轨道</b></p></div>
    <div><div class="big">12</div><p class="sm"><b>个人到过月面，没有带乐器的记录</b></p></div>
    <div><div class="big">1</div><p class="sm"><b>件为失重设计的乐器，没上过轨道</b></p></div>
  </div>
  <p class="cap" style="margin-top:12u">月面上的人穿着加压服，最长只停留三天。那里有记录的音乐，是 1972 年两位宇航员的清唱。</p>
</div>''', part=3, sub="上过太空的乐器")

S("cases", f'''<div class="b" style="justify-content:center">
  <p class="mainc">三个离我们最近的案例，各留下一条约束。</p>
  <div class="up" style="grid-template-columns:repeat(3,1fr);margin-top:14u;flex:none">
    <div><span class="pill lime nob">1995 能对折的吉他</span><div class="im"><div class="ph"><img src="img/real/1995_soloette_fold.jpg" alt="SoloEtte 的产品图和它在航天飞机上的三张照片"></div></div>
      <p>弦跨过折叠的地方，就要先松弦再调音。</p><p>ORBITA 每一段各绷一组短弦，{hl("拆装不用动弦")}。</p></div>
    <div><span class="pill lime nob">2018 天地联演</span><div class="im"><div class="ph"><img src="img/real/2018_gerst_kraftwerk.jpg" alt="Gerst 在空间站用平板和 Kraftwerk 联演"></div></div>
      <p>信号要走 3 到 5 秒，只能太空先弹、地面跟。</p><p>{hl("同舱合奏才是实时的")}。</p></div>
    <div><span class="pill lime nob">2017 MIT Telemetron</span><div class="im"><div class="ph"><img src="img/market/telemetron.jpg" alt="MIT 的 Telemetron 在失重飞行中"></div></div>
      <p>为失重设计的乐器只有这一件，只在失重飞机上用过。</p><p>{hl("还没有一件进过轨道")}。</p></div>
  </div>
</div>''', part=3, sub="三个案例")

OR = [("img/m1.jpg", "拆开，递给同伴", "失重里不靠桌面和背带。零件都拴住，不会飘走。"), ("img/m4.jpg", "轨道给节拍", "空间站每跨过一条经线，落一个底拍。"), ("img/album.jpg", "专辑带回地球", "录下的音乐存进专辑片，取下带走。")]
orr = "".join(f'<div class="tile grow"><div class="ti" style="flex:none;aspect-ratio:3/2"><img src="{f}" alt="{n}"></div><div class="tt"><b>{n}</b>{d}</div></div>' for f, n, d in OR)
S("orbit", f'''<div class="b" style="flex-direction:row;gap:24u">
  <div class="col" style="width:30%;gap:10u;justify-content:center">
    <p class="main">在轨道上，用它的是{hl("几位同舱的航天员")}。</p>
    <p class="sm">他们同舱几天到几个月，其中一两个人会乐器。</p>
    <div class="li">{st("有数据", "done")}<div class="sm">NASA 把乐器列为乘员的心理支持物资。</div></div>
    <div class="li">{st("有数据", "done")}<div class="sm">2018 年，五位乘员在空间站上合奏。</div></div>
  </div>
  <div class="row grow" style="align-items:center;gap:12u">{orr}</div>
</div>''', part=3, sub="在轨道上怎么用")

# ================================================================ 4 商业
P4 = [("mkt", "市场", "9.68 亿元", "无弦吉他一年的销售额"), ("line", "卖什么", "六样", "三件套，另有弦颈套件、装饰包和会员"),
      ("mk0", "怎么推", "三个阶段", "攒名单，众筹，直播。航天合作同时推进"), ("growth", "怎么长大", "三步", "直播起量，朋友加购，进场馆和出海")]
p4t = '<span class="ar">→</span>'.join(f'<a class="box grow col {"sky" if i == 2 else ""}" href="#{a}" style="gap:4u;text-decoration:none"><span class="num">{i + 1}</span><b style="font-size:15u;margin-top:4u">{t}</b><div class="big" style="font-size:21u;white-space:nowrap;{"color:#000" if i == 2 else ""}">{n}</div><p class="xs" style="margin-top:auto">{d}</p></a>' for i, (a, t, n, d) in enumerate(P4))
S("p4", f'''<div class="b" style="justify-content:center">
  <p class="main">{hl("地面卖琴")}，航天合作给它一个 IP。这一部分讲四件事。</p>
  <div class="row" style="margin-top:20u;align-items:stretch;gap:6u;height:170u">{p4t}</div>
  <div class="row" style="margin-top:18u;gap:10u;align-items:center;justify-content:center"><span class="pill s2">最后用一张画布收拢</span><span class="sm">硬件卖一次，会员和专辑持续收。</span></div>
</div>''', part=4, sub="总览")

S("mkt", f'''<div class="b" style="flex-direction:row;gap:30u">
  <div class="col" style="width:44%;gap:10u;justify-content:center">
    <p class="main">乐器整体在降，{hl("无弦吉他一年涨到九倍")}。</p>
    <div class="box thin col" style="gap:2u"><span class="pill s2" style="align-self:flex-start">地面</span>
      <div class="row" style="gap:22u;align-items:flex-end;margin-top:4u"><div><div class="big" style="font-size:34u;white-space:nowrap">43.3<span style="font-size:16u"> 万把</span></div><p class="xs"><b>无弦吉他 2024 年的销量</b></p></div><div><div class="big" style="font-size:34u;white-space:nowrap">269.56<span style="font-size:16u"> 亿元</span></div><p class="xs"><b>整个乐器产业 2025 年的营收，下降 4.5%</b></p></div></div></div>
    <div class="box thin col" style="gap:2u"><span class="pill s2" style="align-self:flex-start">太空</span>
      <div class="row" style="gap:22u;align-items:flex-end;margin-top:4u"><div><div class="big" style="font-size:34u;white-space:nowrap">32<span style="font-size:16u"> 个座位</span></div><p class="xs"><b>私人进入轨道，2021 到 2025 年合计</b></p></div><div><div class="big" style="font-size:34u;white-space:nowrap">5500<span style="font-size:16u"> 万美元</span></div><p class="xs"><b>一个座位的报道价</b></p></div></div></div>
    <p class="sm sub">所以钱从地面挣。太空一年只有几个座位，它给的是名气。</p>
  </div>
  <div class="col grow" style="gap:8u;justify-content:center">
    <div class="row" style="align-items:flex-end;justify-content:center;gap:46u;height:230u;border-bottom:1.5u solid #000;padding:0 30u">
      <div class="col ctr" style="gap:4u;justify-content:flex-end;height:100%"><b style="font-size:15u">1.05 亿元</b><div style="width:74u;height:23u;background:#B6E1F8;border:1.5u solid #000;border-bottom:none;border-radius:8u 8u 0 0"></div></div>
      <div class="col ctr" style="gap:4u;justify-content:flex-end;height:100%"><b style="font-size:15u">9.68 亿元</b><div style="width:74u;height:208u;background:#7DC8E8;border:1.5u solid #000;border-bottom:none;border-radius:8u 8u 0 0"></div></div>
    </div>
    <div class="row" style="justify-content:center;gap:46u;padding:0 30u"><span style="width:74u;text-align:center" class="sm"><b>2023</b></span><span style="width:74u;text-align:center" class="sm"><b>2024</b></span></div>
    <p class="cap" style="margin-top:4u">中国无弦吉他在主流电商平台的销售额，魔镜洞察的数据。</p>
  </div>
</div>''', part=4, sub="市场")

LN = [("img/cut/p_body.webp", "fit", "主体", "会打碟的短吉他"), ("img/cut/p_keys.webp", "fit", "钢琴颈", "小钢琴加口袋吉他"), (pic("img/drum_back.jpg", "img/cut/p_drum.webp"), "", "波纹鼓", "看得见机芯的手鼓"),
      ("img/cut/p_strings.webp", "fit", "弦颈套件", "把按键换成真吉他的指法"), ("img/drum_window_one.jpg", "", "鼓的装饰包", "细沙、干花、流苏，装进鼓的夹层"),
      ("img/cut/p_screen.webp", "fit", "AI 会员", "新歌、课程和写歌")]
ln = "".join(f'<div class="tile grow"><div class="ti {c}"><img src="{f}" alt="{n}"></div><div class="tt"><b>{n}</b>{w}</div></div>' for f, c, n, w in LN)
S("line", f'''<div class="b">
  <p class="main">拆开卖六样。{hl("先买一件乐器就能弹")}，其余随时加购。</p>
  <div class="row grow" style="margin-top:12u;align-items:stretch;gap:10u">{ln}</div>
  <p class="cap" style="margin-top:8u">三件套是主体、钢琴颈和鼓。专辑片随主体送一张。</p>
</div>''', part=4, sub="卖什么")


S("bmc", f'''<div class="b">
  <p class="mainc">最后用一张画布收拢。{hl("硬件卖一次，会员和专辑持续收")}。</p>
  <div class="canvas" style="margin-top:8u;grid-template-rows:1fr 1fr 0.5fr">
    <div style="grid-column:1/3;grid-row:1/3"><h5>重要伙伴</h5><b>代工厂</b> 珠三角有现成的无弦吉他产线。我们给订单，它们多一个新品类。<br><br><b>音乐博主和吉他老师</b> 带货和课程都分成。<br><br><b>航天 IP 的授权方</b> 收授权费，多一个联名品。<br><br><b>文昌的民宿和航天展</b> 多一个留客的体验项目。</div>
    <div style="grid-column:3/5;grid-row:1/2"><h5>关键业务</h5><b>产品研发</b> 硬件和 AI 软件。<br><b>内容运营</b> 曲库和课程。<br><b>内容营销</b> 短视频和直播。<br><b>线下活动</b> 合奏局和发射日。<br><b>社区运营</b> 用户专辑的发布。</div>
    <div style="grid-column:3/5;grid-row:2/3"><h5>核心资源</h5><b>结构设计</b> 拆开合奏的三件套。<br><b>软件</b> 伴奏、教学和写歌的 AI。<br><b>内容</b> 曲库和用户的专辑。<br><b>品牌</b> 航天合作的 IP。</div>
    <div class="sky" style="grid-column:5/7;grid-row:1/3"><h5>价值主张</h5><b>① 给会弹的人</b> 一个包里三件乐器，拆开分给朋友，AI 把不会的人补到跟得上。<br><br><b>② 给想学会的人</b> 真指法加一步步的课，学会了不用换琴。<br><br><b>③ 给想写歌的人</b> 哼一句就有一首歌，弹完是一张能发的专辑。<br><br><b>④ 给场馆和航天机构</b> 几个人能同时上手的航天主题乐器。</div>
    <div style="grid-column:7/9;grid-row:1/2"><h5>客户关系</h5><b>会员订阅</b> 每周的新歌和课。<br><b>用户社区</b> 发布和交换专辑。<br><b>线下合奏局</b> 朋友带朋友。</div>
    <div style="grid-column:7/9;grid-row:2/3"><h5>渠道</h5><b>线上直营</b> 众筹、电商、品牌直播间。<br><b>线下体验</b> 琴行、航天展、文昌。<br><b>机构直销</b> 场馆和航天机构。</div>
    <div style="grid-column:9/11;grid-row:1/3;border-right:none"><h5>客户细分</h5><b>① 会弹、想带朋友玩的人</b><br>先做。<br><br><b>② 学过又放下的人</b><br><br><b>③ 想写歌、想发歌的人</b><br><br><b>④ 航天展、科技馆、民宿和航天机构</b></div>
    <div style="grid-column:1/6;grid-row:3/4;border-bottom:none"><h5>成本结构</h5><b>研发和模具</b>，<b>物料和代工</b>，<b>内容制作</b>，<b>营销投放和平台抽成</b>，<b>IP 授权费</b>。量产成本还没有核算。</div>
    <div style="grid-column:6/11;grid-row:3/4;border-bottom:none;border-right:none"><h5>收入来源</h5><b>硬件销售</b> 主体、钢琴颈、鼓和弦颈套件。<b>配件</b> 鼓的装饰包。<b>会员订阅</b> 新歌、课程和写歌。<b>专辑发布的抽成</b>。<b>场馆租售</b>。<b>联名授权</b>。</div>
  </div>
</div>''', part=4, sub="收拢")

MK = [("开售前", "攒名单", "每周一条内容。太空乐器六十年的故事，朋友试玩的视频。", "小红书、B 站、抖音，乐手社区。挂一个付订金的预约页。", "付订金预约的人数，目标 1130 到 2260 人", ""),
      ("开售", "众筹", "用香港公司在 Kickstarter 的音乐类首发，国内同时在摩点预售。", "Kickstarter，摩点。", "支持的人数，目标超过 Melo-D 的 451 人", "sky"),
      ("开售后", "直播和合奏局", "品牌自己的直播间天天播。线下办朋友带朋友的合奏局。", "抖音自播间，琴行，线下活动。", "直播间下单的比例，买第二件的比例", "")]
mk = '<span class="ar">→</span>'.join(f'<div class="box grow col {c}" style="gap:6u"><div class="row" style="gap:8u;align-items:center"><span class="tagb">{a}</span><b style="font-size:16u">{b}</b></div><p class="sm" style="margin-top:4u"><b>做什么</b> {d}</p><p class="sm"><b>在哪做</b> {e}</p><p class="xs" style="margin-top:auto"><b>看什么数字</b> {f}</p></div>' for a, b, d, e, f, c in MK)
S("mk0", f'''<div class="b" style="justify-content:center">
  <p class="main">营销分三段，{hl("先攒名单，再众筹，然后靠直播和线下活动")}。</p>
  <div class="row" style="margin-top:18u;align-items:stretch;gap:8u;height:236u">{mk}</div>
  <p class="cap" style="margin-top:14u">付 1 美元订金的预约者，最后有 20% 到 40% 下单。只留邮箱的是 0.5% 到 5%。按这个比例，要 1130 到 2260 人预约才有 451 人下单。比例来自做众筹服务的公司。</p>
</div>''', part=4, sub="怎么推")

CF = [("Kickstarter", "要香港公司和香港银行账户。", "约 9%", "Lava Genie 约 470 万港元，1574 人。", "海外首发", "sky"),
      ("摩点", "实名账号就能发。", "不低于 6%", "没有查到乐器项目。", "国内预售", "sky"),
      ("Indiegogo", "香港主体可以发。", "约 8%", "PopuPiano 57.9 万美元，2098 人。", "备选", ""),
      ("Makuake", "要日语页面和日本境内发货。", "20%", "没有查到同类的总额。", "进日本时再做", "")]
cf = "".join(f'<div style="grid-template-columns:86u 1.1fr 60u 1.2fr 70u;padding:8u 0;font-size:11.5u"><span class="pill s2 {h}">{a}</span><span>{b}</span><span>{c}</span><span class="sub">{d}</span><b>{e}</b></div>' for a, b, c, d, e, h in CF)
S("chan", f'''<div class="b" style="flex-direction:row;gap:26u">
  <div class="col" style="width:60%;justify-content:center">
    <p class="main">渠道有两条，{hl("众筹起步，直播间接着卖")}。</p>
    <div class="rows" style="margin-top:12u"><div style="grid-template-columns:86u 1.1fr 60u 1.2fr 70u"><span>众筹平台</span><span>谁能发</span><span>抽成</span><span>同类的成绩</span><span>怎么用</span></div>{cf}</div>
    <div class="row" style="margin-top:12u;gap:26u;align-items:flex-end"><div><div class="big" style="font-size:32u">50.5%</div><p class="xs"><b>Kickstarter 音乐类的成功率</b></p></div><div><div class="big" style="font-size:32u">24.9%</div><p class="xs"><b>科技类的成功率</b></p></div><p class="xs sub" style="flex:1">所以报音乐类。</p></div>
  </div>
  <div class="col grow" style="gap:6u;justify-content:center">
    <div class="scene" style="aspect-ratio:3/2"><img src="{pic("img/sc_camp.jpg", "img/sc_living.jpg")}" alt="朋友在营地里合奏，有人在拍"></div>
    <p class="sm"><b>直播间播什么</b> 一个人变成一支乐队。先一个人弹，朋友一件件拿走。</p>
    <p class="xs sub">LiberLive 七成以上的销量来自品牌自己的直播间，主直播间每天播 11 小时以上。</p>
  </div>
</div>''', part=4, sub="怎么推")

SPC = [("img/real/2022_wang_guzheng.jpg", "航天 IP 授权", "谈一个联名款", "华硕的航天联名笔记本在 2021 年首日成交超过 4600 万元。授权费没有公开。"),
       (pic("img/sc_launch.jpg", "img/sc_camp.jpg"), "发射场", "发射日在文昌摆体验琴", "文昌在 2025 年五一接待 37.81 万人次。酒泉 2024 年接待研学团队 65 万人次。"),
       ("img/scene.jpg", "冠名和搭载", "让琴跟着火箭和飞船上去", "谷神星一号有 11 次冠名发射。商业飞船迪迩五号在 2025 年带了 34 件载荷。价格都不公开。"),
       ("img/market/telemetron.jpg", "失重飞行", "拍一段失重里的合奏", "失重飞机一个座位 7950 欧元。空间站上乘员一小时要 13 万美元。")]
spc = "".join(f'<div class="tile grow"><div class="ti"><img src="{f}" alt="{a}"></div><div class="tt"><span class="tagb">{a}</span><b style="margin-top:4u">{b}</b><span class="sub xs">{c}</span></div></div>' for f, a, b, c in SPC)
S("spacemk", f'''<div class="b">
  <p class="mainc">航天合作有四条路。五位中国航天员在轨道上演奏过乐器，{hl("没有一件是商业产品")}。</p>
  <div class="row grow" style="margin-top:12u;align-items:stretch;gap:12u">{spc}</div>
  <p class="cap" style="margin-top:8u">第一张是王亚平在中国空间站弹古筝的新闻照片，第二、三张是场景示意图，第四张是 MIT 的照片。四条路都还没有接触过。</p>
</div>''', part=4, sub="怎么推")

AL = [("弹和写", "一个人，或者和朋友。"), ("自动录下", "每一件各一轨。"), ("做成专辑", "封面按当时空间站的位置生成。"), ("发布", "发到我们的软件里。"), ("别人听和买", "还能关掉一轨跟着弹。")]
al = '<span class="ar">→</span>'.join(f'<div class="box thin grow col ctr" style="gap:4u;{"background:#B6E1F8" if i == 3 else ""}"><b style="font-size:13.5u">{a}</b><span class="xs">{b}</span></div>' for i, (a, b) in enumerate(AL))
S("album", f'''<div class="b" style="flex-direction:row;gap:26u">
  <div class="col" style="width:30%;gap:8u;justify-content:center">
    <p class="main">专辑片里装的是{hl("用户自己的专辑")}。</p>
    <div class="scene" style="aspect-ratio:3/2"><img src="img/album.jpg" alt="专辑片装在琴背"></div>
    <p class="cap">专辑片的示意图。它是这张专辑的实体，可以取下来送人。</p>
  </div>
  <div class="col grow" style="gap:12u;justify-content:center">
    <div class="row" style="align-items:stretch;gap:5u;height:112u">{al}</div>
    <div class="li">{st("我们的收入")}<div class="sm">专辑在软件里卖出去，平台抽成。写歌和发布放在 AI 会员里。</div></div>
    <div class="li">{st("为什么有人发")}<div class="sm">{ALBUM_WHY}</div></div>
    <div class="li">{st("还没做")}<div class="sm">发布和售卖的软件还没有做。演示里已经能录。</div></div>
  </div>
</div>''', part=4, sub="卖什么")

EN = [("第一步", "直播把量做起来", "品类已经验证", "done", "短视频带出关注，品牌自己的直播间成交。", "LiberLive 的话题播放 19.3 亿次。"),
      ("第二步", "朋友各买一件", "我们独有，还没验证", "", "买了主体的人再买钢琴颈和鼓。朋友玩过以后，买自己的那一件。", "在美国，24% 的 Switch 2 买家加购了手柄。"),
      ("第三步", "进场馆，出海", "要一家家谈", "wip", "航天展、科技馆和文昌的民宿成批买。海外走 Kickstarter。", "恩雅的智能吉他七成以上卖到海外。")]
en = '<span class="ar">→</span>'.join(f'<div class="box grow col {"sky" if i == 0 else ""}" style="gap:6u"><div class="row" style="gap:8u;align-items:center"><span class="tagb">{a}</span>{st(c, d)}</div><b style="font-size:16u">{b}</b><p class="sm">{e}</p><p class="xs" style="margin-top:auto"><b>先例</b> {f}</p></div>' for i, (a, b, c, d, e, f) in enumerate(EN))
S("growth", f'''<div class="b" style="justify-content:center">
  <p class="main">增长分三步，{hl("先靠直播把量做起来")}。</p>
  <div class="row" style="margin-top:16u;align-items:stretch;gap:8u;height:190u">{en}</div>
  <p class="cap" style="margin-top:14u">第二步是别的智能吉他没有的。它们一个人买、一个人用。</p>
</div>''', part=4, sub="怎么长大")

RD = [("做出样机", "五版样机，一版一版验证。", "拿到授权", "和航天 IP 的授权方谈一个联名款。", "华硕的航天联名笔记本，首日成交超过 4600 万元。", "联名款。众筹时能打航天的名字。"),
      ("众筹首发", "Kickstarter 的音乐类，国内用摩点。", "做出内容", "发射日去文昌办体验。上失重飞机拍一段合奏。", "文昌 2025 年五一接待 37.81 万人次。失重飞机一个座位 7950 欧元。", "宣传片和现场视频。放进直播间。"),
      ("直播间和渠道", "品牌自播间，琴行，出海。", "送上太空", "让琴跟着火箭或飞船上去一次，再争取交给航天员在轨道上弹。", "谷神星一号有 11 次冠名发射。五位中国航天员在轨演奏过，用的都不是商业产品。", "「上过太空的琴」。长期的宣传 IP。")]
r1 = "".join(f'<div class="box thin sky col" style="gap:2u"><b style="font-size:14u">{a}</b><span class="xs">{b}</span></div>' for a, b, *_ in RD)
r2 = "".join(f'<div style="text-align:center"><span class="pill s2" style="white-space:normal">↑ {g}</span></div>' for *_, g in RD)
r3 = "".join(f'<div class="box thin col" style="gap:3u"><b style="font-size:14u">{c}</b><span class="sm">{d}</span><span class="xs sub" style="margin-top:auto"><b style="color:#000">先例</b> {e}</span></div>' for _, _, c, d, e, _ in RD)
S("road", f'''<div class="b" style="justify-content:center">
  <p class="main">航天合作和卖琴{hl("同时推进")}，每走一步都给卖琴添一样东西。</p>
  <div style="display:grid;grid-template-columns:62u 1fr 1fr 1fr;gap:9u 14u;margin-top:16u;align-items:stretch">
    <div class="col" style="justify-content:center"><b style="font-size:15u">地面</b><span class="xs sub">卖琴</span></div>{r1}
    <div class="col" style="justify-content:center"><span class="xs sub">航天给地面的</span></div>{r2}
    <div class="col" style="justify-content:center"><b style="font-size:15u">航天</b><span class="xs sub">谈合作</span></div>{r3}
  </div>
  <p class="cap" style="margin-top:14u">反过来，卖出去的琴和用户是谈下一步合作的底气。航天这三步都还没有接触过，价格都不公开。</p>
</div>''', part=4, sub="怎么推")

# ================================================================ 5 制作
# 总：总览。分：设计，图纸和物料，仿真。总：流程、测试和需要的东西
P5 = [("bench", "设计", "同行的做法，系统框图，功能对照"), ("draw1", "图纸、物料和预算", "总装、拼板、细节、爆炸、零件"), ("sim", "仿真", "四项，每项一段视频"), ("flow", "流程、测试和需要的东西", "怎么做，怎么测，还缺什么")]
S("p5", f"""<div class="b" style="flex-direction:row;gap:30u">
  <div style="width:56%;display:grid;grid-template-columns:1fr 1fr;gap:10u;align-content:center"><img src="img/make/wiring.svg" alt="系统框图" style="width:100%;display:block"><img src="img/make/assembly.svg" alt="总装图" style="width:100%;display:block"><img src="img/make/slab.svg" alt="拼板形态图" style="width:100%;display:block"><img src="img/make/explode.svg" alt="爆炸图" style="width:100%;display:block"></div>
  <div class="col grow" style="justify-content:center;gap:12u">
    <p class="main" style="font-size:21u">演示已经能弹，{hl("下一步照图做成实物")}。</p>
    <p class="sm sub">图纸、物料和预算按弦版做。这一部分讲四件事</p>{idx(P5)}
  </div>
</div>""", part=5, sub="总览")

BN = [("liberlive", "LiberLive C1", "免喷涂的 ABS 加 PC，铝件喷砂阳极氧化", "硅胶", "20 瓦低音加 5 瓦高音", "吉他采样"),
      ("lava", "Lava Genie", "PC 加 ABS", "硅胶触控指板", "20 瓦低音加 12 瓦", "录音采样"),
      ("enya", "恩雅 Cyber-G", "ABS", "硅胶指板", "20 瓦低音加 10 瓦高音", "24 种内置音色"),
      ("aeroband", "AeroBand", "ABS 和 PC", "硅胶指板，右手是钢弦", "30 瓦", "传感触发合成的音色")]
BG = "grid-template-columns:136u 1.35fr 1fr 1fr 1fr"
bn = "".join(f'<div style="{BG};padding:7u 0;font-size:11.5u"><span class="row" style="gap:8u;align-items:center"><img class="th" src="img/market/{im}.jpg" alt=""><b>{n}</b></span><span>{a}</span><span>{b}</span><span>{c}</span><span>{d}</span></div>' for im, n, a, b, c, d in BN)
S("bench", f"""<div class="b" style="justify-content:center">
  <p class="main">同行的做法很一致，{hl("我们的用料和发声照着定")}。</p>
  <div class="rows" style="margin-top:12u"><div style="{BG}"><span>产品</span><span>外壳</span><span>手碰的地方</span><span>扬声器</span><span>声音从哪来</span></div>{bn}
    <div style="{BG};padding:9u 6u;font-size:11.5u;background:#B6E1F8;border-radius:8u;margin-top:4u"><b>ORBITA</b><span>免喷涂的 ABS 加 PC，铝框喷砂阳极氧化</span><span>钢弦，硅胶鼓面</span><span>4 只 3 瓦，每件自己出声</span><span>拨弦物理模型，再加采样</span></div></div>
</div>""", part=5, sub="设计")

S("arch", f"""<div class="b" style="justify-content:center">
  <p class="main">三件各有主控、电池和扬声器，{hl("主体里的 AI 控制所有")}。</p>
  <div class="grow" style="min-height:0;margin-top:6u"><img class="fig" src="img/make/wiring.svg" alt="系统框图，三件各自的主控和主体里的 AI 核心板"></div>
</div>""", part=5, sub="设计")

FN = [("扫弦和拨弦，带轻重", "6 根弦，触摸加压电", "反面 6 根弦", ""), ("真品位", "36 个分开的触点", "48 个分开的触点", ""), ("琴键", "", "24 路触摸", ""), ("打鼓，带轻重", "", "", "5 片压电片"),
      ("摇沙", "", "", "加速度计"), ("转盘变调和打碟", "12 位磁编码器", "", ""), ("触屏和话筒", "4 英寸触屏，话筒", "", ""), ("教学亮灯", "灯", "灯", "灯"),
      ("自己出声", "2 只扬声器", "1 只扬声器", "1 只扬声器"), ("拆开单独运作", "主控，3 块电池", "主控，1 块电池", "主控，1 块电池"), ("AI 控制所有", "AI 核心板", "听主体的指令", "听主体的指令"), ("专辑片", "四个触点的接口", "", "")]
FG = "grid-template-columns:1.1fr 1fr 1fr 1fr"
cell = lambda x: f'<span>{x}</span>' if x else '<span style="color:#D1CFCF">无</span>'
fn = "".join(f'<div style="{FG};padding:4.6u 0;font-size:11.5u"><b>{a}</b>{cell(b)}{cell(c)}{cell(d)}</div>' for a, b, c, d in FN)
S("func", f"""<div class="b" style="justify-content:center">
  <p class="main">十二项功能，{hl("每一项都有对应的硬件")}。</p>
  <div class="rows" style="margin-top:10u"><div style="{FG}"><span>功能</span><span>主体</span><span>钢琴颈</span><span>波纹鼓</span></div>{fn}</div>
</div>""", part=5, sub="设计")

S("draw1", f"""<div class="b" style="justify-content:center">
  <p class="main">吉他形态{hl("长 675、宽 298 毫米")}，琴身厚 20，转盘处 38。</p>
  <div class="grow" style="min-height:0;margin-top:6u"><img class="fig" src="img/make/assembly.svg" alt="总装图，主视图和俯视图，带尺寸"></div>
</div>""", part=5, sub="图纸、物料和预算")

S("slab", f"""<div class="b" style="justify-content:center">
  <p class="main">拼成一块是{hl("264 × 203 毫米，背面全在一个平面上")}，里面的零件都排得下。</p>
  <div class="grow" style="min-height:0;margin-top:6u"><img class="fig" src="img/make/slab.svg" alt="拼板形态图，正面、背面和主体的剖面，带尺寸"></div>
</div>""", part=5, sub="图纸、物料和预算")

S("draw2", f"""<div class="b" style="justify-content:center">
  <p class="main">关键尺寸都定了，{hl("三件同为 20 毫米厚")}，弦距 8.4，接缝插进 12。</p>
  <div class="grow" style="min-height:0;margin-top:6u"><img class="fig" src="img/make/details.svg" alt="钢琴颈剖面、拨弦区、鼓的叠层、接缝的插接"></div>
</div>""", part=5, sub="图纸、物料和预算")

BOM = [("1", "钢琴颈", "铝侧轨喷砂阳极氧化，ABS 加 PC 的壳和琴键"), ("2", "短颈", "铝侧轨，ABS 加 PC 指板，分段品丝"), ("3", "触屏", "4 英寸窄长触屏，玻璃盖板"),
       ("4", "转盘", "铝合金，车削，喷砂阳极氧化"), ("5", "弦和横条", "6 根钢弦，铝合金横条"), ("6", "主体", "铝合金，中轴和转盘座一个零件，ABS 加 PC 面板"),
       ("7", "左弧框", "铝合金，喷砂阳极氧化"), ("8", "波纹鼓", "硅胶击打面，ABS 加 PC 中框，透明 PC 背板"), ("9", "专辑片", "ABS 加 PC，免喷涂"), ("10", "右框", "铝合金，连着底部的弯月，喷砂阳极氧化")]
DG = "grid-template-columns:22u 0.6fr 2.4fr"
bom = "".join(f'<div style="{DG};padding:4.6u 0;font-size:12u"><span class="num">{n}</span><b>{a}</b><span>{m}</span></div>' for n, a, m in BOM)
S("draw3", f"""<div class="b" style="flex-direction:row;gap:20u">
  <div class="col" style="width:47%;gap:6u;justify-content:center">
    <p class="main">弦版的爆炸图和外壳用料，{hl("十个零件都定了材料")}。</p>
    <img class="fig" src="img/make/explode.svg" alt="爆炸图，十个零件带编号" style="height:auto;margin-top:4u">
  </div>
  <div class="col grow" style="justify-content:center"><div class="rows"><div style="{DG}"><span></span><span>零件</span><span>材料和表面</span></div>{bom}</div></div>
</div>""", part=5, sub="图纸、物料和预算")

MT = [("传感", "两组钢弦的触摸和压电，36 个品位触点，磁编码器", "24 路触摸，48 个品位触点，6 根弦，加速度计", "5 片压电片，加速度计"),
      ("主控", "AI 核心板，实时主控，4 英寸窄长触屏，话筒", "实时主控", "实时主控"),
      ("发声", "功放，2 只 3 瓦扬声器", "功放，1 只 3 瓦扬声器", "功放，1 只 3 瓦扬声器"),
      ("电池", "3 块 1000 毫安时，充电口", "1 块 1000 毫安时", "1 块 1000 毫安时"),
      ("连接", "三组四触点接口，短颈的铰链和扳扣，边框的快拆扣", "四触点接口，弹簧销", "四触点接口，磁铁")]
mt = "".join(f'<span class="pill s2" style="justify-self:start;align-self:center">{c}</span>' + "".join(f'<div class="box thin" style="padding:5u 10u;font-size:11.5u;line-height:1.35;display:flex;align-items:center">{x}</div>' for x in (a, b, d)) for c, a, b, d in MT)
BG = [("功能样机", ("1522", "电子件 1272，打印的壳 250"), ("856", "电子件 606，打印的壳 250"), ("555", "电子件 305，打印的壳 250")),
      ("外观样机", ("18750", "铝件 8 件，塑料件 5 件"), ("3100", "铝件 2 件，塑料件 3 件"), ("2170", "塑料件 3 件，硅胶鼓面 1 件"))]
bg = "".join(f'<span class="pill s2" style="justify-self:start;align-self:center">{c}</span>' + "".join(f'<div class="box thin" style="padding:4u 10u;display:flex;align-items:baseline;gap:9u"><span class="big" style="font-size:19u;white-space:nowrap">{n}<span style="font-size:11u"> 元</span></span><span class="xs sub">{d}</span></div>' for n, d in x) for c, *x in BG)
S("bom", f"""<div class="b" style="justify-content:center">
  <p class="main">三件各做一件，{hl("功能样机共约 2900 元，外观样机共约 2.4 万元")}。</p>
  <div style="display:grid;grid-template-columns:78u 1.25fr 1fr 1fr;gap:5u 8u;margin-top:8u;align-items:stretch">
    <span></span><b style="font-size:13.5u">主体</b><b style="font-size:13.5u">钢琴颈</b><b style="font-size:13.5u">波纹鼓</b>{mt}
    <b style="grid-column:1/-1;font-size:13.5u;margin-top:9u">制作预算，每一件各做一个</b>{bg}
  </div>
  <p class="cap" style="margin-top:9u">电子件按 12 月 26 日的在售价，外壳按手板厂 2026 年公开价目的中间值，还没有询价。不含人工。</p>
</div>""", part=5, sub="图纸、物料和预算")

SM = [("seam", "接缝", "琴头挂 2 千克，下沉 0.95 毫米，应力 33 兆帕"), ("latency", "延迟", "拨弦 5.2 毫秒，按键 5.6 毫秒"), ("touch", "读错弦", "慢弹 0，快弹 3.1%"), ("fret", "品位", "1350 种按法，读错 0")]
def simtile(f, a, d): return f'<div class="col grow" style="gap:6u;min-width:0"><div class="scene" style="aspect-ratio:16/9;border-width:1.5u;border-radius:10u"><video class="screenonly" src="img/sim/{f}.mp4" poster="img/sim/{f}.png" autoplay loop muted playsinline style="width:100%;height:100%;object-fit:contain;display:block;background:#fff"></video><img class="printonly" src="img/sim/{f}.png" alt="{a}的仿真" style="width:100%;height:100%;object-fit:contain"></div><p style="font-size:14u"><b>{a}</b> {d}</p></div>'
S("sim", f"""<div class="b" style="justify-content:center">
  <p class="main">琴头挂 2 千克只下沉 0.95 毫米，{hl("拨弦 5.2 毫秒出声")}。</p>
  <div class="row" style="margin-top:12u;gap:18u;align-items:flex-start">{simtile(*SM[0])}{simtile(*SM[1])}</div>
  <p class="cap" style="margin-top:12u">接缝用有限元，22272 个单元，应力是铝材屈服下限的三分之一。延迟抽了 20 万次。</p>
</div>""", part=5, sub="仿真")
S("sim2", f"""<div class="b" style="justify-content:center">
  <p class="main">{hl("1350 种按法全部读对")}，慢弹不读错弦。</p>
  <div class="row" style="margin-top:12u;gap:18u;align-items:flex-start">{simtile(*SM[2])}{simtile(*SM[3])}</div>
  <p class="cap" style="margin-top:12u">另外算过 480 种按法的音高，最多偏 2.6 音分。短颈翻折每 1 度核对一次，没有碰撞。</p>
</div>""", part=5, sub="仿真")

FL = [("外壳", ["出零件图，定颜色和表面", "手板厂加工和表面处理", "试装，量尺寸，对颜色"]), ("电路", ["备料，到货验收", "焊三块主控板，接传感", "逐路看读数"]), ("程序", ["定三件之间的消息", "写固件，接上 AI", "按一个键出一个声"])]
fl = "".join(f'<span class="pill s2" style="justify-self:start;align-self:center">{lane}</span>' + "".join(f'<div class="box thin" style="padding:6u 10u;font-size:12u;display:flex;align-items:center">{c}</div>' for c in cells) for lane, cells in FL)
TS = [("网页演示", "sky", "没人教，会不会玩", "5 人里 4 人自己做完三件事"), ("网页演示", "sky", "教得会吗", "5 人里 4 人按对 3 个和弦"), ("外观样机", "", "琴键做多宽", "窄键的错不到宽键的两倍"), ("外观样机", "", "接缝牢不牢", "挂 2 千克，拆合 200 次不松"),
      ("功能样机", "", "碰弦多久出声", "10 毫秒以内"), ("功能样机", "", "会不会读错弦", "读错不到 2%"), ("合成的样机", "", "朋友会不会拆开一起弹", "5 组里 3 组有人自己递给别人")]
ts = "".join(f'<div class="box thin col" style="flex:1;min-width:0;gap:4u;padding:8u 9u"><span class="tagb" style="align-self:flex-start;font-size:9.5u;padding:0 7u;{"background:#B6E1F8" if c else ""}">{g}</span><b style="font-size:12.5u;line-height:1.3">{q}</b><p class="xs" style="margin-top:auto"><b>过关</b> {r}</p></div>' for g, c, q, r in TS)
ND = [("2.7 万元做样机", "功能样机和外观样机各一套"), ("二十位试用的人", "十位会乐器，十位买过无弦吉他"), ("航天方向的引荐", "航天展、文昌的民宿、航天 IP 的授权方")]
nd = "".join(f'<div class="box sky thin col" style="flex:1;min-width:0;gap:1u;padding:7u 12u"><b style="font-size:13.5u">{a}</b><span class="sm">{b}</span></div>' for a, b in ND)
S("flow", f"""<div class="b" style="justify-content:center">
  <p class="main">三条线同时做，过七项测试，{hl("还需要三样东西")}。</p>
  <div style="display:grid;grid-template-columns:54u 1fr 1fr 1fr 18u 0.8fr;gap:5u 8u;margin-top:8u;align-items:stretch">
    <span></span><span class="sm sub"><b style="color:#000">1</b> 备料和出图</span><span class="sm sub"><b style="color:#000">2</b> 加工</span><span class="sm sub"><b style="color:#000">3</b> 单件检查</span><span></span><span class="sm sub"><b style="color:#000">4</b> 总装</span>
    {fl}
    <span class="ar" style="grid-column:5;grid-row:2/5;align-self:center">→</span>
    <div class="box thin" style="grid-column:6;grid-row:2/5;display:flex;flex-direction:column;justify-content:center;gap:4u;font-size:12u"><b style="font-size:15u">合成一台</b>电路装进外壳，三件接上。</div>
  </div>
  <p class="sm sub" style="margin-top:12u"><b style="color:#000">5</b> 测试，不过关的退回第 2 步</p>
  <div class="row" style="margin-top:5u;align-items:stretch;gap:6u;height:100u">{ts}</div>
  <p class="sm sub" style="margin-top:12u"><b style="color:#000">我们需要</b></p>
  <div class="row" style="margin-top:5u;align-items:stretch;gap:8u">{nd}</div>
</div>""", part=5, sub="流程、测试和需要的东西")

# ================================================================ 总
S("end", f'''<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12u">
  <img src="img/cut/s_flat.webp" alt="" style="height:34%">
  <p style="font-size:22u"><b>能拆给朋友一起弹的 AI 吉他。</b></p>
  <p style="font-size:13.5u">哼一句，它写成歌。拆开，你们一起弹。录下来，发成自己的专辑。</p>
  <a class="btn" id="demobtn" target="_blank" rel="noopener" href="demo/index.html">打开能弹的演示</a>
  <p class="sm sub screenonly" id="demonote">现在点开就能弹。AI 弹钢琴用的模型和话筒，要先双击本文件夹里的「打开汇报.command」，从它打开的页面里再点。</p>
  <p class="sm sub printonly">网页版和能弹的演示在 xanthiawang.github.io/orbita</p>
</div>''', bare=True)

SRC = load("deck_sources").SRC + getattr(peers, "SRC", []) + cn.SRC
seen = set(); src = ""
for t, u in SRC:
    if u not in seen:
        seen.add(u); src += f'<a href="{u}">{t}</a>'
S("sources", f'''<div class="b">
  <p class="main">资料出处</p>
  <div class="src" style="margin-top:10u">{src}</div>
  <p class="cap" style="margin-top:auto">照片用于课程汇报。产品图、结构图和场景图由我们生成，是示意图。</p>
</div>''', lab="附")

# ================================================================ 输出
JS = r'''
"use strict";
const S = [...document.querySelectorAll(".s")];
S.forEach((s, i) => { if (i > 0 && s.id !== "end") { const p = document.createElement("div"); p.className = "pg"; p.textContent = i + 1; s.querySelector(".in").appendChild(p); } });
// 地址里带 only=页名 时只显示那一页，用来单页检查和导出
const only = new URLSearchParams(location.search).get("only"); if (only) S.forEach(s => { if (s.id !== only) s.style.display = "none"; });
const cur = () => { let k = 0; S.forEach((s, i) => { if (s.getBoundingClientRect().top < innerHeight * 0.5) k = i; }); return k; };
const go = i => S[Math.max(0, Math.min(S.length - 1, i))].scrollIntoView({ behavior: "smooth" });
addEventListener("keydown", e => {
  if (["ArrowRight", "ArrowDown", "PageDown", " "].includes(e.key)) { e.preventDefault(); go(cur() + 1); }
  if (["ArrowLeft", "ArrowUp", "PageUp"].includes(e.key)) { e.preventDefault(); go(cur() - 1); }
  if (e.key === "Home") go(0); if (e.key === "End") go(S.length - 1);
});
// 零件图：编号和说明互相点亮
const pins = [...document.querySelectorAll(".pin")], items = [...document.querySelectorAll("#parts .li")];
const hot = k => { pins.forEach(p => p.classList.toggle("hot", p.dataset.k === k)); items.forEach(i => i.classList.toggle("hot", i.dataset.k === k)); };
[...pins, ...items].forEach(e => { e.addEventListener("mouseenter", () => hot(e.dataset.k)); e.addEventListener("mouseleave", () => hot(null)); });
// 说一句、点一下、拿走一件：四种情况下谁在弹
const SAY = [
  { t: "一个人弹吉他", q: "「来一首慢歌，我弹吉他。」", G: ["", "你"], K: ["ai", "AI"], D: ["ai", "AI"], note: "你弹主体。钢琴颈和鼓接在琴上，由 AI 来弹。" },
  { t: "一个人只弹钢琴", q: "「我只想弹钢琴，你用吉他和鼓给我配。」", G: ["ai", "AI"], K: ["", "你"], D: ["ai", "AI"], note: "拿下钢琴颈，主体和鼓自己弹起来。" },
  { t: "两个人", q: "「钢琴交给我朋友，鼓你来。」", G: ["", "你"], K: ["", "朋友"], D: ["ai", "AI"], note: "朋友拿走钢琴颈。AI 只剩鼓，并跟着你们的速度。" },
  { t: "三个人", q: "「我们三个自己弹，你帮我们对齐。」", G: ["", "你"], K: ["", "朋友"], D: ["", "朋友"], note: "三件都有人弹。AI 不出声，只对齐速度和调。" }
];
const pick = document.getElementById("pick");
function setSay(n) {
  [...pick.children].forEach((b, i) => b.classList.toggle("on", i === n));
  for (const k of ["G", "K", "D"]) { const el = document.getElementById("w" + k), [cls, who] = SAY[n][k]; el.className = "box grow " + cls; el.querySelector("b").textContent = who; }
}
if (pick) { SAY.forEach((s, i) => { const b = document.createElement("button"); b.className = "pill"; b.textContent = s.t; b.onclick = () => setSay(i); pick.appendChild(b); }); setSay(1); }
// 演示按钮：从 http 或 https 打开的页面，演示里的 AI 模型和话筒都能用
(() => {
  const note = document.getElementById("demonote");
  if (note && location.protocol.startsWith("http")) note.textContent = "现在点开是完整版，AI 伴奏和话筒都能用。";
})();
'''

ORDER = "cover one map p1 who peers gapmx p2 three versions forms drumwin ai3 say teach compose parts inner pack esplit eplay esize ewin evoyage p3 wall cases orbit p4 mkt line album mk0 chan road growth bmc p5 bench arch func draw1 slab draw2 draw3 bom sim sim2 flow end sources".split()
_d = dict(slides); slides = [(k, _d[k]) for k in ORDER]

css = U(re.sub(r"/\*.*?\*/\s*", "", (here / "deck_style.css").read_text(encoding="utf-8"), flags=re.S))
body = "\n".join(f'<section class="s" id="{sid}"><div class="in">' + re.sub(r'style="([^"]*)"', lambda m: 'style="' + U(m.group(1)) + '"', h) + "</div></section>" for sid, h in slides)
page = f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>ORBITA 一把能拆成一支乐队的琴</title>
<style>{css}</style>
</head>
<body>
{body}
<script>{JS}</script>
</body>
</html>
'''
(root / "index.html").write_text(page, encoding="utf-8")

# 能弹的演示放一份在 demo 里，汇报和演示在同一个网站下
demo_src = root.parent / "拨弦模型_2026-12-25"
if demo_src.exists():
    import shutil
    (root / "demo").mkdir(exist_ok=True)
    shutil.copy2(demo_src / "index.html", root / "demo" / "index.html")
    for d in ("models", "vendor", "img"):
        shutil.copytree(demo_src / d, root / "demo" / d, dirs_exist_ok=True)

# 自查：缺图，括号、冒号、破折号，讲过往的词
missing = [s for s in re.findall(r'<(?:img|video)[^>]+src="([^"]+)"', page) if not (root / s).exists()]
text = re.sub(r"<style>.*?</style>|<script>.*?</script>|<svg.*?</svg>|<[^>]+>", " ", page, flags=re.S)
bad = [(m.group(), text[max(0, m.start() - 14):m.end() + 14].strip()) for m in re.finditer(r"[（）()：:]|注：|说明|备注|——|—", text)]
hist = [(m.group(), text[max(0, m.start() - 12):m.end() + 12].strip()) for m in re.finditer(r"原来|之前|已改|改掉|改成|推翻|重新|修正|物理状态|发动机|加码|筹码|小乘组|看的数|对标|收尾", text)]
print("页数", len(slides), "图片", len(re.findall(r"<img ", page)), "缺失", missing)
print("括号冒号破折号", bad)
print("讲过往的词", hist)
# 页面用到的图和演示文件，有没有哪个没进仓库
import subprocess
try:
    tracked = set(subprocess.run(["git", "-c", "core.quotepath=false", "ls-files"], cwd=root, capture_output=True, text=True, check=True).stdout.split("\n"))
    need = sorted(set(re.findall(r'<(?:img|video)[^>]+src="([^"]+)"', page)) | {str(f.relative_to(root)) for f in (root / "demo").rglob("*") if f.is_file() and f.name != ".DS_Store"})
    print("没进仓库的文件", [f for f in need if f not in tracked])
except Exception as e:
    print("没进仓库的文件 没查成", e)

# 导出 PDF：python3 build/deck.py --pdf。一页一屏，16 比 9，页内的跳转保留，演示按钮指向线上的演示
import sys
if "--pdf" in sys.argv:
    import datetime, fitz
    LIVE = "https://xanthiawang.github.io/orbita/"
    out = root / f"ORBITA_路演稿_{datetime.date.today().isoformat()}.pdf"
    tmp = pathlib.Path("/tmp/orbita_deck_print.pdf")
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--user-data-dir=/tmp/orbita_headless_pdf", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={tmp}", (root / "index.html").as_uri()], check=True, capture_output=True)
    doc = fitz.open(tmp); fixed = 0
    for pg in doc:
        for l in pg.get_links():
            if l["kind"] == fitz.LINK_LAUNCH or str(l.get("uri", "")).startswith(("file:", "http://127.0.0.1", "http://localhost")):
                pg.delete_link(l); pg.insert_link({"kind": fitz.LINK_URI, "from": l["from"], "uri": LIVE + "demo/index.html"}); fixed += 1
    doc.set_metadata({"title": "ORBITA 路演稿", "author": "", "subject": "", "keywords": "", "creator": "", "producer": ""})
    doc.save(out, garbage=3, deflate=True); n = doc.page_count; doc.close()
    print("PDF", out.name, "页数", n, "改成线上地址的链接", fixed, "大小", round(out.stat().st_size / 1e6, 1), "MB")
