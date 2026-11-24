#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
本周 SEO 优化 - FAQ Schema 增强
功能：为关键页面添加或增强 FAQ 结构化数据
"""

import os
import json
import re
from bs4 import BeautifulSoup
from pathlib import Path

# 机场推荐页面的常见 FAQ
AIRPORT_FAQ = {
    "mainEntity": [
        {
            "@type": "Question",
            "name": "2026年最稳定的机场推荐是哪些？",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "根据长期测速数据，云图机场、极速云、寰宇云等专线机场表现最稳定。这些机场使用 IEPL/IPLC 专线，晚高峰不限速，适合长期使用。"
            }
        },
        {
            "@type": "Question",
            "name": "机场和 VPN 有什么区别？",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "机场基于 Shadowsocks/V2Ray/Trojan 等协议，更轻量高速；VPN 是虚拟专用网络，流量特征明显。机场更适合科学上网，速度更快且不易被检测。"
            }
        },
        {
            "@type": "Question",
            "name": "如何避免机场跑路？",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "选择运营时间长、口碑好的机场；不要一次性购买过长时间套餐；关注机场 TG 群动态；选择支持月付的机场；准备 2-3 个备用机场。"
            }
        },
        {
            "@type": "Question",
            "name": "专线机场和中转机场哪个好？",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "专线机场（IEPL/IPLC）直连，速度快延迟低，晚高峰稳定，但价格较贵。中转机场通过中转服务器，性价比高，但晚高峰可能拥堵。根据预算和需求选择。"
            }
        }
    ]
}

TUTORIAL_FAQ = {
    "mainEntity": [
        {
            "@type": "Question",
            "name": "Clash 是什么？",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "Clash 是一款开源的代理工具，支持 Shadowsocks、V2Ray、Trojan 等多种协议。通过规则分流，可以智能区分国内外流量，实现高效科学上网。"
            }
        },
        {
            "@type": "Question",
            "name": "如何导入机场订阅链接？",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "复制机场提供的订阅链接，在 Clash 客户端中选择配置-新建配置-从 URL 导入，粘贴订阅链接即可自动获取节点信息。"
            }
        },
        {
            "@type": "Question",
            "name": "订阅链接会泄露吗？",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "订阅链接相当于你的账号凭证，不要分享给他人。如果泄露，他人可以使用你的流量。如已泄露，请立即在机场后台重置订阅链接。"
            }
        }
    ]
}

TOOL_FAQ = {
    "mainEntity": [
        {
            "@type": "Question",
            "name": "为什么要检测 IP 地址？",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "检测 IP 地址可以确认你的真实位置是否被隐藏，以及代理节点是否生效。通过 IP 检测可以验证机场节点的真实性。"
            }
        },
        {
            "@type": "Question",
            "name": "什么是 DNS 泄漏？",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "DNS 泄漏指使用代理时，DNS 请求仍通过本地 ISP 解析，导致访问记录被监控。建议使用支持 DNS 防泄漏的客户端，或手动指定国外 DNS。"
            }
        },
        {
            "@type": "Question",
            "name": "如何测试流媒体解锁？",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "使用流媒体解锁检测工具，测试 Netflix、Disney+、ChatGPT 等服务是否可用。部分机场提供专门的流媒体解锁节点。"
            }
        }
    ]
}

def detect_page_type(filepath, soup):
    """检测页面类型"""
    filename = os.path.basename(filepath).lower()
    title = soup.find('title')
    title_text = title.string.lower() if title and title.string else ''

    if 'tutorial' in filename or '教程' in title_text:
        return 'tutorial'
    elif 'tool' in filename or '工具' in title_text:
        return 'tool'
    elif 'pingce' in filename or 'review' in filename or '评测' in title_text:
        return 'review'
    elif 'index' in filename or '推荐' in title_text or '排名' in title_text:
        return 'home'
    else:
        return 'other'

def has_faq_schema(soup):
    """检查是否已有 FAQ Schema"""
    scripts = soup.find_all('script', type='application/ld+json')
    for script in scripts:
        try:
            data = json.loads(script.string)
            if isinstance(data, dict) and data.get('@type') == 'FAQPage':
                return True
            # 检查是否是数组形式
            if isinstance(data, list):
                for item in data:
                    if isinstance(item, dict) and item.get('@type') == 'FAQPage':
                        return True
        except:
            continue
    return False

def add_faq_schema(soup, page_type):
    """添加 FAQ Schema"""
    head = soup.find('head')
    if not head:
        return False

    # 根据页面类型选择 FAQ
    if page_type in ['home', 'review']:
        faq_data = AIRPORT_FAQ.copy()
    elif page_type == 'tutorial':
        faq_data = TUTORIAL_FAQ.copy()
    elif page_type == 'tool':
        faq_data = TOOL_FAQ.copy()
    else:
        return False

    # 构建完整的 FAQ Schema
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        **faq_data
    }

    # 创建 script 标签
    script_tag = soup.new_tag('script', type='application/ld+json')
    script_tag.string = '\n' + json.dumps(schema, ensure_ascii=False, indent=2) + '\n  '

    # 插入到 head 末尾
    head.append(soup.new_string('\n  '))
    head.append(script_tag)

    return True

def process_html_file(filepath):
    """处理单个 HTML 文件"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        soup = BeautifulSoup(content, 'html.parser')

        # 检测页面类型
        page_type = detect_page_type(filepath, soup)

        # 检查是否已有 FAQ
        if has_faq_schema(soup):
            return False, page_type, 'already_has'

        # 添加 FAQ Schema
        if page_type == 'other':
            return False, page_type, 'skipped'

        success = add_faq_schema(soup, page_type)

        if success:
            # 保存文件
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(str(soup))

            return True, page_type, 'added'

        return False, page_type, 'failed'

    except Exception as e:
        print(f"❌ {os.path.basename(filepath)}: {e}")
        return False, 'error', str(e)

def main():
    print("=" * 60)
    print("本周 SEO 优化 - FAQ Schema 增强")
    print("=" * 60)
    print()

    html_files = list(Path('.').glob('*.html'))

    if not html_files:
        print("❌ 未找到 HTML 文件")
        return

    stats = {
        'added': 0,
        'already_has': 0,
        'skipped': 0,
        'failed': 0
    }

    page_types = {}

    for filepath in sorted(html_files):
        modified, page_type, status = process_html_file(filepath)

        stats[status] = stats.get(status, 0) + 1
        page_types[page_type] = page_types.get(page_type, 0) + 1

        if modified:
            print(f"✅ {os.path.basename(filepath)} - 添加 FAQ ({page_type})")
        elif status == 'already_has':
            print(f"⏭️  {os.path.basename(filepath)} - 已有 FAQ")

    print()
    print("=" * 60)
    print("统计结果：")
    print(f"  新增 FAQ: {stats.get('added', 0)} 个")
    print(f"  已有 FAQ: {stats.get('already_has', 0)} 个")
    print(f"  跳过: {stats.get('skipped', 0)} 个")
    if stats.get('failed', 0) > 0:
        print(f"  失败: {stats['failed']} 个")

    print()
    print("页面类型分布：")
    for ptype, count in page_types.items():
        print(f"  {ptype}: {count} 个")

    print()
    print("✅ FAQ Schema 优化完成！")
    print()
    print("优化效果：")
    print("1. ✅ Google 搜索结果可能显示 FAQ 折叠面板")
    print("2. ✅ 提升页面在搜索结果中的吸引力")
    print("3. ✅ 增加点击率 (CTR)")
    print()
    print("下一步：运行 python3 week_seo_content_freshness.py 检查内容新鲜度")
    print("=" * 60)

if __name__ == '__main__':
    main()
