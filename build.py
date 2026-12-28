# -*- coding: utf-8 -*-
"""生煎.cn 静态站构建脚本：文章 Markdown -> HTML，并生成首页、文章索引、sitemap。"""
import os
import re
import datetime
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://xn--dux74f.cn'
BUY = 'https://www.kufaka.com/item/vxhf27'
CONTENT_DIR = os.path.join(ROOT, 'content', 'articles')
TPL_DIR = os.path.join(ROOT, 'templates')
ART_DIR = os.path.join(ROOT, 'articles')


def read(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()


def render(tpl_name, ctx):
    html = read(os.path.join(TPL_DIR, tpl_name))
    for key, value in ctx.items():
        html = html.replace('{{' + key + '}}', str(value))
    return html


def parse_article(path):
    raw = read(path)
    meta = {}
    body = raw
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n', raw, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ':' in line:
                k, v = line.split(':', 1)
                meta[k.strip()] = v.strip()
        body = raw[m.end():]
    slug = os.path.splitext(os.path.basename(path))[0]
    meta['slug'] = slug
    meta['url'] = SITE + '/articles/' + slug + '.html'
    meta['body'] = markdown.markdown(body, extensions=['extra'])
    return meta


def main():
    arts = [parse_article(os.path.join(CONTENT_DIR, f))
            for f in os.listdir(CONTENT_DIR) if f.endswith('.md')]
    arts.sort(key=lambda a: a.get('date', ''), reverse=True)

    os.makedirs(ART_DIR, exist_ok=True)
    for a in arts:
        others = [x for x in arts if x['slug'] != a['slug']][:2]
        related = ''.join(
            '<li><a href="/articles/' + x['slug'] + '.html">' + x['title'] + '</a></li>'
            for x in others)
        content = render('article.html', {
            'TITLE': a['title'],
            'DESCRIPTION': a.get('description', ''),
            'DATE': a.get('date', ''),
            'BODY': a['body'],
            'RELATED': related,
        })
        page = render('base.html', {
            'TITLE': a['title'] + ' - 生煎.cn',
            'DESCRIPTION': a.get('description', ''),
            'CANONICAL': a['url'],
            'OGTYPE': 'article',
            'BUY': BUY,
            'CONTENT': content,
        })
        with open(os.path.join(ART_DIR, a['slug'] + '.html'), 'w', encoding='utf-8') as f:
            f.write(page)

    # 文章索引
    cards = ''.join(
        '<article class="post-card"><h3><a href="/articles/' + a['slug'] + '.html">' + a['title'] + '</a></h3>'
        '<p class="post-date">' + a.get('date', '') + '</p>'
        '<p>' + a.get('description', '') + '</p></article>'
        for a in arts)
    list_page = render('articles.html', {'CARDS': cards})
    with open(os.path.join(ROOT, 'wenzhang.html'), 'w', encoding='utf-8') as f:
        f.write(render('base.html', {
            'TITLE': '生煎做法笔记 - 生煎.cn',
            'DESCRIPTION': '生煎包的面皮、馅料、脆底与摆摊经营笔记，持续更新。',
            'CANONICAL': SITE + '/wenzhang.html',
            'OGTYPE': 'website',
            'BUY': BUY,
            'CONTENT': list_page,
        }))

    # 首页最新文章
    latest = arts[:3]
    home_posts = ''.join(
        '<a class="home-post" href="/articles/' + a['slug'] + '.html">'
        '<strong>' + a['title'] + '</strong><span>' + a.get('description', '') + '</span></a>'
        for a in latest)
    index = render('index.html', {'HOME_POSTS': home_posts})
    with open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(render('base.html', {
            'TITLE': '生煎包配方资料包｜30 套生煎、灌汤生煎与锅贴教程 - 生煎.cn',
            'DESCRIPTION': '30 条生煎、灌汤生煎、拇指生煎与锅贴网盘资料，去重后 24 套独立教程，按品类归档，附提取码，手机电脑都能存。',
            'CANONICAL': SITE + '/',
            'OGTYPE': 'website',
            'BUY': BUY,
            'CONTENT': index,
        }))

    # sitemap
    today = datetime.date.today().isoformat()
    urls = [(SITE + '/', today, '1.0'),
            (SITE + '/wenzhang.html', today, '0.8')]
    urls += [(a['url'], a.get('date', today), '0.7') for a in arts]
    body = ''.join(
        '  <url><loc>' + u + '</loc><lastmod>' + d + '</lastmod><priority>' + p + '</priority></url>\n'
        for u, d, p in urls)
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               + body + '</urlset>\n')
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write(sitemap)

    print('build ok:', len(arts), 'articles')


if __name__ == '__main__':
    main()
