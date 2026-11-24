#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
本周 SEO 优化 - 内容新鲜度检测
功能：
1. 检测页面最后修改时间
2. 识别过期内容（如 2025 年的机场推荐）
3. 检测失效链接
4. 生成更新优先级列表
"""

import os
import re
from datetime import datetime, timedelta
from bs4 import BeautifulSoup
from pathlib import Path
import subprocess

def get_file_last_modified(filepath):
    """获取文件最后修改时间"""
    try:
        result = subprocess.run(
            ['git', 'log', '-1', '--format=%ci', str(filepath)],
            capture_output=True,
            text=True,
            cwd=os.path.dirname(filepath) or '.'
        )
        if result.returncode == 0 and result.stdout.strip():
            return datetime.strptime(result.stdout.strip()[:10], '%Y-%m-%d')
    except:
        pass

    # 回退到文件系统时间
    return datetime.fromtimestamp(os.path.getmtime(filepath))

def check_outdated_content(soup, filepath):
    """检查过期内容"""
    issues = []
    content = str(soup)

    # 检查年份
    current_year = datetime.now().year
    old_years = [str(current_year - i) for i in range(1, 4)]

    for year in old_years:
        # 查找标题或重要文本中的旧年份
        title = soup.find('title')
        if title and year in title.string:
            issues.append(f"标题包含旧年份: {year}")

        h1 = soup.find('h1')
        if h1 and year in h1.get_text():
            issues.append(f"H1 包含旧年份: {year}")

    # 检查"最新"、"最新推荐"等时效性词汇
    time_sensitive_words = ['最新', '2025', '今年', '本月']
    for word in time_sensitive_words:
        if word in content:
            last_modified = get_file_last_modified(filepath)
            days_old = (datetime.now() - last_modified).days
            if days_old > 90:  # 超过 90 天未更新
                issues.append(f"包含时效性词汇 '{word}' 但 {days_old} 天未更新")
                break

    return issues

def check_internal_links(soup, all_html_files):
    """检查内部链接有效性"""
    broken_links = []
    links = soup.find_all('a', href=True)

    for link in links:
        href = link['href']
        # 只检查内部链接
        if href.startswith('http') or href.startswith('#') or href.startswith('mailto:'):
            continue

        # 移除查询参数和锚点
        clean_href = href.split('?')[0].split('#')[0]

        if clean_href and clean_href not in all_html_files:
            broken_links.append(href)

    return broken_links

def calculate_update_priority(filepath, soup):
    """计算更新优先级"""
    score = 0
    reasons = []

    # 1. 文件修改时间
    last_modified = get_file_last_modified(filepath)
    days_old = (datetime.now() - last_modified).days

    if days_old > 180:
        score += 10
        reasons.append(f"超过 180 天未更新 ({days_old} 天)")
    elif days_old > 90:
        score += 5
        reasons.append(f"超过 90 天未更新 ({days_old} 天)")
    elif days_old > 30:
        score += 2
        reasons.append(f"超过 30 天未更新 ({days_old} 天)")

    # 2. 页面重要性
    filename = os.path.basename(filepath).lower()
    if filename == 'index.html':
        score += 15
        reasons.append("首页")
    elif 'pingce' in filename or 'review' in filename:
        score += 8
        reasons.append("评测页面")
    elif 'tutorial' in filename:
        score += 5
        reasons.append("教程页面")

    # 3. 包含时效性内容
    content = str(soup).lower()
    if '2025' in content or '2024' in content:
        score += 7
        reasons.append("包含过期年份")

    if '最新' in content or '推荐' in content:
        score += 3
        reasons.append("包含时效性词汇")

    return score, reasons

def analyze_html_file(filepath, all_html_files):
    """分析单个 HTML 文件"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        soup = BeautifulSoup(content, 'html.parser')

        # 获取页面信息
        title = soup.find('title')
        title_text = title.string if title and title.string else '无标题'

        # 检查过期内容
        outdated_issues = check_outdated_content(soup, filepath)

        # 检查失效链接
        broken_links = check_internal_links(soup, all_html_files)

        # 计算更新优先级
        priority_score, priority_reasons = calculate_update_priority(filepath, soup)

        last_modified = get_file_last_modified(filepath)

        return {
            'filepath': filepath,
            'filename': os.path.basename(filepath),
            'title': title_text,
            'last_modified': last_modified,
            'days_old': (datetime.now() - last_modified).days,
            'outdated_issues': outdated_issues,
            'broken_links': broken_links,
            'priority_score': priority_score,
            'priority_reasons': priority_reasons
        }

    except Exception as e:
        print(f"❌ {os.path.basename(filepath)}: {e}")
        return None

def main():
    print("=" * 60)
    print("本周 SEO 优化 - 内容新鲜度检测")
    print("=" * 60)
    print()

    html_files = list(Path('.').glob('*.html'))

    if not html_files:
        print("❌ 未找到 HTML 文件")
        return

    all_filenames = [f.name for f in html_files]

    print(f"正在分析 {len(html_files)} 个文件...")
    print()

    results = []
    for filepath in html_files:
        result = analyze_html_file(filepath, all_filenames)
        if result:
            results.append(result)

    # 按优先级排序
    results.sort(key=lambda x: x['priority_score'], reverse=True)

    # 输出高优先级页面
    high_priority = [r for r in results if r['priority_score'] >= 10]
    medium_priority = [r for r in results if 5 <= r['priority_score'] < 10]

    print("=" * 60)
    print("🔴 高优先级更新（建议本周完成）")
    print("=" * 60)

    if high_priority:
        for r in high_priority:
            print(f"\n📄 {r['filename']}")
            print(f"   标题: {r['title'][:50]}...")
            print(f"   最后更新: {r['last_modified'].strftime('%Y-%m-%d')} ({r['days_old']} 天前)")
            print(f"   优先级分数: {r['priority_score']}")
            print(f"   原因:")
            for reason in r['priority_reasons']:
                print(f"     - {reason}")
            if r['outdated_issues']:
                print(f"   过期内容:")
                for issue in r['outdated_issues']:
                    print(f"     ⚠️  {issue}")
            if r['broken_links']:
                print(f"   失效链接: {len(r['broken_links'])} 个")
    else:
        print("✅ 无高优先级更新项")

    print()
    print("=" * 60)
    print("🟡 中优先级更新（建议下周完成）")
    print("=" * 60)

    if medium_priority:
        for r in medium_priority[:10]:  # 只显示前 10 个
            print(f"\n📄 {r['filename']}")
            print(f"   最后更新: {r['last_modified'].strftime('%Y-%m-%d')} ({r['days_old']} 天前)")
            print(f"   优先级分数: {r['priority_score']}")
    else:
        print("✅ 无中优先级更新项")

    # 统计
    print()
    print("=" * 60)
    print("统计摘要")
    print("=" * 60)
    print(f"总页面数: {len(results)}")
    print(f"高优先级: {len(high_priority)} 个")
    print(f"中优先级: {len(medium_priority)} 个")
    print(f"低优先级: {len(results) - len(high_priority) - len(medium_priority)} 个")

    # 平均更新时间
    avg_days = sum(r['days_old'] for r in results) / len(results) if results else 0
    print(f"平均更新间隔: {avg_days:.0f} 天")

    # 过期内容统计
    total_outdated = sum(len(r['outdated_issues']) for r in results)
    print(f"发现过期内容: {total_outdated} 处")

    # 失效链接统计
    total_broken = sum(len(r['broken_links']) for r in results)
    print(f"发现失效链接: {total_broken} 个")

    print()
    print("=" * 60)
    print("建议操作：")
    print("1. 优先更新高优先级页面的内容")
    print("2. 修复年份信息（2025 → 2026）")
    print("3. 修复失效的内部链接")
    print("4. 添加最新的机场测速数据")
    print("5. 更新后运行: python3 update_sitemap.py")
    print("=" * 60)

if __name__ == '__main__':
    main()
