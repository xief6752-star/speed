#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
本周 SEO 优化 - Core Web Vitals 优化
功能：
1. 添加图片懒加载 (loading="lazy")
2. 优化资源加载顺序
3. 添加关键资源预加载
4. 检测并报告大图片
"""

import os
import re
from bs4 import BeautifulSoup
from pathlib import Path

def analyze_images(soup, filepath):
    """分析图片并返回优化建议"""
    issues = []
    img_tags = soup.find_all('img')

    for img in img_tags:
        src = img.get('src', '')
        # 检查是否缺少 loading 属性
        if not img.get('loading'):
            issues.append(f"  - 图片缺少懒加载: {src}")

        # 检查是否缺少 alt
        if not img.get('alt'):
            issues.append(f"  - 图片缺少 alt: {src}")

        # 检查是否缺少 width/height (防止 CLS)
        if not (img.get('width') and img.get('height')):
            issues.append(f"  - 图片缺少尺寸属性: {src}")

    return issues

def add_lazy_loading(soup):
    """为图片添加懒加载"""
    img_tags = soup.find_all('img')
    modified = 0

    for img in img_tags:
        # 跳过 logo、首屏关键图片
        src = img.get('src', '').lower()
        if any(x in src for x in ['logo', 'icon', 'favicon']):
            continue

        # 添加懒加载
        if not img.get('loading'):
            img['loading'] = 'lazy'
            modified += 1

        # 添加解码提示
        if not img.get('decoding'):
            img['decoding'] = 'async'
            modified += 1

    return modified

def optimize_resource_hints(soup):
    """优化资源提示"""
    head = soup.find('head')
    if not head:
        return 0

    modified = 0

    # 检查是否已有 preconnect
    existing_preconnects = [link.get('href', '') for link in head.find_all('link', rel='preconnect')]

    # 添加常用 CDN 预连接
    cdn_domains = [
        'https://fonts.googleapis.com',
        'https://fonts.gstatic.com',
    ]

    for domain in cdn_domains:
        if domain not in existing_preconnects:
            preconnect = soup.new_tag('link', rel='preconnect', href=domain)
            preconnect['crossorigin'] = ''
            # 插入到 head 开头
            if head.contents:
                head.contents[0].insert_before(preconnect)
                head.contents[0].insert_before(soup.new_string('\n  '))
            modified += 1

    return modified

def add_performance_meta(soup):
    """添加性能相关 meta 标签"""
    head = soup.find('head')
    if not head:
        return 0

    modified = 0

    # 检查是否已有 format-detection
    if not head.find('meta', attrs={'name': 'format-detection'}):
        meta = soup.new_tag('meta', attrs={'name': 'format-detection', 'content': 'telephone=no'})
        if head.contents:
            head.contents[0].insert_before(meta)
            head.contents[0].insert_before(soup.new_string('\n  '))
        modified += 1

    return modified

def process_html_file(filepath):
    """处理单个 HTML 文件"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        soup = BeautifulSoup(content, 'html.parser')

        # 分析问题
        issues = analyze_images(soup, filepath)

        # 执行优化
        lazy_count = add_lazy_loading(soup)
        hint_count = optimize_resource_hints(soup)
        meta_count = add_performance_meta(soup)

        total_changes = lazy_count + hint_count + meta_count

        if total_changes > 0:
            # 保存文件
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(str(soup))

            print(f"✅ {os.path.basename(filepath)}")
            if lazy_count > 0:
                print(f"   - 添加懒加载: {lazy_count} 个")
            if hint_count > 0:
                print(f"   - 添加资源提示: {hint_count} 个")
            if meta_count > 0:
                print(f"   - 添加性能 meta: {meta_count} 个")

            if issues:
                print(f"   ⚠️  发现 {len(issues)} 个待优化项")

        return total_changes > 0, issues

    except Exception as e:
        print(f"❌ {os.path.basename(filepath)}: {e}")
        return False, []

def main():
    print("=" * 60)
    print("本周 SEO 优化 - Core Web Vitals 优化")
    print("=" * 60)
    print()

    html_files = list(Path('.').glob('*.html'))

    if not html_files:
        print("❌ 未找到 HTML 文件")
        return

    modified_count = 0
    all_issues = []

    for filepath in sorted(html_files):
        modified, issues = process_html_file(filepath)
        if modified:
            modified_count += 1
        if issues:
            all_issues.extend([(filepath, issue) for issue in issues])

    print()
    print("=" * 60)
    print(f"✅ 完成！共优化 {modified_count}/{len(html_files)} 个文件")

    if all_issues:
        print()
        print("⚠️  待手动优化项（建议处理）：")
        for filepath, issue in all_issues[:20]:  # 只显示前 20 个
            print(f"{os.path.basename(filepath)}: {issue}")

        if len(all_issues) > 20:
            print(f"... 还有 {len(all_issues) - 20} 个问题")

    print()
    print("优化内容：")
    print("1. ✅ 图片懒加载 (loading='lazy')")
    print("2. ✅ 图片异步解码 (decoding='async')")
    print("3. ✅ CDN 预连接优化")
    print("4. ✅ 格式检测优化")
    print()
    print("下一步：运行 python3 week_seo_faq_schema.py 添加 FAQ Schema")
    print("=" * 60)

if __name__ == '__main__':
    main()
