# -*- coding: utf-8 -*-
# 全站搜索构建脚本：提取各板块正文生成索引，注入到所有页面的顶栏搜索框。
# 新增或修改板块后重新运行：python build_search.py
import re,json,html,pathlib
ROOT=pathlib.Path(__file__).resolve().parent
def plain(s):
    s=re.sub(r'<button[^>]*>[\s\S]*?</button>','',s)
    s=re.sub(r'<div class="pn">[\s\S]*?</div>','',s)
    s=re.sub(r'<div id="toc">[\s\S]*?</div>','',s)
    s=re.sub(r'<[^>]+>',' ',s)
    s=html.unescape(s)
    return re.sub(r'\s+',' ',s).strip()
def build_index():
    data=[]
    for p in sorted(ROOT.glob('*/index.html')):
        txt=p.read_text(encoding='utf-8')
        m=re.search(r'<article>([\s\S]*?)</article>',txt)
        if not m:continue
        art=m.group(1)
        tm=re.search(r'<h1[^>]*>([\s\S]*?)</h1>',art)
        title=plain(tm.group(1)) if tm else p.parent.name
        parts=re.split(r'<h2[^>]*>([\s\S]*?)</h2>',art)
        secs=[]
        intro=plain(parts[0])
        if intro:secs.append({'h':'','x':intro})
        for i in range(1,len(parts),2):
            h=plain(parts[i]);x=plain(parts[i+1])
            if h or x:secs.append({'h':h,'x':x})
        data.append({'u':p.parent.name+'/index.html','t':title,'s':secs})
    return data
CSS_START='/* ===== 全站搜索样式 ===== */'
CSS_END='/* ===== 全站搜索样式结束 ===== */'
CSS=CSS_START+'''
#gsw{position:relative;margin-left:auto}
#gs{width:230px;padding:7px 14px;border:2px solid #dbeafe;border-radius:10px;font-size:13px;outline:none;font-family:inherit;background:#f8fafc}
#gs:focus{border-color:#3b82f6;background:#fff}
#gsr{display:none;position:absolute;top:46px;right:0;width:430px;max-height:70vh;overflow-y:auto;background:#fff;border:1px solid #e5e9f0;border-radius:12px;box-shadow:0 8px 30px rgba(30,60,120,.18);padding:6px;z-index:60}
#gsr a{display:block;padding:8px 12px;border-radius:8px;color:#2c3e50}
#gsr a:hover,#gsr a.sel{background:#eef2ff;text-decoration:none}
#gsr b{color:#1d4ed8;font-size:14px}
#gsr .sec{color:#64748b;font-size:12px;margin-left:6px}
#gsr .snip{display:block;color:#64748b;font-size:12px;line-height:1.6;margin-top:2px;word-break:break-all}
#gsr mark,article mark,main mark{background:#fde68a;color:#92400e;border-radius:3px;padding:0 2px}
#gsr .empty{padding:14px;text-align:center;color:#94a3b8;font-size:13px}
@media(max-width:860px){#gs{width:120px}#gsr{position:fixed;top:60px;left:8px;right:8px;width:auto;max-height:60vh}}
'''+CSS_END
HDR_START='<!-- ===== 全站搜索框 ===== -->'
HDR_END='<!-- ===== 全站搜索框结束 ===== -->'
HEADER=HDR_START+'<div id="gsw"><input id="gs" placeholder="🔍 全站搜索 (Ctrl+K)" autocomplete="off"><div id="gsr"></div></div>'+HDR_END
JS_START='/* ===== 全站搜索开始 ===== */'
JS_END='/* ===== 全站搜索结束 ===== */'
JS_BODY='''
(function(){
var box=document.getElementById('gs'),panel=document.getElementById('gsr');
if(!box||!panel)return;
var sel=-1,items=[];
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
function escRe(s){return s.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&');}
function mark(s,ts){
var re=new RegExp('('+ts.map(escRe).join('|')+')','gi');
return esc(s).replace(re,'<mark>$1</mark>');
}
function snip(x,ts){
var lx=x.toLowerCase(),pos=-1;
for(var i = 0; i < ts.length; i++){var p=lx.indexOf(ts[i]);if(p>=0&&(pos<0||p<pos))pos=p;}
if(pos<0)pos=0;
var st=Math.max(0,pos-28);
var s=(st>0?'…':'')+x.slice(st,st+110)+(st+110<x.length?'…':'');
return mark(s,ts);
}
function go(){
var q=box.value.trim().toLowerCase();
sel=-1;items=[];
if(!q){panel.style.display='none';panel.innerHTML='';return;}
var ts=q.split(/\\s+/),res=[],cnt={};
GDATA.forEach(function(p){
var tl=p.t.toLowerCase();
p.s.forEach(function(sec,i){
var hl=sec.h.toLowerCase(),xl=sec.x.toLowerCase(),ok=true,score=0;
ts.forEach(function(t){
var inT=tl.indexOf(t)>=0,inH=hl.indexOf(t)>=0,c=xl.split(t).length-1;
if(!inT&&!inH&&!c)ok=false;
if(inT)score+=20;
if(inH)score+=8;
score+=Math.min(c,6);
});
if(ok)res.push({p:p,i:i,sec:sec,score:score});
});
});
res.sort(function(a,b){return b.score-a.score;});
var out='',used=0;
res.forEach(function(r){
if(used>=12)return;
var u=r.p.u;
if((cnt[u]||0)>=2)return;
cnt[u]=(cnt[u]||0)+1;used++;
var href=GROOT+'/'+u+'?q='+encodeURIComponent(q)+(r.i>0?'#s'+(r.i-1):'');
out+='<a href="'+href+'"><b>'+esc(r.p.t)+'</b>'+(r.sec.h?'<span class="sec">› '+esc(r.sec.h)+'</span>':'')+'<span class="snip">'+snip(r.sec.x,ts)+'</span></a>';
});
panel.innerHTML=out||'<div class="empty">没有找到「'+esc(q)+'」相关内容，换个关键词试试～</div>';
panel.style.display='block';
items=panel.querySelectorAll('a');
}
box.oninput=go;
box.onfocus=function(){if(box.value.trim())go();};
box.onkeydown=function(e){
if(e.key==='Escape'){panel.style.display='none';box.blur();return;}
if(!items.length||panel.style.display==='none')return;
if(e.key==='ArrowDown'||e.key==='ArrowUp'){
e.preventDefault();
sel+=e.key==='ArrowDown'?1:-1;
if(sel<0)sel=items.length-1;
if(sel>=items.length)sel=0;
for(var i = 0; i < items.length; i++)items[i].className=i===sel?'sel':'';
items[sel].scrollIntoView({block:'nearest'});
}else if(e.key==='Enter'){
location.href=items[sel>=0?sel:0].href;
}
};
document.addEventListener('click',function(e){
var n=e.target;
while(n&&n.id!=='gsw')n=n.parentNode;
if(!n)panel.style.display='none';
});
document.addEventListener('keydown',function(e){
var ae=document.activeElement;
if((e.ctrlKey&&(e.key==='k'||e.key==='K'))||(e.key==='/'&&ae!==box&&ae.tagName!=='INPUT'&&ae.tagName!=='TEXTAREA')){e.preventDefault();box.focus();box.select();}
});
var m=location.search.match(/[?&]q=([^&]*)/);
if(m){
var qs=decodeURIComponent(m[1].replace(/\\+/g,' ')).trim().toLowerCase();
var ts=qs.split(/\\s+/).filter(function(t){return t;});
if(ts.length){
var art=document.querySelector('article')||document.querySelector('main');
if(art){
var re=new RegExp('('+ts.map(escRe).join('|')+')','gi'),test=new RegExp(ts.map(escRe).join('|'),'i');
var wk=document.createTreeWalker(art,NodeFilter.SHOW_TEXT,null),nodes=[];
while(wk.nextNode())nodes.push(wk.currentNode);
nodes.forEach(function(n){
var pn=n.parentNode?n.parentNode.nodeName:'';
if(pn==='BUTTON'||pn==='SCRIPT'||pn==='STYLE'||pn==='MARK')return;
if(!test.test(n.nodeValue))return;
var sp=document.createElement('span');
sp.innerHTML=esc(n.nodeValue).replace(re,'<mark>$1</mark>');
n.parentNode.replaceChild(sp,n);
});
}
}
}
})();
'''
def inject(txt,js):
    if CSS_START in txt:
        txt=re.sub(re.escape(CSS_START)+r'[\s\S]*?'+re.escape(CSS_END),lambda m:CSS,txt)
    else:
        txt=txt.replace('@media(max-width:860px){',CSS+'\n@media(max-width:860px){',1)
    if HDR_START in txt:
        txt=re.sub(re.escape(HDR_START)+r'[\s\S]*?'+re.escape(HDR_END),lambda m:HEADER,txt)
    else:
        txt=txt.replace('</header>',HEADER+'</header>',1)
    if JS_START in txt:
        txt=re.sub(re.escape(JS_START)+r'[\s\S]*?'+re.escape(JS_END),lambda m:js,txt)
    else:
        idx=txt.rfind('</script>')
        txt=txt[:idx]+js+'\n'+txt[idx:]
    return txt
def main():
    data=build_index()
    jd=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    pages=[ROOT/'index.html']+sorted(ROOT.glob('*/index.html'))
    for p in pages:
        groot='.' if p.parent==ROOT else '..'
        js=JS_START+"\nvar GROOT='"+groot+"';\nvar GDATA="+jd+";\n"+JS_BODY+JS_END
        txt=p.read_text(encoding='utf-8')
        p.write_text(inject(txt,js),encoding='utf-8')
    print('已注入 %d 个页面，索引 %d 个板块，索引体积 %.1f KB'%(len(pages),len(data),len(jd.encode('utf-8'))/1024))
if __name__=='__main__':
    main()