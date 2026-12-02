#!/usr/bin/env python3
"""
任务③：为缺少 BreadcrumbList Schema 的页面统一添加面包屑
当前缺少的 8 个页面：
  chatgpt-jichang-2026.html, check_h1.html, compare.html,
  netflix-jichang-2026.html, faq.html, index.html,
  wanhifeng-jichang-2026.html, status.html
"""

import os
import re

# 页面面包屑配置：(文件名 → [面包屑列表])
BREADCRUMBS = {
    "index.html": [
        {"name": "首页", "url": "https://jichangspeed.com/"}
    ],
    "compare.html": [
        {"name": "首页", "url": "https://jichangspeed.com/"},
        {"name": "机场对比", "url": "https://jichangspeed.com/compare.html"}
    ],
    "faq.html": [
        {"name": "首页", "url": "https://jichangspeed.com/"},
        {"name": "常见问题", "url": "https://jichangspeed.com/faq.html"}
    ],
    "status.html": [
        {"name": "首页", "url": "https://jichangspeed.com/"},
        {"name": "节点状态", "url": "https://jichangspeed.com/status.html"}
    ],
    "check_h1.html": [
        {"name": "首页", "url": "https://jichangspeed.com/"},
        {"name": "工具检测", "url": "https://jichangspeed.com/check_h1.html"}
    ],
    "chatgpt-jichang-2026.html": [
        {"name": "首页", "url": "https://jichangspeed.com/"},
        {"name": "机场推荐", "url": "https://jichangspeed.com/airport.html"},
        {"name": "ChatGPT专用机场推荐2026", "url": "https://jichangspeed.com/chatgpt-jichang-2026.html"}
    ],
    "netflix-jichang-2026.html": [
        {"name": "首页", "url": "https://jichangspeed.com/"},
        {"name": "机场推荐", "url": "https://jichangspeed.com/airport.html"},
        {"name": "Netflix专用机场推荐2026", "url": "https://jichangspeed.com/netflix-jichang-2026.html"}
    ],
    "wanhifeng-jichang-2026.html": [
        {"name": "首页", "url": "https://jichangspeed.com/"},
        {"name": "机场推荐", "url": "https://jichangspeed.com/airport.html"},
        {"name": "晚高峰不限速机场推荐2026", "url": "https://jichangspeed.com/wanhifeng-jichang-2026.html"}
    ],
    # 新建的年终页面
    "2027-jichang-tuijian.html": [
        {"name": "首页", "url": "https://jichangspeed.com/"},
        {"name": "机场推荐", "url": "https://jichangspeed.com/airport.html"},
        {"name": "2027年机场推荐", "url": "https://jichangspeed.com/2027-jichang-tuijian.html"}
    ],
    "nianmo-jichang-youhui.html": [
        {"name": "首页", "url": "https://jichangspeed.com/"},
        {"name": "机场推荐", "url": "https://jichangspeed.com/airport.html"},
        {"name": "年末机场优惠活动", "url": "https://jichangspeed.com/nianmo-jichang-youhui.html"}
    ],
}


def build_breadcrumb_schema(items):
    """构建 BreadcrumbList Schema JSON"""
    list_elements = []
    for i, item in enumerate(items, 1):
        list_elements.append({
            "@type": "ListItem",
            "position": i,
            "name": item["name"],
            "item": item["url"]
        })
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": list_elements
    }


def process_file(filepath, items):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    filename = os.path.basename(filepath)

    if '"BreadcrumbList"' in content:
        print(f"  ⏭  {filename} 已有 BreadcrumbList，跳过")
        return False

    import json
    schema = build_breadcrumb_schema(items)
    schema_str = json.dumps(schema, ensure_ascii=False, indent=2)
    new_script = f'\n<script type="application/ld+json">\n{schema_str}\n</script>'

    # 插入在 </head> 前
    if '</head>' in content:
        new_content = content.replace('</head>', new_script + '\n</head>', 1)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"  ✅ {filename} 添加 BreadcrumbList 成功")
        return True
    else:
        print(f"  ❌ {filename} 未找到 </head>")
        return False


def main():
    processed = 0
    skipped = 0
    missing = 0

    for filename, items in BREADCRUMBS.items():
        if os.path.exists(filename):
            result = process_file(filename, items)
            if result:
                processed += 1
            else:
                skipped += 1
        else:
            print(f"  ⚠️  {filename} 不存在（新建页面将在创建后自动处理）")
            missing += 1

    print(f"\n📊 结果：添加 {processed} 个，跳过 {skipped} 个，待创建 {missing} 个")


if __name__ == "__main__":
    main()
