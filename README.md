# 生煎.cn

生煎配方资料销售页 + 做法笔记（静态站），部署在 GitHub Pages，构建由 GitHub Actions 完成。

## 目录

```
build.py            构建脚本：Markdown -> HTML，并生成首页、文章索引、sitemap.xml
content/articles/   文章源文件（Markdown + front matter）
templates/          页面模板（base / index / article / articles）
static/             样式与图标
articles/           构建产物：文章页（自动生成，不要手改）
index.html          构建产物：销售页（自动生成，内容在 templates/index.html）
wenzhang.html       构建产物：文章索引
CNAME               自定义域名：xn--dux74f.cn（生煎.cn 的 punycode）
```

## 写一篇新文章

1. 在 `content/articles/` 新建 Markdown 文件，命名用 `YYYY-MM-DD-slug.md`（不要有空格）。
2. 文件头写 front matter：

```
---
title: 标题
date: 2026-12-28
description: 120 字以内的摘要，会用于列表和搜索结果
keywords: 关键词1,关键词2
---
```

3. 正文用 Markdown 写，二级标题 `##` 作为小节。
4. 本地构建预览：`pip install -r requirements.txt` 后运行 `python build.py`，再打开 `index.html`。
5. 提交并推送：

```
git add .
git commit -m "新增文章：标题"
git push origin main
```

推送后 Actions 会自动构建并部署，几分钟内线上生效。

## 修改销售页

销售页正文在 `templates/index.html`，改完后重新构建、推送。成交链接在 `templates/base.html`、`templates/index.html`、`templates/article.html` 中统一为
`https://www.kufaka.com/item/vxhf27`，更换商品时全局替换这一处。

## 域名

- 仓库根目录 `CNAME` 固定为 `xn--dux74f.cn`。
- DNS 需要配置：`A` 记录指向 GitHub Pages 的四个 IP（185.199.108.153 / 185.199.109.153 / 185.199.110.153 / 185.199.111.153），`www` 用 `CNAME` 指向 `mfujun2025.github.io`。
- 仓库 Settings → Pages 中 Custom domain 填 `生煎.cn`（会自动转成 punycode），勾选 Enforce HTTPS。
