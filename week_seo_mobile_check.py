#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
本周 SEO 优化 - 移动端体验检查
功能：
1. 检查 viewport 设置
2. 检查触摸目标大小
3. 检查移动端适配
4. 检查字体大小可读性
"""

import os
import re
from bs4 import BeautifulSoup
from pathlib import Path

def check_viewport(soup):
    """检查 viewport 设置"""
    issues = []
    head = soup.find('head')

    if not head:
        issues.append("❌ 缺少 <head> 标签")
        return issues

    viewport = head.find('meta', attrs={'name': 'viewport'})

    if not viewport:
        issues.append("❌ 缺少 viewport meta 标签")
    else:
        content = viewport.get('content', '')

        # 检查必要属性
        if 'width=device-width' not in content:
            issues.append("⚠️  viewport 未设置 width=device-width")

        if 'initial-scale=1' not in content:
            issues.append("⚠️  viewport 未设置 initial-scale=1")

        # 检查不推荐的属性
        if 'user-scalable=no' in content:
            issues.append("⚠️  禁用了用户缩放（user-scalable=no）")

        if 'maximum-scale=1' in content:
            issues.append("⚠️  限制了最大缩放比例")

    return issues

def check_touch_targets(soup):
    """检查触摸目标大小"""
    issues = []

    # 检查按钮和链接
    buttons = soup.find_all(['button', 'a'])

    small_targets = 0
    for btn in buttons:
        # 检查是否有内联样式
        style = btn.get('style', '')

        # 简单检查（实际需要 CSS 解析）
        if 'font-size' in style:
            match = re.search(r'font-size:\s*(\d+)px', style)
            if match and int(match.group(1)) < 12:
                small_targets += 1

    if small_targets > 0:
        issues.append(f"⚠️  发现 {small_targets} 个可能过小的触摸目标")

    return issues

def check_mobile_friendly_meta(soup):
    """检查移动端友好的 meta 标签"""
    issues = []
    head = soup.find('head')

    if not head:
        return issues

    # 检查 theme-color
    theme_color = head.find('meta', attrs={'name': 'theme-color'})
    if not theme_color:
        issues.append("💡 建议添加 theme-color meta 标签")

    # 检查 apple-mobile-web-app-capable
    apple_capable = head.find('meta', attrs={'name': 'apple-mobile-web-app-capable'})
    if not apple_capable:
        issues.append("💡 建议添加 apple-mobile-web-app-capable")

    # 检查 format-detection
    format_detect = head.find('meta', attrs={'name': 'format-detection'})
    if not format_detect:
        issues.append("💡 建议添加 format-detection (telephone=no)")

    return issues

def check_font_size(soup):
    """检查字体大小可读性"""
    issues = []

    # 检查内联样式中的小字体
    all_elements = soup.find_all(style=True)

    small_font_count = 0
    for elem in all_elements:
        style = elem.get('style', '')
        match = re.search(r'font-size:\s*(\d+)px', style)
        if match and int(match.group(1)) < 14:
            small_font_count += 1

    if small_font_count > 5:
        issues.append(f"⚠️  发现 {small_font_count} 处小于 14px 的字体")

    return issues

def check_mobile_menu(soup):
    """检查移动端菜单"""
    issues = []

    # 检查是否有导航菜单
    nav = soup.find('nav') or soup.find(class_=re.compile(r'nav|menu', re.I))

    if not nav:
        issues.append("💡 未检测到导航菜单")
        return issues

    # 检查是否有汉堡菜单按钮
    hamburger = soup.find(class_=re.compile(r'hamburger|menu-toggle|mobile-menu', re.I))

    if not hamburger:
        issues.append("💡 建议添加移动端汉堡菜单")

    return issues

def analyze_html_file(filepath):
    """分析单个 HTML 文件"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        soup = BeautifulSoup(content, 'html.parser')

        all_issues = []

        # 各项检查
        all_issues.extend(check_viewport(soup))
        all_issues.extend(check_touch_targets(soup))
        all_issues.extend(check_mobile_friendly_meta(soup))
        all_issues.extend(check_font_size(soup))
        all_issues.extend(check_mobile_menu(soup))

        return all_issues

    except Exception as e:
        return [f"❌ 分析失败: {e}"]

def main():
    print("=" * 60)
    print("本周 SEO 优化 - 移动端体验检查")
    print("=" * 60)
    print()

    html_files = list(Path('.').glob('*.html'))

    if not html_files:
        print("❌ 未找到 HTML 文件")
        return

    all_results = {}
    critical_count = 0
    warning_count = 0
    suggestion_count = 0

    for filepath in sorted(html_files):
        issues = analyze_html_file(filepath)

        if issues:
            all_results[filepath] = issues

            # 统计问题类型
            for issue in issues:
                if issue.startswith('❌'):
                    critical_count += 1
                elif issue.startswith('⚠️'):
                    warning_count += 1
                elif issue.startswith('💡'):
                    suggestion_count += 1

    # 输出结果
    if critical_count > 0:
        print("🔴 严重问题（必须修复）")
        print("=" * 60)
        for filepath, issues in all_results.items():
            critical = [i for i in issues if i.startswith('❌')]
            if critical:
                print(f"\n📄 {os.path.basename(filepath)}")
                for issue in critical:
                    print(f"   {issue}")

    if warning_count > 0:
        print()
        print("🟡 警告问题（建议修复）")
        print("=" * 60)
        for filepath, issues in all_results.items():
            warnings = [i for i in issues if i.startswith('⚠️')]
            if warnings:
                print(f"\n📄 {os.path.basename(filepath)}")
                for issue in warnings[:3]:  # 只显示前 3 个
                    print(f"   {issue}")

    if suggestion_count > 0:
        print()
        print("💡 优化建议（可选）")
        print("=" * 60)
        # 只显示最常见的建议
        all_suggestions = []
        for issues in all_results.values():
            all_suggestions.extend([i for i in issues if i.startswith('💡')])

        # 统计频率
        suggestion_freq = {}
        for sug in all_suggestions:
            suggestion_freq[sug] = suggestion_freq.get(sug, 0) + 1

        for sug, count in sorted(suggestion_freq.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"   {sug} ({count} 个页面)")

    print()
    print("=" * 60)
    print("统计摘要")
    print("=" * 60)
    print(f"检查页面数: {len(html_files)}")
    print(f"有问题的页面: {len(all_results)}")
    print(f"严重问题: {critical_count}")
    print(f"警告: {warning_count}")
    print(f"建议: {suggestion_count}")

    print()
    print("=" * 60)
    print("移动端优化建议：")
    print("1. 确保所有页面都有正确的 viewport 设置")
    print("2. 触摸目标至少 48x48 像素")
    print("3. 字体大小至少 14px（正文 16px 更佳）")
    print("4. 添加移动端专用的汉堡菜单")
    print("5. 测试工具: Google Mobile-Friendly Test")
    print("=" * 60)

    if critical_count == 0 and warning_count == 0:
        print()
        print("✅ 移动端体验良好，无严重问题！")

if __name__ == '__main__':
    main()
