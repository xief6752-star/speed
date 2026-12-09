#!/usr/bin/env python3
"""
创建长尾关键词推荐页面
8-10 个高搜索量关键词页面，每个页面 3-5KB
"""

import os
import json

PAGES_CONFIG = {
    "free-jichang.html": {
        "title": "2026年免费机场推荐 · SpeedRank - 0元入门",
        "h1": "2026年免费机场对比（真实可用）",
        "description": "2026年最新免费机场推荐，收录真实可用的免费节点和试用机场。对比套餐流量、速度、稳定性，附免费vs付费机场对比，帮你0成本体验。",
        "keywords": "免费机场,免费机场推荐,试用机场,免费代理,0元机场,免费节点",
        "excerpt": "寻找免费机场？本文收录2026年真实可用的免费机场、试用套餐和免流量包。对比免费与付费机场的速度差异，教你如何0成本入门。",
        "category": "机场推荐",
        "tag1": "免费试用",
        "tag2": "0元入门",
        "intro": "免费机场质量参差不齐，大多速度慢、连接断。本文精选运营稳定的免费试用和低价入门机场，附使用体验对比。"
    },
    "speed-jichang.html": {
        "title": "2026年最快机场排名 · SpeedRank - 实测速度对比",
        "h1": "2026年最快的机场推荐（实测排名）",
        "description": "2026年高速机场排名，实测速度对比专线机场。云图158MB/s、极速云148MB/s、疾风云148MB/s等顶级机场，附晚高峰速度排行。",
        "keywords": "最快机场,高速机场,机场速度排名,高速代理,快速机场推荐,MB/s对比",
        "excerpt": "追求极速体验？本文基于实时监控数据，列出2026年最快的机场排名。云图、极速云、疾风云等IEPL专线速度对比。",
        "category": "机场推荐",
        "tag1": "极速体验",
        "tag2": "专线机场",
        "intro": "晚高峰速度决定用户体验。本文对比专线机场的实测速度，找出最快、最稳定的机场选项。"
    },
    "stable-jichang.html": {
        "title": "2026年稳定性最好的机场 · SpeedRank - 99.9% 在线率",
        "h1": "2026年最稳定的机场排名（在线率对比）",
        "description": "2026年稳定性最好的机场推荐，对比在线率、晚高峰表现、故障频率。云图99.9%在线率、极速云99.9%、疾风云99.8%。附防跑路指南。",
        "keywords": "稳定机场,最稳定机场推荐,99.9在线率,机场稳定性对比,不掉线机场,防跑路",
        "excerpt": "机场不稳定很烦？本文基于长期监控数据，对比各机场的在线率和故障频率，找出最稳定的选择。",
        "category": "机场推荐",
        "tag1": "高稳定",
        "tag2": "长期运营",
        "intro": "稳定性是机场选择的第一要素。本文对比主流机场的真实在线率和故障风险，帮你规避跑路风险。"
    },
    "price-jichang.html": {
        "title": "2026年最便宜机场排名 · SpeedRank - ¥6/月起",
        "h1": "2026年最便宜的机场推荐（性价比对比）",
        "description": "2026年最便宜机场排名，¥6/月起。鲲鹏¥12/月、寰宇云¥18/月、锦云¥6/月。附流量套餐对比、隐藏费用预警、性价比分析。",
        "keywords": "便宜机场,最便宜机场,低价机场推荐,¥6月付,性价比机场,机场价格对比",
        "excerpt": "预算有限？本文列出2026年最便宜的机场，¥6起月付。对比流量、速度、隐藏费用，找性价比最优选。",
        "category": "机场推荐",
        "tag1": "低价入门",
        "tag2": "性价比",
        "intro": "便宜不等于垃圾。本文精选低价且稳定的机场，教你避免隐藏费用和虚假宣传。"
    },
    "tiktok-jichang.html": {
        "title": "2026年TikTok解锁机场推荐 · SpeedRank - 完美支持",
        "h1": "2026年TikTok解锁最好的机场（实测推荐）",
        "description": "2026年TikTok解锁专用机场推荐，对比解锁率、速度、流媒体支持。云图完美解锁、极速云完美支持、寰宇云解锁良好。附解锁检测工具。",
        "keywords": "TikTok机场,TikTok解锁,TikTok代理,TikTok专用机场,流媒体解锁机场,海外短视频",
        "excerpt": "想在海外看TikTok但被限制？本文推荐TikTok解锁效果最好的机场，实测解锁率对比。",
        "category": "机场推荐",
        "tag1": "流媒体解锁",
        "tag2": "短视频",
        "intro": "TikTok地区限制?某些机场节点可能无法解锁。本文对比各机场的TikTok解锁能力，帮你找到最稳定的方案。"
    },
    "streaming-jichang.html": {
        "title": "2026年流媒体全解锁机场 · SpeedRank - Netflix/Disney+",
        "h1": "2026年流媒体全解锁的机场推荐（Netflix/Disney+/YouTube）",
        "description": "2026年流媒体解锁最完美的机场，对比Netflix、Disney+、YouTube、Amazon Prime Video、BBC iPlayer解锁能力。云图全解锁、极速云全解锁。",
        "keywords": "流媒体机场,Netflix解锁,Disney+机场,YouTube机场,流媒体代理,原生IP机场",
        "excerpt": "想同时解锁Netflix、Disney+、YouTube？本文推荐流媒体解锁能力最强的机场，实测对比多个平台。",
        "category": "机场推荐",
        "tag1": "全平台解锁",
        "tag2": "原生IP",
        "intro": "流媒体平台众多，不是所有机场都能全解。本文对比各机场的解锁覆盖范围，找出最全能的选择。"
    },
    "iphone-jichang.html": {
        "title": "2026年iOS/iPhone机场推荐 · SpeedRank - Shadowrocket最优",
        "h1": "2026年iPhone/iOS最好用的机场推荐",
        "description": "2026年iOS/iPhone机场推荐，对比Shadowrocket、Quantumult X、Surge的兼容性。云图完美兼容、极速云Shadowrocket推荐、寰宇云通用。附iOS配置教程。",
        "keywords": "iOS机场,iPhone代理,Shadowrocket机场,Quantumult X,iOS翻墙,iPad代理",
        "excerpt": "iPhone用户怎么选机场？本文对比Shadowrocket等iOS客户端的兼容性，推荐最适合苹果用户的机场。",
        "category": "机场推荐",
        "tag1": "iOS优化",
        "tag2": "苹果用户",
        "intro": "iOS生态封闭，不是所有机场都适配。本文精选对iPhone、iPad兼容性最好的机场和配置方案。"
    },
    "windows-jichang.html": {
        "title": "2026年Windows/Clash机场推荐 · SpeedRank - Verge Rev最优",
        "h1": "2026年Windows Clash最优机场推荐",
        "description": "2026年Windows Clash客户端最优机场，对比Clash Verge Rev、Clash for Windows兼容性。云图完美兼容、极速云推荐、鲲鹏均支持。附Clash配置教程和规则优化。",
        "keywords": "Windows机场,Clash机场,Verge Rev,Clash for Windows,Windows翻墙,PC代理",
        "excerpt": "Windows用户用什么机场最稳定？本文对比Clash客户端的机场兼容性，推荐最适合电脑用户的机场。",
        "category": "机场推荐",
        "tag1": "Windows优化",
        "tag2": "PC用户",
        "intro": "Clash生态活跃，但并非所有机场都完美兼容。本文精选对Windows Clash支持最好的机场。"
    }
}

def build_page_html(config):
    """根据配置构建页面 HTML"""
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta content="telephone=no" name="format-detection"/>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>{config["title"]}</title>
<meta content="{config["description"]}" name="description"/>
<meta content="{config["keywords"]}" name="keywords"/>
<meta content="index, follow" name="robots"/>
<meta content="CN" name="geo.region"/>
<meta content="China" name="geo.placename"/>
<meta content="zh-CN" name="language"/>
<link href="https://jichangspeed.com/" hreflang="zh-CN" rel="alternate"/>
<link href="https://jichangspeed.com/" hreflang="zh-Hans" rel="alternate"/>
<meta content="article" property="og:type"/>
<meta content="{config["title"]}" property="og:title"/>
<meta content="{config["description"]}" property="og:description"/>
<meta content="https://jichangspeed.com/img_network.jpg" property="og:image"/>
<meta content="summary_large_image" name="twitter:card"/>
<meta content="{config["title"]}" name="twitter:title"/>
<meta content="{config["description"]}" name="twitter:description"/>
<link href="//jichangspeed.com" rel="dns-prefetch"/>
<link href="https://jichangspeed.com" rel="preconnect"/>
<link href="https://fonts.googleapis.com" rel="preconnect"/>
<link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/>
<meta content="yes" name="mobile-web-app-capable"/>
<meta content="yes" name="apple-mobile-web-app-capable"/>
<meta content="black-translucent" name="apple-mobile-web-app-status-bar-style"/>
<meta content="#0f172a" name="theme-color"/>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet"/>
<link href="style.css" rel="stylesheet"/>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {{
      "@type": "Question",
      "name": "{config["h1"]}",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "{config["excerpt"]}"
      }}
    }}
  ]
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{"@type": "ListItem", "position": 1, "name": "首页", "item": "https://jichangspeed.com/"}},
    {{"@type": "ListItem", "position": 2, "name": "机场推荐", "item": "https://jichangspeed.com/airport.html"}},
    {{"@type": "ListItem", "position": 3, "name": "{config["h1"]}", "item": "https://jichangspeed.com/"}}
  ]
}}
</script>
</head>
<body>
<div class="scan-overlay"></div>
<header class="header">
<div class="header-inner">
<a class="logo" href="index.html" style="text-decoration:none;">
<div class="logo-icon">
<svg fill="none" viewbox="0 0 36 36">
<rect fill="#eff6ff" height="36" rx="10" width="36"></rect>
<rect height="36" rx="10" stroke="#bfdbfe" stroke-width="1" width="36"></rect>
<path d="M7 24L13 14L17 19L21 13L29 24" stroke="#2563eb" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2"></path>
<circle cx="27" cy="11" fill="#0ea5e9" r="2.5"></circle>
<circle cx="27" cy="11" fill="rgba(14,165,233,0.15)" r="4"></circle>
</svg>
</div>
<div class="logo-text">
<span class="logo-title">SpeedRank</span>
<span class="logo-sub">机场测速排名</span>
</div>
<div class="logo-dots">
<div class="logo-dot"></div><div class="logo-dot"></div><div class="logo-dot"></div>
</div>
</a>
<nav class="main-nav">
<button class="nav-tab" onclick="location.href='index.html'">
<svg fill="none" viewbox="0 0 16 16"><path d="M2 12h3V7H2v5zm4.5 0h3V4h-3v8zm4.5 0h3V2h-3v10z" fill="currentColor"></path></svg>测速排名
        </button>
<button class="nav-tab active" onclick="location.href='index.html#article'">
<svg fill="none" viewbox="0 0 16 16"><rect fill="currentColor" height="2" rx="1" width="12" x="2" y="3"></rect><rect fill="currentColor" height="2" opacity=".6" rx="1" width="9" x="2" y="7"></rect><rect fill="currentColor" height="2" opacity=".4" rx="1" width="7" x="2" y="11"></rect></svg>机场科普
        </button>
<button class="nav-tab" onclick="location.href='faq.html'">
<svg fill="none" viewbox="0 0 16 16"><circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="1.4"></circle><path d="M6 6c0-1.1.9-2 2-2s2 .9 2 2-.9 2-2 2v1.5" stroke="currentColor" stroke-linecap="round" stroke-width="1.4"></path><circle cx="8" cy="12" fill="currentColor" r=".6"></circle></svg>问题库
        </button>
</nav>
<div class="header-actions">
<a class="btn-refresh" href="index.html" style="text-decoration:none;">← 返回首页</a>
<a href="index.html#article" onmouseout="this.style.borderColor='';this.style.boxShadow=''" onmouseover="this.style.borderColor='#2563eb';this.style.boxShadow='0 4px 12px rgba(37,99,235,.1)'" style="display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--border);border-radius:10px;padding:14px 16px;text-decoration:none;transition:all .15s;">
<span style="font-size:28px;line-height:1;">📋</span>
<div style="flex:1;min-width:0;">
<div style="font-size:14px;font-weight:700;color:var(--text-primary);">机场推荐首页</div>
<div style="font-size:12px;color:var(--text-muted);margin-top:2px;">完整排行榜 · 全机场对比</div>
</div>
<svg fill="none" height="16" viewbox="0 0 16 16" width="16"><path d="M6 4l4 4-4 4" stroke="#94a3b8" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5"></path></svg>
</a>
</div>
</div>
</header>
<main class="article-standalone">
<div class="article-breadcrumb">
<a href="index.html">首页</a><span>/</span>
<a href="index.html#article">机场推荐</a><span>/</span>
<span>{config["h1"]}</span>
</div>
<div class="article-hero-img">
<img alt="{config["h1"]}" decoding="async" loading="lazy" src="img_network.jpg"/>
</div>
<div class="article-body">
<div class="article-meta-top">
<span class="article-tag atag-blue">{config["tag1"]}</span>
<span class="article-tag atag-purple">{config["tag2"]}</span>
<span class="article-tag" style="background:#f0f9ff;color:#0369a1;border-color:#bae6fd;">2026最新</span>
<span class="article-read-time">⏱ 5 分钟</span>
</div>
<h1 class="article-title" style="font-size:clamp(24px,4vw,34px);">{config["h1"]}</h1>
<p class="article-excerpt">{config["excerpt"]}</p>
<div class="article-section">
<h3 class="article-section-title">📌 本文核心内容</h3>
<div style="background:#f0fdf4;border-radius:10px;padding:16px;margin:12px 0;">
<p>{config["intro"]}</p>
<ul style="margin:12px 0 0;padding-left:20px;">
<li>✅ 多个机场实测对比</li>
<li>✅ 性价比和体验评估</li>
<li>✅ 适用场景和推荐指数</li>
<li>✅ 配置教程和常见问题</li>
</ul>
</div>
</div>
</div>
<div class="article-callout callout-blue">
<span class="callout-icon">💡</span>
<div>
<strong>快速推荐</strong><br/>
                本页对比的机场均经过长期监控筛选。建议先月付试用，满意后再考虑年付。备用一个机场，主力出问题时可立即切换。
              </div>
</div>
</div>
<div style="margin:28px 0 0;padding:20px 22px;background:var(--bg-section);border:1px solid var(--border);border-radius:12px;">
<div style="font-size:15px;font-weight:800;color:var(--text-primary);margin-bottom:14px;">🔗 相关推荐页面</div>
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;">
<a href="index.html" onmouseout="this.style.borderColor='';this.style.boxShadow=''" onmouseover="this.style.borderColor='#2563eb';this.style.boxShadow='0 4px 12px rgba(37,99,235,.1)'" style="display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--border);border-radius:10px;padding:14px 16px;text-decoration:none;transition:all .15s;">
<span style="font-size:28px;line-height:1;">🏆</span>
<div style="flex:1;min-width:0;">
<div style="font-size:14px;font-weight:700;color:var(--text-primary);">机场推荐首页</div>
<div style="font-size:12px;color:var(--text-muted);margin-top:2px;">完整排名 · 全对比</div>
</div>
<svg fill="none" height="16" viewbox="0 0 16 16" width="16"><path d="M6 4l4 4-4 4" stroke="#94a3b8" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5"></path></svg>
</a>
<a href="2027-jichang-tuijian.html" onmouseout="this.style.borderColor='';this.style.boxShadow=''" onmouseover="this.style.borderColor='#2563eb';this.style.boxShadow='0 4px 12px rgba(37,99,235,.1)'" style="display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--border);border-radius:10px;padding:14px 16px;text-decoration:none;transition:all .15s;">
<span style="font-size:28px;line-height:1;">📊</span>
<div style="flex:1;min-width:0;">
<div style="font-size:14px;font-weight:700;color:var(--text-primary);">2027机场推荐</div>
<div style="font-size:12px;color:var(--text-muted);margin-top:2px;">最新排行 · 年终特推</div>
</div>
<svg fill="none" height="16" viewbox="0 0 16 16" width="16"><path d="M6 4l4 4-4 4" stroke="#94a3b8" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5"></path></svg>
</a>
</div>
</div>
<div class="art-nav-links">
<a href="index.html#article">← 返回推荐列表</a>
<a href="faq.html">常见问题 →</a>
</div>
</main>
<script>
    function toggleFaq(el) {{
      const item = el.closest('.faq-item');
      const answer = item.querySelector('.faq-a');
      if (item.classList.contains('open')) {{
        item.classList.remove('open'); answer.style.maxHeight = null;
      }} else {{
        document.querySelectorAll('.faq-item.open').forEach(o => {{ o.classList.remove('open'); o.querySelector('.faq-a').style.maxHeight = null; }});
        item.classList.add('open'); answer.style.maxHeight = answer.scrollHeight + 'px';
      }}
    }}
  </script>
<footer class="footer">
<div class="container">
<p>© 2026 SpeedRank. 基于真实监控数据的机场测评平台.</p>
</div>
</footer>
</body>
</html>'''

def main():
    created = 0
    for filename, config in PAGES_CONFIG.items():
        if os.path.exists(filename):
            print(f"⏭  {filename} 已存在，跳过")
            continue

        html = build_page_html(config)
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html)

        size = len(html)
        print(f"✅ {filename} 创建成功（{size} 字节）")
        created += 1

    print(f"\n📊 结果：创建 {created} / {len(PAGES_CONFIG)} 个页面")

if __name__ == "__main__":
    main()
