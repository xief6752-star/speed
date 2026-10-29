#!/usr/bin/env python3
"""
添加新页面到 sitemap.xml
"""
import xml.etree.ElementTree as ET
from datetime import datetime

# 新页面列表
NEW_PAGES = [
    {
        'url': 'https://jichangspeed.com/chatgpt-jichang-2026.html',
        'lastmod': '2026-10-29',
        'changefreq': 'weekly',
        'priority': '0.9'
    },
    {
        'url': 'https://jichangspeed.com/wanhifeng-jichang-2026.html',
        'lastmod': '2026-10-29',
        'changefreq': 'weekly',
        'priority': '0.9'
    },
    {
        'url': 'https://jichangspeed.com/netflix-jichang-2026.html',
        'lastmod': '2026-10-29',
        'changefreq': 'weekly',
        'priority': '0.9'
    }
]

def add_new_pages_to_sitemap():
    """添加新页面到 sitemap.xml"""

    # 解析现有 sitemap
    tree = ET.parse('sitemap.xml')
    root = tree.getroot()

    # 命名空间
    ns = {'ns0': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    ET.register_namespace('', 'http://www.sitemaps.org/schemas/sitemap/0.9')

    # 获取现有 URL列表
    existing_urls = {url.find('ns0:loc', ns).text for url in root.findall('ns0:url', ns)}

    added_count = 0

    for page in NEW_PAGES:
        if page['url'] in existing_urls:
            print(f"⏭️  跳过 {page['url']} (已存在)")
            continue

        # 创建新的 <url> 元素
        url_elem = ET.SubElement(root, '{http://www.sitemaps.org/schemas/sitemap/0.9}url')

        loc = ET.SubElement(url_elem, '{http://www.sitemaps.org/schemas/sitemap/0.9}loc')
        loc.text = page['url']

        lastmod = ET.SubElement(url_elem, '{http://www.sitemaps.org/schemas/sitemap/0.9}lastmod')
        lastmod.text = page['lastmod']

        changefreq = ET.SubElement(url_elem, '{http://www.sitemaps.org/schemas/sitemap/0.9}changefreq')
        changefreq.text = page['changefreq']

        priority = ET.SubElement(url_elem, '{http://www.sitemaps.org/schemas/sitemap/0.9}priority')
        priority.text = page['priority']

        print(f"✅ 添加 {page['url']}")
        added_count += 1

    # 保存
    tree.write('sitemap.xml', encoding='UTF-8', xml_declaration=True)

    print(f"\n🎉 Sitemap 更新完成!")
    print(f"📊 新增 {added_count} 个页面")

    # 统计总数
    tree = ET.parse('sitemap.xml')
    root = tree.getroot()
    total_urls = len(root.findall('ns0:url', ns))
    print(f"📄 Sitemap 总共 {total_urls} 个页面")

if __name__ == '__main__':
    print("🚀 添加新页面到 Sitemap\n")
    add_new_pages_to_sitemap()
