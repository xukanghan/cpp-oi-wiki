# -*- coding: utf-8 -*-
# 扩容板块内容：body 为块列表，('pre',代码) 由生成器自动转义，其余块为内联 HTML。
PAGES={}
PAGES['trisect']={'title':'三分法','desc':'单峰函数求极值：整数三分与实数三分模板。','kw':'三分 三分法 单峰 极值 凸函数 凹函数 最值 trisect 实数三分 整数三分 P3382',
'body':[
('p','三分法用于求<b>单峰函数</b>（先严格增后严格减，或反之）在区间上的极值点，是 <a href="../binary/index.html">二分</a> 思想的推广：二分要求单调，三分只要求单峰。'),
('h2','基本原理'),
('p','在 [l,r] 内取两个三等分点 m1、m2（m1&lt;m2）。以求<b>最大值</b>为例：若 f(m1)&lt;f(m2)，峰值不可能在 [l,m1) 内，令 l=m1；否则峰值不可能在 (m2,r] 内，令 r=m2。每轮区间缩小为原来的 2/3。'),
('h2','整数三分'),
('pre',r'''int l=1,r=n;
while(l+2<r){
	int m1=l+(r-l)/3,m2=r-(r-l)/3;
	if(f(m1)<f(m2))l=m1;   // 求最大值；求最小值把 < 改成 >
	else r=m2;
}
int ans=f(l);
for(int i = l+1; i <= r; i++)ans=max(ans,f(i));'''),
('tip','最后剩不超过 3 个整数点，直接暴力比较，避免死循环和漏解。'),
('h2','实数三分'),
('pre',r'''double l=lo,r=hi;
for(int i = 1; i <= 100; i++){
	double m1=l+(r-l)/3,m2=r-(r-l)/3;
	if(f(m1)<f(m2))l=m1;
	else r=m2;
}
printf("%.6f\n",(l+r)/2);   // 极值点；极值为 f((l+r)/2)'''),
('tip','固定迭代 100 次比 while(r-l&gt;eps) 更稳：(2/3)^100 已远超 double 精度，且不会因浮点误差死循环。经典模板题：洛谷 P3382。'),
('warn','三分只适用于<b>严格单峰</b>函数。若存在平台（一段相等的最值），f(m1)==f(m2) 时无法判断峰值在哪侧，可能三分出错；此时可改为二分「导数/差分的符号」，或对平台单独处理。'),
('h2','常见应用'),
('ul',['求二次函数、距离和等单峰函数的最值（几何题常见）。','外层枚举 + 内层三分：如「枚举一条边，三分另一维」。','嵌套三分：二维单峰函数求极值，复杂度 O(log²)。']),
]}
PAGES['meet']={'title':'折半搜索','desc':'指数枚举拆两半：meet in the middle 经典套路。','kw':'折半 折半搜索 meet in the middle 双向 世界冰球锦标赛 P4799 子集 枚举 2^40 预算',
'body':[
('p','折半搜索（meet in the middle）：当 n 达到 40 左右、O(2^n) 不可行时，把元素分成两半分别枚举（各 2^20 ≈ 10^6），再<b>合并两半的结果</b>，复杂度降为 O(2^(n/2)·log)。'),
('h2','适用条件'),
('ul',['答案能拆成「前一半的某个状态 + 后一半的某个状态」。','两半合并时能用排序 + 二分 / 双指针 / 哈希表快速统计。','与 <a href="../search-adv/index.html">双向 BFS</a> 的区别：双向 BFS 是同一状态空间从两端搜，折半是把<b>决策集合</b>拆两半。']),
('h2','例题：世界冰球锦标赛（P4799）'),
('p','n≤40 场比赛，每场票价 a[i]，预算 M，求总花费不超过 M 的观赛方案数。直接 2^40 爆炸；折半后各枚举 2^20 种子集和，排序前一半，后一半每个和 s 二分统计前一半中 ≤M-s 的个数。'),
('pre',r'''long long m,a[45],s1[1<<20],s2[1<<20],c1,c2,ans;
int n,h;
void dfs1(int i,long long sum){
	if(i>h){s1[++c1]=sum;return;}
	dfs1(i+1,sum);
	if(sum+a[i]<=m)dfs1(i+1,sum+a[i]);
}
void dfs2(int i,long long sum){
	if(i>n){s2[++c2]=sum;return;}
	dfs2(i+1,sum);
	if(sum+a[i]<=m)dfs2(i+1,sum+a[i]);
}
int main(){
	cin>>n>>m;
	for(int i = 1; i <= n; i++)cin>>a[i];
	h=n/2;
	dfs1(1,0);dfs2(h+1,0);
	sort(s1+1,s1+c1+1);
	for(int i = 1; i <= c2; i++)ans+=upper_bound(s1+1,s1+c1+1,m-s2[i])-s1-1;
	cout<<ans;
	return 0;
}'''),
('tip','枚举时顺手剪枝（sum+a[i]&gt;M 就不选）能大幅减少状态。两半大小尽量均衡：h=n/2。'),
('h2','更多套路'),
('ul',['「恰好凑出某值」：一半存哈希表/map，另一半查补值。','「异或和为 0 的子集数」：两半异或和排序配对。','4 维偏序、超大背包（重量巨大但 n≤40）都是折半的典型场景。']),
]}
PAGES['zfunc']={'title':'Z 函数（exKMP）','desc':'O(n) 求每个后缀与全串的最长公共前缀。','kw':'z函数 z算法 exkmp 扩展kmp zbox 最长公共前缀 lcp 匹配 aaabaab',
'body':[
('p','对长度为 n 的串 s，<b>z[i]</b> 表示 s 与「以 s[i] 开头的后缀」的最长公共前缀（LCP）长度，规定 z[0]=0。国内常称<b>扩展 KMP（exKMP）</b>。例如 z("aaaaa")=[0,4,3,2,1]，z("abacaba")=[0,0,1,0,3,0,1]。'),
('h2','线性算法'),
('p','维护右端点最靠右的匹配段 [l,r]（Z-box，s[l..r] 是 s 的前缀）。算 z[i] 时：若 i≤r，则 s[i..r]=s[i-l..r-l]，可先继承 z[i-l]（不超过 r-i+1），再暴力扩展；若 i&gt;r 直接暴力。每次暴力扩展都会推动 r 右移，总复杂度 O(n)。'),
('pre',r'''int z[N];
void zfunc(string s){
	int n=s.size();
	z[0]=0;
	for(int i = 1, l = 0, r = 0; i < n; i++){
		if(i<=r&&z[i-l]<r-i+1)z[i]=z[i-l];
		else{
			z[i]=max(0,r-i+1);
			while(i+z[i]<n&&s[z[i]]==s[i+z[i]])z[i]++;
		}
		if(i+z[i]-1>r)l=i,r=i+z[i]-1;
	}
}'''),
('tip','下标从 0 开始（string 惯例）。与 <a href="../string/index.html">KMP</a> 的 next 数组区别：next[i] 是「前缀 s[0..i] 的最长相等真前后缀」，z[i] 是「后缀与整个串的 LCP」，两者可互相转化。'),
('h2','应用：字符串匹配'),
('p','构造 t = 模式串 + ''#'' + 文本串（''#'' 为未出现字符），对 t 求 z 函数：凡 z[i] ≥ 模式串长度的位置 i，就是一次匹配。与 KMP 等效，但思路更直白。'),
('pre',r'''string t=pat+"#"+text;
zfunc(t);
int m=pat.size();
for(int i = m+1; i < (int)t.size(); i++)if(z[i]>=m)cout<<i-m-1<<"\n";   // 匹配起点(0起)'''),
('ul',['求每个后缀与全串的 LCP：字典序比较、循环串问题。','配合 <a href="../sa/index.html">后缀数组</a> / 二分做子串周期判定。','「最长公共前缀」类询问的离线处理。']),
]}
PAGES['minstr']={'title':'最小表示法','desc':'O(n) 求循环同构串中字典序最小的起点。','kw':'最小表示法 最大表示法 循环同构 循环串 字典序 双指针 项链',
'body':[
('p','把串首尾相接旋转得到的所有串互为<b>循环同构</b>。最小表示法在 O(n) 时间内找出字典序最小的那个旋转的起始位置（最大表示法同理）。'),
('h2','双指针算法'),
('p','两个候选起点 i=0、j=1，比较长度 k：若 s[i+k]==s[j+k] 则 k++；若 s[i+k]&gt;s[j+k]，则 i 到 i+k 这些起点都不可能是答案（可证明都被 j 开头的对应位置压制），直接 i+=k+1；反之 j+=k+1。每次跳过 k+1 个位置，总复杂度 O(n)。'),
('pre',r'''int minRep(string s){
	int n=s.size(),i=0,j=1,k=0;
	while(i<n&&j<n&&k<n){
		int t=s[(i+k)%n]-s[(j+k)%n];
		if(t==0)k++;
		else{
			if(t>0)i+=k+1;   // 求最大表示法改成 i+=k+1 与 j+=k+1 互换
			else j+=k+1;
			if(i==j)j++;
			k=0;
		}
	}
	return min(i,j);   // 最小循环表示的起始下标(0起)
}'''),
('tip','求<b>最大表示法</b>：把 t&gt;0 时跳 i 改成跳 j（即比较符号反过来）。返回 min(i,j) 是因为其中一个指针已越过 n，另一个才是答案。'),
('h2','应用'),
('ul',['判断两串是否循环同构：各求最小表示起点，从起点开始逐位比较（或直接比较最小表示串）。','项链/手环计数问题的去重基础。','把循环串问题转成线性串：从最小表示起点展开成长度 2n 的串。']),
]}
PAGES['sam']={'title':'后缀自动机 SAM','desc':'所有子串的压缩 DFA：endpos、后缀链接与线性构造。','kw':'后缀自动机 sam endpos 后缀链接 link 本质不同子串 出现次数 转移 克隆 parent树',
'body':[
('p','后缀自动机（SAM）是接受串 s 所有后缀的<b>最小 DFA</b>，也等价于把 s 的<b>所有子串</b>压缩存储：从初始状态出发的每条路径对应一个子串。n 长度的串，SAM 至多 2n-1 个状态、3n-4 条转移，构造 O(n)（字符集常数）。'),
('h2','核心概念'),
('ul',['<b>endpos(t)</b>：子串 t 在 s 中所有结束位置的集合。endpos 相同的子串归为一个等价类，即一个状态。','<b>len[v]</b>：状态 v 中最长子串的长度；该状态的子串长度是连续区间 (len[link[v]], len[v]]。','<b>link[v]</b>（后缀链接）：指向「endpos 真包含 endpos[v] 的最短者」，作用类似 <a href="../acam/index.html">AC 自动机</a> 的 fail。所有 link 构成 <b>parent 树</b>，树上父节点 endpos 是子节点 endpos 的超集。']),
('h2','线性构造（增量法）'),
('p','每次在末尾加一个字符 c：新建 cur，len[cur]=len[last]+1；沿 last 的后缀链接走，把没有 c 转移的状态连向 cur；遇到已有转移 q 时，若 len[q]==len[p]+1 则 link[cur]=q，否则<b>克隆</b> q 得到 cl（复制转移与 link，len[cl]=len[p]+1），把 q 与 cur 的 link 都指向 cl。'),
('pre',r'''int len[N*2],lnk[N*2],ch[N*2][26],tot=1,last=1;
void extend(int c){
	int cur=++tot;len[cur]=len[last]+1;
	int p=last;
	while(p&&!ch[p][c])ch[p][c]=cur,p=lnk[p];
	if(!p)lnk[cur]=1;
	else{
		int q=ch[p][c];
		if(len[q]==len[p]+1)lnk[cur]=q;
		else{
			int cl=++tot;len[cl]=len[p]+1;
			memcpy(ch[cl],ch[q],sizeof ch[q]);
			lnk[cl]=lnk[q];
			while(p&&ch[p][c]==q)ch[p][c]=cl,p=lnk[p];
			lnk[q]=lnk[cur]=cl;
		}
	}
	last=cur;
}
// 建机：for(char c:s)extend(c-'a');'''),
('warn','数组开 <b>2 倍</b>（状态数 ≤2n）。克隆节点 cl 不是新前缀，统计出现次数时 cnt 初值为 0，只有每次 extend 的 cur 记 cnt=1。'),
('h2','本质不同子串数'),
('p','每个状态贡献 len[v]-len[link[v]] 个不同子串：'),
('pre',r'''long long ans=0;
for(int i = 2; i <= tot; i++)ans+=len[i]-len[lnk[i]];'''),
('h2','子串出现次数'),
('p','在 parent 树上把 cnt 从深到浅累加即可（按 len 计数排序代替建树）：'),
('pre',r'''for(int i = 1; i <= tot; i++)b[len[i]]++;
for(int i = 1; i <= tot; i++)b[i]+=b[i-1];
for(int i = tot; i >= 1; i--)ord[b[len[i]]--]=i;
for(int i = tot; i >= 2; i--)cnt[lnk[ord[i]]]+=cnt[ord[i]];'''),
('tip','查询模式串 t 出现次数：从根沿转移走 t，走不到答案 0，否则到达状态的 cnt 即答案。多串广义 SAM、第 k 小子串等进阶见 OI Wiki。'),
]}
PAGES['cantor']={'title':'康托展开','desc':'排列与排名的双向映射：全排列哈希。','kw':'康托展开 逆康托展开 排列 排名 哈希 全排列 阶乘 八数码 判重',
'body':[
('p','康托展开把 1~n 的排列映射为它在<b>全排列字典序中的排名</b>（0 起或 1 起），逆康托展开则由排名还原排列。常用于排列判重（如八数码）与「第 k 个排列」问题。'),
('h2','公式'),
('p','设排列为 a[1..n]，排名 X = Σ a[i] 后面比 a[i] 小的个数 × (n-i)!。直观理解：逐位确定「这一位比它小的、还没用过的数」各贡献一个阶乘块。'),
('h2','展开（O(n²) 版）'),
('pre',r'''long long fac[25];   // fac[0]=1，预处理阶乘
long long cantor(int n,int a[]){
	long long res=0;
	for(int i = 1; i <= n; i++){
		int c=0;
		for(int j = i+1; j <= n; j++)if(a[j]<a[i])c++;
		res+=c*fac[n-i];
	}
	return res+1;   // 排名从 1 开始
}'''),
('tip','n 大时「统计后面比 a[i] 小的个数」用<a href="../ds/index.html">树状数组</a>从右往左扫，优化到 O(n log n)。n≤20 时 long long 才装得下 n!。'),
('h2','逆展开'),
('pre',r'''void decantor(int n,long long x,int a[]){
	x--;   // 转成 0 起排名
	bool vis[25]={false};
	for(int i = 1; i <= n; i++){
		long long t=x/fac[n-i];
		x%=fac[n-i];
		int c=0;
		for(int j = 1; j <= n; j++){
			if(vis[j])continue;
			if(c==t){a[i]=j;vis[j]=true;break;}
			c++;
		}
	}
}'''),
('h2','应用'),
('ul',['<a href="../search-adv/index.html">八数码</a>：9! = 362880 个状态，康托展开当数组下标判重，比 map 快得多。','求「下一个排列」的第 k 个、排列的字典序排名。','配合 <code class="inl">next_permutation</code> 验证正确性。']),
]}
PAGES['expect']={'title':'概率与期望','desc':'期望的线性性、几何分布与期望 DP 倒推套路。','kw':'概率 期望 期望dp 线性性 几何分布 全期望 方差 绿豆蛙 归宿 倒推 拓扑',
'body':[
('p','期望 E(X)=Σ x·P(X=x)，是随机变量按概率加权的平均值。竞赛中最强大的工具是<b>期望的线性性</b>：E(X+Y)=E(X)+E(Y)，<b>不要求独立</b>。'),
('h2','常用结论'),
('ul',['线性性：把复杂量拆成若干指示变量之和，分别求期望再相加（如「逆序对期望个数」= Σ 每对逆序的概率）。','几何分布：每次成功概率 p，首次成功的期望次数 E=1/p。','独立时 E(XY)=E(X)E(Y)；一般不成立。','全期望公式：E(Y)=Σ P(分支i)·E(Y|分支i)。']),
('h2','期望 DP：倒推'),
('p','经典套路：<b>概率顺推、期望倒推</b>。设 f[u] 为「从 u 走到终点的期望代价」，边界 f[终点]=0，按反拓扑序（或记忆化搜索）转移。例：绿豆蛙的归宿（P4316），DAG 上等概率随机选出边，求 1 到 n 的期望路径长：f[u] = Σ (f[v]+w(u,v)) / outdeg(u)。'),
('pre',r'''// 先拓扑排序得到 topo[1..n]，再倒序递推
double f[N];
for(int i = n; i >= 1; i--){
	int u=topo[i];
	if(!out[u])continue;   // 终点 f=0
	for(auto e : g[u])f[u]+=(f[e.first]+e.second)/out[u];
}
cout<<fixed<<setprecision(2)<<f[1];'''),
('h2','设未知数列方程'),
('p','状态可能「走回头路」时不能直接递推，设期望为未知数解方程。例：每次 p 概率前进 1 步、1-p 概率原地不动，走到下一格的期望步数 E 满足 E = 1 + (1-p)·E，解得 E=1/p（几何分布）。环形/无向图上的期望游走同理：列出方程组后<a href="../gauss/index.html">高斯消元</a>。'),
('warn','期望 DP 的转移方向必须无后效性：倒推时「未来」已确定。若状态图有环，只能列方程消元或利用对称性化简。'),
('tip','方差 D(X)=E(X²)-E(X)²；求「平方和的期望」时常把 (Σa)² 展开成两两乘积再用线性性。'),
]}
PAGES['mobius']={'title':'莫比乌斯反演','desc':'μ 函数、线性筛与 gcd 求和的经典反演。','kw':'莫比乌斯 反演 mu  Mobius 积性函数 线性筛 数论分块 gcd 互质 容斥 狄利克雷',
'body':[
('p','莫比乌斯函数 μ(n)：n=1 时为 1；n 含平方因子时为 0；n 是 k 个不同素数之积时为 (-1)^k。核心恒等式：<b>Σ_{d|n} μ(d) = [n==1]</b>，它把「互质条件」变成可交换求和顺序的和式：[gcd(i,j)==1] = Σ_{d|gcd(i,j)} μ(d)。'),
('h2','线性筛 μ'),
('pre',r'''int mu[N],pri[N],cnt;
bool vis[N];
void sieve(int n){
	mu[1]=1;
	for(int i = 2; i <= n; i++){
		if(!vis[i])pri[++cnt]=i,mu[i]=-1;
		for(int j = 1; j <= cnt&&1ll*i*pri[j]<=n; j++){
			int t=i*pri[j];
			vis[t]=1;
			if(i%pri[j]==0){mu[t]=0;break;}
			mu[t]=-mu[i];
		}
	}
}'''),
('h2','反演公式'),
('p','两种常用形式：<br>约数和形式：f(n)=Σ_{d|n} g(d) ⇔ g(n)=Σ_{d|n} μ(n/d)·f(d)。<br>倍数和形式：f(n)=Σ_{n|d} g(d) ⇔ g(n)=Σ_{n|d} μ(d/n)·f(d)。竞赛里更常用的是直接代入恒等式推式子，不必硬套公式。'),
('h2','经典：统计 gcd 恰为 k 的数对'),
('p','求 Σ_{i≤n}Σ_{j≤m}[gcd(i,j)==k]：先令 n''=n/k、m''=m/k，则答案 = Σ_{d≤min(n'',m'')} μ(d)·⌊n''/d⌋·⌊m''/d⌋。⌊n''/d⌋ 与 ⌊m''/d⌋ 都只有 O(√n) 种取值，用<b>数论分块</b> + μ 前缀和，单次询问 O(√n)。'),
('pre',r'''long long solve(int n,int m,int k){
	n/=k;m/=k;
	if(n>m)swap(n,m);
	long long ans=0;
	for(int l = 1, r; l <= n; l=r+1){
		r=min(n/(n/l),m/(m/l));
		ans+=(smu[r]-smu[l-1])*1ll*(n/l)*(m/l);   // smu 为 μ 前缀和
	}
	return ans;
}'''),
('tip','「gcd 恰为 k」的区间版（P2522）再套一层<a href="../prefix/index.html">容斥</a>：ans(b,d)-ans(a-1,d)-ans(b,c-1)+ans(a-1,c-1)。前置：<a href="../math/index.html">线性筛</a>、数论分块（整除分块）。'),
('warn','推导时注意交换求和次序后内层的范围；μ 前缀和可能为负，全程 long long。'),
]}
PAGES['lagrange']={'title':'拉格朗日插值','desc':'n 个点确定 n-1 次多项式：O(n²) 与连续点 O(n) 求值。','kw':'拉格朗日 插值 lagrange 多项式 点值 自然数幂和 连续 前后缀积 阶乘逆元 P4781',
'body':[
('p','n 个横坐标互不相同的点唯一确定一个次数 &lt;n 的多项式。拉格朗日插值公式直接给出该多项式在 k 处的取值：<b>f(k) = Σ y[i]·Π_{j≠i} (k-x[j])/(x[i]-x[j])</b>，朴素实现 O(n²)（模意义下除法用逆元）。'),
('h2','一般版 O(n²)（P4781 模板）'),
('pre',r'''const int mod=998244353;
long long qpow(long long a,long long b){
	long long r=1;
	for(;b;b>>=1,a=a*a%mod)if(b&1)r=r*a%mod;
	return r;
}
long long lagrange(int n,long long x[],long long y[],long long k){
	long long ans=0;
	for(int i = 1; i <= n; i++){
		long long a=1,b=1;
		for(int j = 1; j <= n; j++){
			if(i==j)continue;
			a=a*((k-x[j])%mod+mod)%mod;
			b=b*((x[i]-x[j])%mod+mod)%mod;
		}
		ans=(ans+y[i]%mod*a%mod*qpow(b,mod-2))%mod;
	}
	return ans;
}'''),
('tip','先分别算分子分母、最后一次性求逆元，瓶颈就不在快速幂上。减法取模记得 +mod 防负。'),
('h2','横坐标连续时 O(n)'),
('p','若已知 f(1..n)，求 f(k)：分母 Π_{j≠i}(i-j) = (i-1)!·(n-i)!·(-1)^(n-i)，分子是 (k-j) 的<b>前后缀积</b>，预处理阶乘逆元后每项 O(1)。'),
('pre',r'''// pre[i]=Π_{j<=i}(k-j)，suf[i]=Π_{j>=i}(k-j)，ifac 为阶乘逆元
long long lagrange(int n,long long y[],long long k){
	pre[0]=1;suf[n+1]=1;
	for(int i = 1; i <= n; i++)pre[i]=pre[i-1]*((k-i)%mod+mod)%mod;
	for(int i = n; i >= 1; i--)suf[i]=suf[i+1]*((k-i)%mod+mod)%mod;
	long long ans=0;
	for(int i = 1; i <= n; i++){
		long long t=y[i]*pre[i-1]%mod*suf[i+1]%mod*ifac[i-1]%mod*ifac[n-i]%mod;
		if((n-i)&1)t=(mod-t)%mod;
		ans=(ans+t)%mod;
	}
	return ans;
}'''),
('h2','应用：自然数幂和'),
('p','S(k)=Σ_{i=1}^{n} i^k 是关于 n 的 <b>k+1 次多项式</b>。暴力算出前 k+2 个点值，再插值求 n 处取值，O(k log k)（预处理幂）+ O(k)，n 可以大到 10^9。这是「猜次数 + 插值」套路的代表。'),
('warn','点值必须来自<b>同一个</b>次数 &lt;n 的多项式；次数猜小了插出来是错的。k 恰好等于某个 x[i] 时直接返回 y[i]，避免分子为 0 的讨论。'),
]}
PAGES['fft']={'title':'FFT 与 NTT','desc':'多项式乘法 O(n log n)：单位根、蝴蝶变换与 NTT 模板。','kw':'fft ntt 快速傅里叶 数论变换 多项式 乘法 卷积 单位根 原根 998244353 蝴蝶变换 生成函数',
'body':[
('p','多项式乘法（卷积）朴素 O(n²)。FFT 把多项式在 n 个<b>单位根</b>处求值（系数表示 → 点值表示，O(n log n)），点值直接相乘，再插值回系数表示。NTT 是模意义下的 FFT：用模数的<b>原根</b>代替复数单位根，全程整数无精度误差。'),
('h2','核心事实'),
('ul',['n 次多项式由 n+1 个不同点值唯一确定（范德蒙行列式非零）。','分治：按奇偶下标拆分，利用单位根折半性质，T(n)=2T(n/2)+O(n)。','迭代实现先做<b>蝴蝶变换</b>（位逆序置换 rev），再自底向上合并。','998244353 = 119×2^23+1，原根 g=3，支持长度 ≤2^23 的 NTT；g 的逆元为 332748118。']),
('h2','NTT 模板'),
('pre',r'''const int mod=998244353,G=3,GI=332748118;
int rev[N];
long long qpow(long long a,long long b){
	long long r=1;
	for(;b;b>>=1,a=a*a%mod)if(b&1)r=r*a%mod;
	return r;
}
void ntt(long long a[],int n,int op){
	for(int i = 0; i < n; i++)if(i<rev[i])swap(a[i],a[rev[i]]);
	for(int len = 2; len <= n; len <<= 1){
		long long g1=qpow(op==1?G:GI,(mod-1)/len);
		for(int i = 0; i < n; i += len){
			long long w=1;
			for(int j = 0; j < len/2; j++){
				long long u=a[i+j],v=w*a[i+j+len/2]%mod;
				a[i+j]=(u+v)%mod;
				a[i+j+len/2]=(u-v+mod)%mod;
				w=w*g1%mod;
			}
		}
	}
	if(op==-1){
		long long inv=qpow(n,mod-2);
		for(int i = 0; i < n; i++)a[i]=a[i]*inv%mod;
	}
}
void mul(long long a[],long long b[],int n,int m){
	int lim=1,L=0;
	while(lim<n+m-1)lim<<=1,L++;
	for(int i = 0; i < lim; i++)rev[i]=(rev[i>>1]>>1)|((i&1)<<(L-1));
	ntt(a,lim,1);ntt(b,lim,1);
	for(int i = 0; i < lim; i++)a[i]=a[i]*b[i]%mod;
	ntt(a,lim,-1);   // 结果在 a[0..n+m-2]
}'''),
('warn','长度必须补到 2 的幂且 ≥ n+m-1；逆变换要除以 n。数组开 4 倍（N 为系数上限的 4 倍 2 幂）。蝴蝶变换的 rev 依赖当前长度 L，每次 mul 都要重算。'),
('h2','FFT 与任意模数'),
('p','系数是浮点或模数不友好时用 FFT：<code class="inl">complex&lt;double&gt;</code> 替换整数运算，单位根用 <code class="inl">cos(2π/len)+i·sin(2π/len)</code>，逆变换除 n 后四舍五入。任意模数卷积可用三模 NTT + CRT 或拆系数 FFT（MTT）。'),
('h2','应用'),
('ul',['大数乘法（P1919）：把每位当系数卷积，最后处理进位。','生成函数计数：方案数的卷积合并，配合<a href="../comb/index.html">组合计数</a>。','带通配符字符串匹配、加速递推（分治 NTT）。']),
]}
PAGES['splay']={'title':'Splay 伸展树','desc':'旋转+伸展的均摊平衡树：区间翻转利器。','kw':'splay 伸展树 旋转 双旋 均摊 区间翻转 文艺平衡树 P3391 lct 平衡树',
'body':[
('p','Splay 不维护严格平衡，而是每次访问后把该节点<b>伸展到根</b>：经常访问的节点靠近根，均摊 O(log n)。它天然支持<b>区间操作</b>（按下标定位后打标记），这是 <a href="../treap/index.html">Treap</a> 不擅长的。'),
('h2','旋转与伸展'),
('p','rot 是普通平衡树旋转；splay 采用<b>双旋</b>：与父亲同向（一字形）先转父亲，反向（之字形）先转自己。只写单旋会被链状数据卡成 O(n)。'),
('pre',r'''int ch[N][2],fa[N],sz[N],val[N],cnt[N],tot,root;
void up(int x){sz[x]=sz[ch[x][0]]+sz[ch[x][1]]+cnt[x];}
int dir(int x){return ch[fa[x]][1]==x;}
void rot(int x){
	int y=fa[x],z=fa[y],k=dir(x);
	ch[y][k]=ch[x][k^1];fa[ch[x][k^1]]=y;
	ch[x][k^1]=y;fa[y]=x;fa[x]=z;
	if(z)ch[z][ch[z][1]==y]=x;
	up(y);up(x);
}
void splay(int x,int goal){
	while(fa[x]!=goal){
		int y=fa[x],z=fa[y];
		if(z!=goal)rot(dir(x)==dir(y)?y:x);   // 双旋
		rot(x);
	}
	if(!goal)root=x;
}'''),
('h2','插入与查第 k 小'),
('pre',r'''void insert(int v){
	if(!root){root=++tot;val[tot]=v;cnt[tot]=sz[tot]=1;return;}
	int x=root,f=0;
	while(true){
		if(val[x]==v){cnt[x]++;up(x);if(f)up(f);splay(x,0);return;}
		f=x;x=ch[x][v>val[x]];
		if(!x){
			x=++tot;val[x]=v;cnt[x]=sz[x]=1;fa[x]=f;
			ch[f][v>val[f]]=x;up(f);splay(x,0);return;
		}
	}
}
int kth(int k){
	int x=root;
	while(true){
		if(k<=sz[ch[x][0]])x=ch[x][0];
		else{
			k-=sz[ch[x][0]]+cnt[x];
			if(k<=0){splay(x,0);return val[x];}
			x=ch[x][1];
		}
	}
}'''),
('warn','每个对外操作结束都要 splay，否则均摊复杂度不成立；查前驱/后继后也要把目标转到根。'),
('h2','区间翻转（文艺平衡树 P3391）'),
('p','把序列建成 Splay（中序即原序列）。翻转 [l,r]：把第 l-1 个节点伸展到根、第 r+1 个伸展到根的儿子，则 [l,r] 恰好是「根的右儿子的左子树」，给它打翻转标记（交换左右儿子 + 下传标记）即可。需要两个哨兵节点占住第 0 和第 n+1 位。'),
('tip','Splay 是 <b>LCT（动态树）</b>的基础组件；常数比 Treap 大，纯有序数对操作常用 Treap/FHQ，区间操作才用 Splay。'),
]}
PAGES['segmerge']={'title':'线段树合并','desc':'权值线段树自底向上合并：子树统计利器。','kw':'线段树合并 分裂 merge 权值线段树 雨天的尾巴 P4556 树上差分 动态开点 空间回收',
'body':[
('p','对每棵<b>动态开点</b>的权值线段树，合并 merge(u,v)：一方为空直接返回另一方；否则递归合并左右儿子、上传信息。若初始共 n 个点（每棵树插入 O(log V) 个节点），全部合并的总复杂度 O(n log V)——每次递归都「消耗」一个重合节点。'),
('h2','合并模板'),
('pre',r'''int merge(int u,int v,int l,int r){
	if(!u||!v)return u|v;
	if(l==r){
		// 叶子：按题意合并，如 cnt[u]+=cnt[v] 或取最优
		return u;
	}
	int m=(l+r)>>1;
	ch[u][0]=merge(ch[u][0],ch[v][0],l,m);
	ch[u][1]=merge(ch[u][1],ch[v][1],m+1,r);
	up(u);
	return u;
}'''),
('tip','合并会「吃掉」v 的节点，若之后还要用 v（如可持久化场景）必须新建节点而不是复用。空间紧张时可把废弃节点编号回收进栈复用。'),
('h2','例题：雨天的尾巴（P4556）'),
('p','树上每条路径 (u,v) 发放一种救济粮，问每个点最多的粮是哪一种。套路：<b>树上差分</b>（在 u、v 处 +1，lca 与 fa[lca] 处 -1，见 <a href="../lca/index.html">LCA</a>）+ 每点一棵权值线段树 + 自底向上合并，线段树维护「区间内出现次数最多的值」，合并完 u 的子树即得 u 的答案。'),
('h2','更多应用'),
('ul',['子树内颜色种类 / 第 k 小：每点建树，DFS 回溯时合并儿子。','与 <a href="../dsutree/index.html">树上启发式合并</a> 互为替代：合并更通用（可在线可持久化），dsu on tree 更省空间。','线段树分裂：按排名把前 k 个拆出去，配合合并可做「线段树版平衡树」。']),
]}
PAGES['lichao']={'title':'李超线段树','desc':'维护一次函数最值：标记永久化与中点下传。','kw':'李超线段树 一次函数 直线 线段 最值 标记永久化 斜率优化 segment P4097 凸壳',
'body':[
('p','李超线段树维护一族一次函数 f(x)=kx+b，支持：插入一条直线（或限定定义域的线段）、查询 x=k 处所有函数的最大值。每个节点存一条「在本区间中点处最优」的直线作为<b>永久化标记</b>，不下传。'),
('h2','插入：中点比较'),
('p','新线 g 与节点标记 t[p] 比较：若 g 在中点更优则交换两者；此后 g 只可能在「左端点更优」或「右端点更优」的一侧胜出，向那一侧递归即可，另一侧被现标记完全压制。每层至多递归一个儿子，插入直线 O(log n)。'),
('pre',r'''struct Line{double k,b;}t[N*4];   // 初始 {0,-1e18}
double f(Line l,int x){return l.k*x+l.b;}
void insert(int p,int l,int r,Line g){
	int m=(l+r)>>1;
	if(f(g,m)>f(t[p],m))swap(t[p],g);
	if(l==r)return;
	if(f(g,l)>f(t[p],l))insert(p*2,l,m,g);
	if(f(g,r)>f(t[p],r))insert(p*2+1,m+1,r,g);
}
double query(int p,int l,int r,int x){
	if(l==r)return f(t[p],x);
	int m=(l+r)>>1;
	double res=f(t[p],x);
	if(x<=m)return max(res,query(p*2,l,m,x));
	return max(res,query(p*2+1,m+1,r,x));
}'''),
('tip','查询取「x 到根路径上所有标记」的最大值——标记永久化，无需 pushdown。若题目要输出<b>编号</b>且同值取小编号（P4097），把比较函数改成 (值,编号) 的二元比较。'),
('h2','插入线段（限定定义域）'),
('p','线段只覆盖 [ql,qr]：像普通线段树一样定位到 O(log n) 个完整区间，每个区间内调用上面的直线插入，总复杂度 O(log² n)。竖直线段 x0==x1 特判成 f(x)=max(y0,y1) 的常数函数。'),
('h2','应用'),
('ul',['在线维护「斜率优化」DP：转移形如 f[i]=max(k[j]·x[i]+b[j]) 时直接插线查点。','动态凸壳 / 半平面交的替代写法。','与 <a href="../dp-opt/index.html">DP 优化</a> 中的斜率优化对照：单调时用单调队列，任意顺序用李超树。']),
]}
PAGES['cartesian']={'title':'笛卡尔树','desc':'中序=原序列、堆性质的二叉树：单调栈 O(n) 建树。','kw':'笛卡尔树 cartesian 单调栈 建树 rmq lca treap 最大矩形 小根堆',
'body':[
('p','序列 a[1..n] 的笛卡尔树是一棵二叉树：<b>中序遍历</b>恰为原序列，且满足<b>堆性质</b>（小根：父节点 ≤ 子节点）。它同时编码了序列的顺序与大小关系，可以 O(n) 用单调栈建出。'),
('h2','单调栈建树'),
('p','栈维护当前「最右链」（从根一路走右儿子的链）。新元素 i 入栈时弹出所有比它大的栈顶：最后弹出的成为 i 的左儿子，i 接到剩余栈顶的右儿子。'),
('pre',r'''int stk[N],top,ls[N],rs[N];
void build(int n,int a[]){
	top=0;
	for(int i = 1; i <= n; i++){
		int k=top;
		while(k&&a[stk[k]]>a[i])k--;   // 小根；大根改 <
		if(k)rs[stk[k]]=i;
		if(k<top)ls[i]=stk[k+1];
		stk[++k]=i;top=k;
	}
	// 根为 stk[1]
}'''),
('h2','性质与应用'),
('ul',['<b>RMQ ↔ LCA</b>：区间 [l,r] 的最小值位置 = 笛卡尔树上 l、r 的 LCA。配合 O(1) LCA 可得 O(n)-O(1) RMQ。','<a href="../treap/index.html">Treap</a> 本质是「优先级随机」的笛卡尔树；笛卡尔树形态由 (下标,值) 唯一确定。','最大子矩形（P4147）：以每个元素为最小值向两侧扩展的范围，恰是笛卡尔树上该节点的子树区间，树形 DP 一遍求解。','区间最小值分治（如「最大子段和的分治做法」）的显式结构。']),
('tip','建树时比较用 &gt; 还是 ≥ 决定相等元素谁当祖先，按题目要求选定并保持一致。'),
]}
PAGES['odt']={'title':'珂朵莉树 ODT','desc':'set 维护连续段：区间赋值下的暴力美学。','kw':'珂朵莉树 odt 老司机树 set 区间赋值 推平 split 连续段 随机数据 CF896C',
'body':[
('p','珂朵莉树（ODT）用 set 维护若干「值相同的连续段」[l,r,v]。核心是<b>区间赋值（推平）</b>：把一整段合并成一段。在<b>数据随机且含大量赋值</b>时，段数期望是 O(log) 级别，各种暴力操作都飞快。'),
('h2','split 与 assign'),
('pre',r'''struct Node{
	int l,r;
	mutable long long v;
	bool operator<(const Node&o)const{return l<o.l;}
};
set<Node>s;
auto split(int pos){
	auto it=s.lower_bound({pos,0,0});
	if(it!=s.end()&&it->l==pos)return it;
	it--;
	int l=it->l,r=it->r;long long v=it->v;
	s.erase(it);
	s.insert({l,pos-1,v});
	return s.insert({pos,r,v}).first;
}
void assign(int l,int r,long long v){
	auto itr=split(r+1),itl=split(l);   // 必须先右后左！
	s.erase(itl,itr);
	s.insert({l,r,v});
}
void add(int l,int r,long long v){
	auto itr=split(r+1),itl=split(l);
	for(auto it = itl; it != itr; ++it)it->v+=v;
}'''),
('warn','split(r+1) 必须在 split(l) <b>之前</b>：先分裂左边可能使右边迭代器失效。mutable 让 set 元素里的 v 可直接修改（不改排序键 l）。'),
('h2','区间第 k 小 / 幂和'),
('p','把 [l,r] 涉及的段取出来 (值,长度) 排序，按长度累加即可定位第 k 小；求 Σv^x 则每段快速幂乘长度。都是「段数不多时的暴力」。'),
('h2','适用与风险'),
('ul',['必须有区间赋值操作，且数据随机（如 CF896C）：赋值不断把段数压下去。','没有赋值、或可构造数据（如交替赋值构造大量段）时退化为 O(nm)，<b>会被卡</b>。','正解该写线段树就写线段树，ODT 是随机数据下的骗分/简化利器。']),
]}
PAGES['scanline']={'title':'扫描线','desc':'矩形面积并/周长并：事件排序+覆盖线段树。','kw':'扫描线 矩形 面积并 周长并 覆盖 cnt len P5490  Atlantis 离散化 事件',
'body':[
('p','扫描线把二维问题降成一维序列问题：一条竖线从左往右扫，遇到矩形左边就「区间 +1」、遇到右边就「区间 -1」，相邻事件之间用「当前被覆盖的 y 总长度 × x 间距」累加面积。'),
('h2','矩形面积并（P5490 模板）'),
('p','每个矩形拆成两条事件边 (x, y1, y2, ±1)，按 x 排序；y 离散化后建线段树，节点维护 cnt（完整覆盖次数）与 len（实际覆盖长度）。<b>标记不下传</b>：加减成对出现，cnt 归零时 len 由儿子拼回。'),
('pre',r'''struct Seg{double x,l,r;int k;}e[N*2];
double ys[N*2],len[N*8];
int cnt[N*8];
bool cmp(Seg a,Seg b){return a.x<b.x;}
void up(int p,int l,int r){
	if(cnt[p])len[p]=ys[r+1]-ys[l];
	else if(l==r)len[p]=0;
	else len[p]=len[p*2]+len[p*2+1];
}
void upd(int p,int l,int r,int ql,int qr,int k){
	if(ql<=l&&r<=qr){cnt[p]+=k;up(p,l,r);return;}
	int m=(l+r)>>1;
	if(ql<=m)upd(p*2,l,m,ql,qr,k);
	if(qr>m)upd(p*2+1,m+1,r,ql,qr,k);
	up(p,l,r);
}
int main(){
	int n;cin>>n;
	for(int i = 1; i <= n; i++){
		double x1,y1,x2,y2;cin>>x1>>y1>>x2>>y2;
		e[2*i-1]={x1,y1,y2,1};e[2*i]={x2,y1,y2,-1};
		ys[2*i-1]=y1;ys[2*i]=y2;
	}
	int c=2*n;
	sort(e+1,e+c+1,cmp);
	sort(ys+1,ys+c+1);
	int m=unique(ys+1,ys+c+1)-ys-1;
	double ans=0;
	for(int i = 1; i < c; i++){
		int l=lower_bound(ys+1,ys+m+1,e[i].l)-ys;
		int r=lower_bound(ys+1,ys+m+1,e[i].r)-ys-1;
		upd(1,1,m-1,l,r,e[i].k);
		ans+=len[1]*(e[i+1].x-e[i].x);
	}
	printf("%.2f\n",ans);
	return 0;
}'''),
('tip','线段树叶子 i 代表基本区间 [ys[i], ys[i+1]]，所以右端点要 <b>-1</b>（r=lower_bound(y2)-1），建树范围 1..m-1。这是扫描线最易错的一步。'),
('h2','矩形周长并'),
('p','同样扫竖边，线段树额外维护「覆盖段数 num」：每次事件后周长累加 |len 变化量|；横向边贡献 = num×2×x 间距。左右儿子拼接时若左儿子右端与右儿子左端相连则段数 -1。'),
('ul',['离线二维数点：按 x 扫描 + <a href="../ds/index.html">树状数组</a>维护 y。','矩形面积交、窗口重叠统计等「事件 + 数据结构」套路。']),
]}
PAGES['dsutree']={'title':'树上启发式合并','desc':'dsu on tree：轻儿子重算、重儿子保留的子树统计。','kw':'树上启发式合并 dsu on tree 重儿子 轻儿子 子树颜色 保留 清空 静态链分治 U41492',
'body':[
('p','树上启发式合并（dsu on tree）解决<b>离线子树统计</b>：如「每个点的子树里有多少种颜色」。核心思想与并查集启发式合并一致——<b>小的并入大的，大的只算一次</b>。复杂度 O(n log n)，空间 O(n)，比树套树好写得多。'),
('h2','流程'),
('ul',['预处理子树大小与<b>重儿子</b>（同<a href="../hld/index.html">树链剖分</a>定义）。','先递归所有轻儿子，算完答案后<b>清除</b>它们的贡献。','再递归重儿子，<b>保留</b>贡献。','把 u 自己与所有轻子树的贡献加回来，得到 u 的答案。','若 u 是父亲的轻儿子，最后清除整棵 u 子树的贡献。']),
('p','每个点被重复统计的次数 = 它到根路径上的轻边数 + 1 ≤ O(log n)，故总复杂度 O(n log n)。'),
('h2','模板：子树颜色数'),
('pre',r'''vector<int>g[N];
int col[N],sz[N],son[N],cnt[N],ans[N],now,skip;
void dfs1(int u,int f){
	sz[u]=1;
	for(int v : g[u]){
		if(v==f)continue;
		dfs1(v,u);
		sz[u]+=sz[v];
		if(sz[v]>sz[son[u]])son[u]=v;
	}
}
void change(int u,int f,int d){
	cnt[col[u]]+=d;
	if(d>0&&cnt[col[u]]==1)now++;
	if(d<0&&cnt[col[u]]==0)now--;
	for(int v : g[u])if(v!=f&&v!=skip)change(v,u,d);
}
void dfs2(int u,int f,bool keep){
	for(int v : g[u])if(v!=f&&v!=son[u])dfs2(v,u,false);
	if(son[u])dfs2(son[u],u,true);
	skip=son[u];
	change(u,f,1);   // 加入 u 与所有轻子树（重子树已在桶里）
	ans[u]=now;
	skip=0;
	if(!keep)change(u,f,-1);
}
// 调用：dfs1(1,0);dfs2(1,0,false);'''),
('tip','change 用全局 skip 跳过重子树，避免「加入轻贡献」时重复统计重儿子。now 维护当前桶内颜色种数，加/删时 O(1) 更新。'),
('h2','适用与对比'),
('ul',['问「子树内」的统计且可离线：颜色种数、出现次数最多的颜色、深度计数等。','与 <a href="../segmerge/index.html">线段树合并</a> 二选一：dsu on tree 空间 O(n) 但只能离线；合并更通用。','维护的信息要支持 O(1) 或低代价的「加一个点/删一个点」。']),
]}
PAGES['centroid']={'title':'点分治','desc':'找重心分治统计树上路径：O(n log n)。','kw':'点分治 重心 树上路径 距离 容斥 tree P4178 P3806 点分树 动态点分治',
'body':[
('p','点分治统计树上<b>路径</b>信息：取当前连通块的<b>重心</b>（删掉它后最大子块最小的点），统计所有「经过重心的路径」，然后删掉重心、对各子块递归。重心保证递归深度 O(log n)，每层总共 O(n) 个点。'),
('h2','找重心'),
('pre',r'''vector<pair<int,int>>g[N];
int sz[N],mx[N],root,all;
bool del[N];
void getroot(int u,int f){
	sz[u]=1;mx[u]=0;
	for(auto e : g[u]){
		int v=e.first;
		if(v==f||del[v])continue;
		getroot(v,u);
		sz[u]+=sz[v];
		mx[u]=max(mx[u],sz[v]);
	}
	mx[u]=max(mx[u],all-sz[u]);
	if(mx[u]<mx[root])root=u;
}'''),
('h2','统计经过重心的路径（容斥）'),
('p','例：Tree（P4178）统计距离 ≤K 的点对数。收集重心 u 到各点的距离排序，双指针数「和 ≤K 的对数」；但<b>同一子树内</b>的两点路径不经过 u，会被误算——对每棵子树用同样方法再算一遍并<b>减掉</b>（容斥）。'),
('pre',r'''int d[N],dc,K;
void getdist(int u,int f,int dis){
	d[++dc]=dis;
	for(auto e : g[u]){
		int v=e.first;
		if(v==f||del[v])continue;
		getdist(v,u,dis+e.second);
	}
}
long long calc(int u,int w0){
	dc=0;getdist(u,0,w0);
	sort(d+1,d+dc+1);
	long long res=0;
	int l=1,r=dc;
	while(l<r){
		if(d[l]+d[r]<=K){res+=r-l;l++;}
		else r--;
	}
	return res;
}
long long ans;
void solve(int u){
	del[u]=true;
	ans+=calc(u,0);
	for(auto e : g[u]){
		int v=e.first;
		if(del[v])continue;
		ans-=calc(v,e.second);   // 容斥：去掉同子树的假路径
		getsize(v,u);            // 重新算子块大小
		all=sz[v];root=0;mx[0]=1e9;
		getroot(v,0);
		solve(root);
	}
}
// 入口：getsize(1,0);all=n;root=0;mx[0]=1e9;getroot(1,0);solve(root);'''),
('warn','递归前必须<b>重新求子块大小</b>（getsize）：旧的 sz 是上一层 DFS 的值，直接用会导致重心找错、复杂度退化。mx[0] 初始化为极大值作为比较基准。'),
('h2','多询问与动态版'),
('ul',['P3806（多次询问距离 k 是否存在）：把询问离线，calc 时用桶记录已扫子树的距离，逐询问判断。','<b>点分树（动态点分治）</b>：把每层重心连边构成新树，深度 O(log n)，配合数据结构支持带修改的路径统计（如 P6329 震波）。','边分治、<a href="../dsutree/index.html">树上启发式合并</a> 是不同分工：路径问题用点分治，子树问题用 dsu on tree。']),
]}
PAGES['cdq']={'title':'CDQ 分治','desc':'离线处理点对贡献：三维偏序标准套路。','kw':'cdq 分治 三维偏序 P3810 陌上花开 点对 离线 降维 树状数组 动态逆序对',
'body':[
('p','CDQ 分治（陈丹琦分治）是一种离线思想：solve(l,r) 先递归左右两半，再<b>集中处理「左半对右半的贡献」</b>。它把动态问题转成静态、把高维偏序逐维消掉，因提出者陈丹琦得名。'),
('h2','框架'),
('ul',['solve(l,mid)、solve(mid+1,r) 递归解决内部贡献。','设计算法统计「i 在左半、j 在右半」的跨半贡献——通常先排序消掉一维，再用数据结构处理剩下的一维。','与归并排序求<a href="../sort/index.html">逆序对</a>的关系：那就是最简单的 CDQ。']),
('h2','三维偏序（P3810 陌上花开）'),
('p','n 个元素 (a,b,c)，对每个元素求「三维都 ≤ 它」的元素个数。第一维全局排序；CDQ 内第二维排序 + 双指针；第三维用<a href="../ds/index.html">树状数组</a>。注意<b>完全相同的元素先去重计权</b>，否则互相统计会漏。'),
('pre',r'''struct P{int a,b,c,w,ans;}t[N],p[N];
int bit[N],K;
bool cmpa(P x,P y){
	if(x.a!=y.a)return x.a<y.a;
	if(x.b!=y.b)return x.b<y.b;
	return x.c<y.c;
}
bool cmpb(P x,P y){return x.b!=y.b?x.b<y.b:x.c<y.c;}
void add(int x,int v){for(;x<=K;x+=x&-x)bit[x]+=v;}
int sum(int x){int s=0;for(;x;x-=x&-x)s+=bit[x];return s;}
void cdq(int l,int r){
	if(l==r)return;
	int m=(l+r)>>1;
	cdq(l,m);cdq(m+1,r);
	sort(p+l,p+m+1,cmpb);sort(p+m+1,p+r+1,cmpb);
	int i=l,j=m+1;
	for(;j<=r;j++){
		while(i<=m&&p[i].b<=p[j].b){add(p[i].c,p[i].w);i++;}
		p[j].ans+=sum(p[j].c);
	}
	for(int k = l; k < i; k++)add(p[k].c,-p[k].w);   // 撤销，不能 memset
}
int main(){
	int n;cin>>n>>K;
	for(int i = 1; i <= n; i++){cin>>t[i].a>>t[i].b>>t[i].c;t[i].w=1;}
	sort(t+1,t+n+1,cmpa);
	int c=0;
	for(int i = 1; i <= n; i++){
		if(c&&t[i].a==p[c].a&&t[i].b==p[c].b&&t[i].c==p[c].c)p[c].w++;
		else p[++c]=t[i];
	}
	cdq(1,c);
	static int f[N];
	for(int i = 1; i <= c; i++)f[p[i].ans+p[i].w-1]+=p[i].w;
	for(int i = 0; i < n; i++)cout<<f[i]<<"\n";
	return 0;
}'''),
('tip','复杂度 O(n log² n)。树状数组用完要<b>逐点撤销</b>而不是清空，否则复杂度爆炸。跨半贡献只算「左→右」，所以递归顺序不能乱。'),
('h2','更多应用'),
('ul',['动态逆序对（P3157）：时间、位置、值三维偏序。','1D/1D 动态规划优化：f[i] 的转移来自 j&lt;i，CDQ 先算左半再贡献右半。','对比 <a href="../pbin/index.html">整体二分</a>：CDQ 按「位置/时间」分治，整体二分按「答案值域」分治。']),
]}
PAGES['pbin']={'title':'整体二分','desc':'把所有询问一起二分：离线第 k 小。','kw':'整体二分 并行二分 第k小 区间第k小 P3834 P2617 离线 值域 分治 树状数组',
'body':[
('p','整体二分把<b>所有询问一起二分答案</b>：solve(值域[l,r], 操作序列[L,R]) 中取 mid，用数据结构判断每个询问的答案落在左半还是右半值域，把操作/询问分成两份递归。适合「多次二分答案」且修改贡献<b>独立可加</b>的离线问题。'),
('h2','适用条件'),
('ul',['答案可二分（有单调判定性）。','修改对判定的贡献互相独立、可加可减（撤销）。','允许离线。典型：静态/带修区间第 k 小。']),
('h2','静态区间第 k 小（P3834，对比主席树）'),
('p','把「插入一个数」和「询问」按时间排成操作序列。值域二分 mid：插入值 ≤mid 的位置在树状数组 +1；询问查区间和 s，若 s≥k 答案在左半，否则 k-=s 进右半。递归到 l==r 即答案。'),
('pre',r'''struct Op{int op,l,r,k,id;}q[N*2],q1[N*2],q2[N*2];
int b[N],cnt,ans[N],bit[N];
void add(int x,int v){for(;x<=cnt;x+=x&-x)bit[x]+=v;}
int sum(int x){int s=0;for(;x;x-=x&-x)s+=bit[x];return s;}
void solve(int vl,int vr,int ql,int qr){
	if(ql>qr)return;
	if(vl==vr){
		for(int i = ql; i <= qr; i++)if(q[i].op==2)ans[q[i].id]=b[vl];
		return;
	}
	int m=(vl+vr)>>1,c1=0,c2=0;
	for(int i = ql; i <= qr; i++){
		if(q[i].op==1){   // 插入：l 存离散化后的值
			if(q[i].l<=m){add(q[i].l,1);q1[++c1]=q[i];}
			else q2[++c2]=q[i];
		}else{            // 询问：[l,r] 第 k 小
			int s=sum(q[i].r)-sum(q[i].l-1);
			if(s>=q[i].k)q1[++c1]=q[i];
			else{q[i].k-=s;q2[++c2]=q[i];}
		}
	}
	for(int i = ql; i <= qr; i++)if(q[i].op==1&&q[i].l<=m)add(q[i].l,-1);
	for(int i = 1; i <= c1; i++)q[ql+i-1]=q1[i];
	for(int i = 1; i <= c2; i++)q[ql+c1+i-1]=q2[i];
	solve(vl,m,ql,ql+c1-1);
	solve(m+1,vr,ql+c1,qr);
}
// 主流程：离散化(b[])，n 个插入 + m 个询问存入 q，solve(1,cnt,1,n+m)'''),
('tip','复杂度 O((n+q) log n log V)。进入右半的询问要 <b>k-=s</b>（左半已有 s 个更小的数）。树状数组同样要撤销而不是清空。'),
('h2','带修与其他应用'),
('ul',['带修区间第 k 小（P2617）：把「修改」拆成删旧值+插新值两个操作，其余不变。','「第 k 大」「区间内 ≤x 的个数」等满足可加性的判定都能套。','与 <a href="../persistent/index.html">主席树</a> 对比：主席树在线、空间 O(n log n)；整体二分离线、空间 O(n)，常数小更好写。']),
]}