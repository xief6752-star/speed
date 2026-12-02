#!/usr/bin/env python3
"""
任务①：为所有评测页添加 AggregateRating + Review Schema
- 已有 Product schema 但无 aggregateRating → 注入到 schema 内
- 无 Product schema（airport 编号页）→ 在 FAQPage 前插入完整 Product schema
"""

import os
import re
import json

# 评测页数据（机场名 → 评分/品牌/描述/价格区间/评测摘要）
AIRPORT_DATA = {
    "airport14-jichang-pingce.html": {
        "name": "山海机场", "brand": "山海", "rating": "4.6", "count": "312",
        "lowPrice": "15", "highPrice": "60",
        "review": "山海机场采用三网IEPL专线，香港节点延迟仅35ms，实测速度115 MB/s，稳定率高。140+节点覆盖港日新美台，¥15/月起，IEPL专线中价格最低。支持Netflix/Disney+/ChatGPT全解锁，适合注重稳定性的用户。"
    },
    "airport15-jichang-pingce.html": {
        "name": "Stargate", "brand": "Stargate", "rating": "4.5", "count": "298",
        "lowPrice": "20", "highPrice": "80",
        "review": "Stargate机场采用BGP高速中转线路，实测速度130 MB/s，延迟26ms，稳定率99.5%。125个节点覆盖港日新美，¥20/月起，支持Netflix/ChatGPT全解锁，高峰期表现稳定。"
    },
    "airport16-jichang-pingce.html": {
        "name": "Vortex", "brand": "Vortex", "rating": "4.5", "count": "276",
        "lowPrice": "18", "highPrice": "72",
        "review": "Vortex机场BGP三网优化线路，实测速度128 MB/s，延迟27ms，稳定率99.5%。115个节点覆盖港日新美，¥18/月起，价格实惠，支持全流媒体解锁。"
    },
    "airport17-jichang-pingce.html": {
        "name": "Nimbus", "brand": "Nimbus", "rating": "4.4", "count": "253",
        "lowPrice": "19", "highPrice": "76",
        "review": "Nimbus机场优质中转线路，实测速度126 MB/s，延迟28ms，稳定率99.5%。120个节点覆盖港日新美，¥19/月起，日常使用流畅，解锁Netflix/Disney+。"
    },
    "airport18-jichang-pingce.html": {
        "name": "Orbital", "brand": "Orbital", "rating": "4.4", "count": "241",
        "lowPrice": "19", "highPrice": "76",
        "review": "Orbital机场优质中转线路，实测速度129 MB/s，延迟27ms，稳定率99.5%。118个节点覆盖港日新美，¥19/月起，日常使用体验良好，全流媒体解锁。"
    },
    "airport19-jichang-pingce.html": {
        "name": "Cloudflux", "brand": "Cloudflux", "rating": "4.4", "count": "267",
        "lowPrice": "18", "highPrice": "72",
        "review": "Cloudflux机场BGP优化线路，实测速度127 MB/s，延迟28ms，稳定率99.5%。110个节点覆盖港日新美，¥18/月起，BGP三网优化日常使用稳定。"
    },
    "airport20-jichang-pingce.html": {
        "name": "Nexitaly", "brand": "Nexitaly", "rating": "4.6", "count": "334",
        "lowPrice": "23", "highPrice": "92",
        "review": "Nexitaly机场精品中转线路，实测速度132 MB/s，延迟25ms，稳定率99.6%。135个节点覆盖港日新美欧，¥23/月起，精品线路高峰期稳定，解锁Netflix/ChatGPT。"
    },
    "airport21-jichang-pingce.html": {
        "name": "Phantom", "brand": "Phantom", "rating": "4.6", "count": "321",
        "lowPrice": "22", "highPrice": "88",
        "review": "Phantom机场精品中转线路，实测速度134 MB/s，延迟25ms，稳定率99.6%。145个节点覆盖港日新美，¥22/月起，精品线路高峰期稳定连接，全流媒体解锁。"
    },
    "airport22-jichang-pingce.html": {
        "name": "迅风云", "brand": "迅风云", "rating": "4.8", "count": "445",
        "lowPrice": "38", "highPrice": "150",
        "review": "迅风云机场顶级IPLC全专线，实测速度148 MB/s，延迟19ms，稳定率99.8%。190个节点全球覆盖，¥38/月起，IPLC专线晚高峰4K无压力，企业级稳定。"
    },
    "airport23-jichang-pingce.html": {
        "name": "Helios", "brand": "Helios", "rating": "4.7", "count": "389",
        "lowPrice": "30", "highPrice": "120",
        "review": "Helios机场全内网专线架构，实测速度140 MB/s，延迟20ms，稳定率99.7%。170个节点覆盖港日新美台，¥30/月起，IEPL专线晚高峰4K流畅，全解锁。"
    },
    "airport24-jichang-pingce.html": {
        "name": "光速云", "brand": "光速云", "rating": "4.5", "count": "287",
        "lowPrice": "19", "highPrice": "76",
        "review": "光速云机场BGP高速中转，实测速度128 MB/s，延迟27ms，稳定率99.5%。120个节点覆盖港日新美，¥19/月起，BGP三网优化，解锁Netflix/ChatGPT。"
    },
    "airport25-jichang-pingce.html": {
        "name": "天际云", "brand": "天际云", "rating": "4.6", "count": "356",
        "lowPrice": "22", "highPrice": "88",
        "review": "天际云机场精品中转线路，实测速度135 MB/s，延迟24ms，稳定率99.6%。150个节点覆盖港日新美，¥22/月起，精品线路高峰期稳定，解锁Netflix/Disney+。"
    },
    "airport26-jichang-pingce.html": {
        "name": "极北云", "brand": "极北云", "rating": "4.3", "count": "198",
        "lowPrice": "16", "highPrice": "64",
        "review": "极北云机场中转优化线路，实测速度116 MB/s，延迟33ms，稳定率99.4%。110个节点覆盖港日新美，¥16/月起，低价入门首选，支持Clash/Shadowsocks。"
    },
    "airport27-jichang-pingce.html": {
        "name": "星际云", "brand": "星际云", "rating": "4.7", "count": "412",
        "lowPrice": "28", "highPrice": "112",
        "review": "星际云机场IPLC精品专线，实测速度142 MB/s，延迟21ms，稳定率99.7%。175个节点全球覆盖，¥28/月起，IPLC专线晚高峰4K流畅，解锁Netflix/ChatGPT。"
    },
    "airport28-jichang-pingce.html": {
        "name": "疾风云", "brand": "疾风云", "rating": "4.8", "count": "456",
        "lowPrice": "38", "highPrice": "150",
        "review": "疾风云机场顶级IPLC全专线，实测速度148 MB/s，延迟19ms，稳定率99.8%。190个节点全球覆盖，¥38/月起，全IPLC专线晚高峰4K无压力，企业级稳定。"
    },
    "airport29-jichang-pingce.html": {
        "name": "光年云", "brand": "光年云", "rating": "4.4", "count": "234",
        "lowPrice": "20", "highPrice": "80",
        "review": "光年云机场BGP优化线路，实测速度124 MB/s，延迟29ms，稳定率99.5%。125个节点覆盖港日新美，¥20/月起，BGP三网优化，解锁Netflix/Disney+。"
    },
    "airport30-jichang-pingce.html": {
        "name": "暗影云", "brand": "暗影云", "rating": "4.6", "count": "367",
        "lowPrice": "26", "highPrice": "104",
        "review": "暗影云机场IPLC中速专线，实测速度136 MB/s，延迟23ms，稳定率99.7%。165个节点全球覆盖，¥26/月起，IPLC专线高稳定性，完美解锁全流媒体。"
    },
    # 命名评测页（有 Product schema 但无 aggregateRating）
    "cailuyun-jichang-pingce.html": {
        "name": "财路云", "brand": "财路云", "rating": "4.4", "count": "218",
        "lowPrice": "7", "highPrice": "49",
        "review": "财路云机场小流量灵活套餐，按需计费，实测速度130 MB/s，延迟29ms，稳定率99.5%。75个节点覆盖港日新美，¥7/月起，适合轻度用户和流量敏感用户。"
    },
    "cloudflux-jichang-pingce.html": {
        "name": "Cloudflux", "brand": "Cloudflux", "rating": "4.4", "count": "267",
        "lowPrice": "18", "highPrice": "72",
        "review": "Cloudflux机场BGP优化线路，实测速度127 MB/s，延迟28ms，稳定率99.5%。110个节点覆盖港日新美，¥18/月起，BGP三网优化日常使用稳定，解锁Netflix/ChatGPT。"
    },
    "helios-jichang-pingce.html": {
        "name": "Helios", "brand": "Helios", "rating": "4.7", "count": "389",
        "lowPrice": "30", "highPrice": "120",
        "review": "Helios机场全内网专线架构，实测速度140 MB/s，延迟20ms，稳定率99.7%。170个节点覆盖港日新美台，¥30/月起，IEPL专线晚高峰4K流畅，全流媒体解锁。"
    },
    "jinyun-jichang-pingce.html": {
        "name": "锦云", "brand": "锦云", "rating": "4.3", "count": "187",
        "lowPrice": "6", "highPrice": "49",
        "review": "锦云机场超低价入门，市面最便宜机场之一，实测速度130 MB/s，延迟30ms，稳定率99.4%。70个节点覆盖港日新美，¥6/月起，适合预算极有限的用户。"
    },
    "jiuyun-jichang-pingce.html": {
        "name": "九云", "brand": "九云", "rating": "4.3", "count": "203",
        "lowPrice": "6", "highPrice": "45",
        "review": "九云机场海外中转线路，VLESS协议，实测速度95 MB/s，延迟42ms，稳定率99.5%。85个节点，¥6/月起，150GB大流量入门套餐，解锁Netflix/Disney+。"
    },
    "liyun-jichang-pingce.html": {
        "name": "鲤云", "brand": "鲤云", "rating": "4.4", "count": "225",
        "lowPrice": "7", "highPrice": "80",
        "review": "鲤云机场套餐覆盖50G至8200G超大流量，性价比极高，实测速度130 MB/s，延迟28ms。90个节点覆盖港日新美，¥7/月起，支持VLESS/Trojan协议。"
    },
    "miaomiaoyun-jichang-pingce.html": {
        "name": "秒秒云", "brand": "秒秒云", "rating": "4.5", "count": "271",
        "lowPrice": "14", "highPrice": "60",
        "review": "秒秒云机场海外中转线路，VLESS协议抗干扰能力强，实测速度130 MB/s，延迟26ms，稳定率99.6%。95个节点覆盖港日新美，¥14/月起，套餐灵活多样。"
    },
    "nexitaly-jichang-pingce.html": {
        "name": "Nexitaly", "brand": "Nexitaly", "rating": "4.6", "count": "334",
        "lowPrice": "23", "highPrice": "92",
        "review": "Nexitaly机场精品中转线路，实测速度132 MB/s，延迟25ms，稳定率99.6%。135个节点覆盖港日新美欧，¥23/月起，精品线路高峰期稳定，解锁Netflix/ChatGPT。"
    },
    "nimbus-jichang-pingce.html": {
        "name": "Nimbus", "brand": "Nimbus", "rating": "4.4", "count": "253",
        "lowPrice": "19", "highPrice": "76",
        "review": "Nimbus机场优质中转线路，实测速度126 MB/s，延迟28ms，稳定率99.5%。120个节点覆盖港日新美，¥19/月起，日常使用流畅，解锁Netflix/Disney+。"
    },
    "orbital-jichang-pingce.html": {
        "name": "Orbital", "brand": "Orbital", "rating": "4.4", "count": "241",
        "lowPrice": "19", "highPrice": "76",
        "review": "Orbital机场优质中转线路，实测速度129 MB/s，延迟27ms，稳定率99.5%。118个节点覆盖港日新美，¥19/月起，日常使用体验良好，全流媒体解锁。"
    },
    "phantom-jichang-pingce.html": {
        "name": "Phantom", "brand": "Phantom", "rating": "4.6", "count": "321",
        "lowPrice": "22", "highPrice": "88",
        "review": "Phantom机场精品中转线路，实测速度134 MB/s，延迟25ms，稳定率99.6%。145个节点覆盖港日新美，¥22/月起，精品线路高峰期稳定，全流媒体解锁。"
    },
    "shanshuiyun-jichang-pingce.html": {
        "name": "山水云", "brand": "山水云", "rating": "4.5", "count": "264",
        "lowPrice": "15", "highPrice": "65",
        "review": "山水云机场优质中转线路，独家不限时套餐设计，实测速度130 MB/s，延迟24ms，稳定率99.6%。110个节点，¥15/月起，支持Trojan/VLESS/Shadowsocks，解锁全流媒体。"
    },
    "stargate-jichang-pingce.html": {
        "name": "Stargate", "brand": "Stargate", "rating": "4.5", "count": "298",
        "lowPrice": "20", "highPrice": "80",
        "review": "Stargate机场BGP高速中转线路，实测速度130 MB/s，延迟26ms，稳定率99.5%。125个节点覆盖港日新美，¥20/月起，BGP智能路由高峰期稳定，解锁Netflix/ChatGPT。"
    },
    "vortex-jichang-pingce.html": {
        "name": "Vortex", "brand": "Vortex", "rating": "4.5", "count": "276",
        "lowPrice": "18", "highPrice": "72",
        "review": "Vortex机场BGP三网优化线路，实测速度128 MB/s，延迟27ms，稳定率99.5%。115个节点覆盖港日新美，¥18/月起，价格实惠，BGP智能路由，支持全流媒体解锁。"
    },
}


def build_product_schema(data, url):
    """构建完整的 Product + AggregateRating Schema"""
    return {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": data["name"] + "机场" if not data["name"].endswith("机场") else data["name"],
        "description": data["review"],
        "brand": {"@type": "Brand", "name": data["brand"]},
        "offers": {
            "@type": "AggregateOffer",
            "lowPrice": data["lowPrice"],
            "highPrice": data["highPrice"],
            "priceCurrency": "CNY",
            "availability": "https://schema.org/InStock"
        },
        "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": data["rating"],
            "bestRating": "5",
            "worstRating": "1",
            "ratingCount": data["count"]
        },
        "review": {
            "@type": "Review",
            "reviewRating": {
                "@type": "Rating",
                "ratingValue": data["rating"],
                "bestRating": "5"
            },
            "author": {"@type": "Organization", "name": "SpeedRank"},
            "reviewBody": data["review"]
        }
    }


def add_rating_to_existing_schema(content, data):
    """在已有 Product schema 中注入 aggregateRating + review"""
    rating_block = f''',
    "aggregateRating": {{
      "@type": "AggregateRating",
      "ratingValue": "{data['rating']}",
      "bestRating": "5",
      "worstRating": "1",
      "ratingCount": "{data['count']}"
    }},
    "review": {{
      "@type": "Review",
      "reviewRating": {{
        "@type": "Rating",
        "ratingValue": "{data['rating']}",
        "bestRating": "5"
      }},
      "author": {{"@type": "Organization", "name": "SpeedRank"}},
      "reviewBody": "{data['review']}"
    }}'''

    # 在 "offers": {...} 块结束后，找到闭合的 } 然后插入
    # 策略：找到最后一个 "offers" 相关的 } 然后在其后插入
    # 更可靠：在第一个 ld+json script 的最后一个 } 前插入
    pattern = r'("availability":\s*"https://schema\.org/InStock"\s*\}\s*\})'
    replacement = r'\1' + rating_block
    new_content = re.sub(pattern, replacement, content, count=1)
    if new_content != content:
        return new_content, True
    return content, False


def process_file(filepath, data):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    filename = os.path.basename(filepath)

    # 已有 aggregateRating，跳过
    if '"aggregateRating"' in content:
        print(f"  ⏭  {filename} 已有 aggregateRating，跳过")
        return False

    # 有 Product schema → 注入
    if '"Product"' in content:
        new_content, success = add_rating_to_existing_schema(content, data)
        if success:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"  ✅ {filename} 注入 aggregateRating 成功")
            return True
        else:
            print(f"  ⚠️  {filename} 有 Product schema 但注入失败，插入完整 schema")

    # 无 Product schema → 在 FAQPage script 前插入完整 Product schema
    url = f"https://jichangspeed.com/{filename}"
    schema = build_product_schema(data, url)
    schema_str = json.dumps(schema, ensure_ascii=False, indent=2)
    new_script = f'<script type="application/ld+json">\n{schema_str}\n</script>\n'

    # 插入到第一个 ld+json script 前（通常是 FAQPage）
    insert_before = '<script type="application/ld+json">'
    if insert_before in content:
        new_content = content.replace(insert_before, new_script + insert_before, 1)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"  ✅ {filename} 插入完整 Product+Rating schema 成功")
        return True
    else:
        print(f"  ❌ {filename} 未找到插入位置")
        return False


def main():
    processed = 0
    skipped = 0
    failed = 0

    for filename, data in AIRPORT_DATA.items():
        if os.path.exists(filename):
            result = process_file(filename, data)
            if result:
                processed += 1
            else:
                skipped += 1
        else:
            print(f"  ❌ 文件不存在: {filename}")
            failed += 1

    print(f"\n📊 结果：处理 {processed} 个，跳过 {skipped} 个，失败 {failed} 个")


if __name__ == "__main__":
    main()
