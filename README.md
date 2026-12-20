# C++ OI Wiki

仿 [OI Wiki](https://oi-wiki.org) 的 **C++ 算法竞赛知识库**，面向 CSP-J/S · NOIP · GESP。纯静态多页站点：首页 + 12 个板块，每个板块一个独立 `index.html`，**无任何外部依赖，双击即可离线浏览**。

## 目录结构

```
.
├── index.html        首页（搜索 + 学习路线 + 板块卡片）
├── basic/            竞赛基础与模板（快读 / 数据类型 / 复杂度 / 常见坑）
├── stl/              STL 标准库（vector / string / map / set / 堆 / sort）
├── sort/             排序（冒泡 / 归并 / 快排 / 计数 / 逆序对）
├── binary/           二分查找与二分答案
├── greedy/           贪心（区间调度 / 区间合并 / 哈夫曼）
├── dfs/              DFS 与回溯（全排列 / N 皇后 / 迷宫）
├── bfs/              BFS 广搜（最短路 / 多源）
├── dp/               动态规划（三角形 / 背包 / LIS / LCS / 区间）
├── ds/               数据结构（单调栈 / 单调队列 / 并查集 / 树状数组 / 线段树）
├── graph/            图论（存图 / Dijkstra / Floyd / Kruskal / 拓扑）
├── math/             数学（gcd / 筛法 / 快速幂 / 组合数 / 逆元）
└── string/           字符串（KMP / 哈希）
```

## 特性

- 每页：讲解 + 复杂度对照 + 例题 + 可一键复制的 C++ 代码（语法高亮）
- 左侧板块目录、本页目录、上一页 / 下一页（按学习路线排序）
- 首页关键词搜索（中文 / 英文均可）
- 响应式布局，手机可看

## 本地使用

直接双击根目录 `index.html`，或任意板块的 `index.html`，无需服务器、无需联网。

## 部署到 GitHub Pages

1. 打开仓库 **Settings → Pages**
2. Build and deployment 选 **Deploy from a branch**
3. Branch 选 `main`、目录选 `/ (root)`，点 **Save**
4. 约 1 分钟后访问 `https://<用户名>.github.io/cpp-oi-wiki/`

## 说明

个人学习整理，代码风格为竞赛常用写法（万能头 + 快读 + 紧凑格式）。例题思路对应洛谷公开题目。
