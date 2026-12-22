# -*- coding: utf-8 -*-
# 扩容生成器：按 ORDER 生成新页面，并统一刷新全站侧边栏、上一页/下一页、首页卡片与学习路线。
# 运行：python expand_site.py，随后运行 python build_search.py 重建搜索索引。
import re,html,pathlib
from wiki_content import PAGES
ROOT=pathlib.Path(__file__).resolve().parent
ORDER=[
('语言基础',['basic','stl','lang']),
('基础算法',['enum','recursion','sort','binary','trisect','greedy','prefix','twopointer','highprec','bits','misc','cdq','pbin']),
('搜索',['dfs','bfs','search-adv','meet']),
('动态规划',['dp','dp-tree','dp-state','dp-digit','dp-opt']),
('字符串',['string','zfunc','trie','acam','manacher','sa','minstr','sam']),
('数学',['math','exgcd','euler','comb','matrix','gauss','basis','game','cantor','expect','mobius','lagrange','fft']),
('数据结构',['ds','segtree-adv','st','heap','treap','splay','block','hld','persistent','segmerge','lichao','cartesian','odt','scanline']),
('图论',['graph','spfa','lca','tarjan','bipartite','euler-path','flow','dsutree','centroid']),
('计算几何',['geo']),
]
FLAT=[d for _,ds in ORDER for d in ds]
def esc(s):
    return html.escape(s,quote=False)
def render_body(blocks):
    out=[]
    for b in blocks:
        t=b[0]
        if t=='h2':out.append('<h2>'+b[1]+'</h2>')
        elif t=='h3':out.append('<h3>'+b[1]+'</h3>')
        elif t=='p':out.append('<p>'+b[1]+'</p>')
        elif t=='pre':out.append('<pre><button class="copy">复制</button><code>'+esc(b[1])+'</code></pre>')
        elif t=='tip':out.append('<div class="tip">'+b[1]+'</div>')
        elif t=='warn':out.append('<div class="warn">'+b[1]+'</div>')
        elif t=='ul':out.append('<ul>'+''.join('<li>'+i+'</li>' for i in b[1])+'</ul>')
        else:raise ValueError('未知块类型 '+t)
    return '\n'.join(out)
def aside_html(cur,prefix):
    s='<aside id="side"><a class="nl'+(' on' if cur=='home' else '')+'" href="'+prefix+'index.html">🏠 首页</a>'
    for cat,ds in ORDER:
        s+='<div class="cat">'+cat+'</div>'
        for d in ds:
            s+='<a class="nl'+(' on' if d==cur else '')+'" href="'+prefix+d+'/index.html">'+TITLES[d]+'</a>'
    return s+'</aside>'
def pn_html(d):
    i=FLAT.index(d)
    if i>0:pv='<a href="../'+FLAT[i-1]+'/index.html">← '+TITLES[FLAT[i-1]]+'</a>'
    else:pv='<a href="../index.html">← 首页</a>'
    if i<len(FLAT)-1:nx='<a href="../'+FLAT[i+1]+'/index.html">'+TITLES[FLAT[i+1]]+' →</a>'
    else:nx='<a href="../index.html">回到首页 →</a>'
    return '<div class="pn">'+pv+nx+'</div>'
home_txt=(ROOT/'index.html').read_text(encoding='utf-8')
CARDS={}
for m in re.finditer(r'<a class="card" data-kw="([^"]*)" href="([^"]+)/index.html"><b>(.*?)</b><span>(.*?)</span></a>',home_txt):
    CARDS[m.group(2)]={'kw':m.group(1),'title':m.group(3),'desc':m.group(4)}
for d,p in PAGES.items():
    CARDS[d]={'kw':p['kw'],'title':p['title'],'desc':p['desc']}
TITLES={d:CARDS[d]['title'] for d in FLAT}
assert set(FLAT)==set(CARDS),'板块清单与卡片不一致: '+str(set(FLAT)^set(CARDS))
tpl=(ROOT/'dfs'/'index.html').read_text(encoding='utf-8')
def make_page(d):
    p=PAGES[d]
    body='<h1>'+p['title']+'</h1>\n<div id="toc"></div>\n'+render_body(p['body'])+'\n'+pn_html(d)
    txt=tpl
    txt=re.sub(r'<title>[\s\S]*?</title>','<title>'+p['title']+' · C++ OI Wiki</title>',txt,count=1)
    txt=re.sub(r'<aside id="side">[\s\S]*?</aside>',lambda m:aside_html(d,'../'),txt,count=1)
    txt=re.sub(r'<main><article>[\s\S]*?</article></main>',lambda m:'<main><article>\n'+body+'\n</article></main>',txt,count=1)
    return txt
def refresh(txt,cur,prefix):
    txt=re.sub(r'<aside id="side">[\s\S]*?</aside>',lambda m:aside_html(cur,prefix),txt,count=1)
    if cur!='home':
        txt=re.sub(r'<div class="pn">[\s\S]*?</div>',lambda m:pn_html(cur),txt,count=1)
    return txt
def main():
    made=0
    for d in FLAT:
        f=ROOT/d/'index.html'
        if d in PAGES and not f.exists():
            f.parent.mkdir(exist_ok=True)
            f.write_text(make_page(d),encoding='utf-8')
            made+=1
        else:
            txt=f.read_text(encoding='utf-8')
            f.write_text(refresh(txt,d,'../'),encoding='utf-8')
    grids=''
    for cat,ds in ORDER:
        grids+='<div class="catBlock"><h2 class="catTitle">'+cat+'</h2><div class="grid">'
        for d in ds:
            c=CARDS[d]
            grids+='<a class="card" data-kw="'+c['kw']+'" href="'+d+'/index.html"><b>'+c['title']+'</b><span>'+c['desc']+'</span></a>'
        grids+='</div></div>'
    txt=home_txt
    txt=refresh(txt,'home','')
    a=txt.index('<div class="catBlock">')
    b=txt.index('<h2 class="catTitle">🗺️')
    txt=txt[:a]+grids+'\n'+txt[b:]
    txt=txt.replace('50 个板块','%d 个板块'%len(FLAT))
    extra='<p><b>第七阶段 · 进阶专题</b>：字符串 <a href="zfunc/index.html">Z函数</a>/<a href="minstr/index.html">最小表示法</a>/<a href="sam/index.html">SAM</a>；数学 <a href="cantor/index.html">康托展开</a>/<a href="expect/index.html">期望</a>/<a href="mobius/index.html">莫反</a>/<a href="lagrange/index.html">插值</a>/<a href="fft/index.html">FFT/NTT</a>；数据结构 <a href="splay/index.html">Splay</a>/<a href="segmerge/index.html">线段树合并</a>/<a href="lichao/index.html">李超树</a>/<a href="cartesian/index.html">笛卡尔树</a>/<a href="odt/index.html">ODT</a>/<a href="scanline/index.html">扫描线</a>；图论 <a href="dsutree/index.html">树上启发式合并</a>/<a href="centroid/index.html">点分治</a>；离线 <a href="cdq/index.html">CDQ分治</a>/<a href="pbin/index.html">整体二分</a>；其他 <a href="trisect/index.html">三分</a>/<a href="meet/index.html">折半搜索</a>。</p>\n'
    if '第七阶段' not in txt:
        txt=txt.replace('<p><b>选修',extra+'<p><b>选修',1)
    (ROOT/'index.html').write_text(txt,encoding='utf-8')
    print('新建 %d 个页面，刷新 %d 个页面，全站共 %d 个板块'%(made,len(FLAT),len(FLAT)))
if __name__=='__main__':
    main()