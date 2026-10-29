#!/usr/bin/env python3
"""
本地 SEO 强化 - 百度站长工具提交
为国内搜索引擎(百度、360、搜狗)生成提交脚本
"""
import json
import glob
from datetime import datetime

def generate_baidu_urls():
    """生成百度站长平台URL列表"""
    base_url = "https://jichangspeed.com"
    html_files = glob.glob('*.html')

    urls = [f"{base_url}/{f}" for f in sorted(html_files)]

    return urls

def create_baidu_submission_script():
    """创建百度主动推送脚本"""
    urls = generate_baidu_urls()

    script = f'''#!/bin/bash
# 百度站长平台主动推送脚本
# 使用方法:
# 1. 在百度站长平台获取推送接口的token
# 2. 替换下面的 YOUR_BAIDU_TOKEN
# 3. 运行: bash submit_to_baidu.sh

SITE="jichangspeed.com"
TOKEN="YOUR_BAIDU_TOKEN"  # 替换为你的token

# 要推送的URL列表
urls=(
{chr(10).join(f'  "{url}"' for url in urls[:20])}
)

echo "🚀 开始向百度推送URL..."

for url in "${{urls[@]}}"; do
  curl -H 'Content-Type:text/plain' \\
    --data-binary "$url" \\
    "http://data.zz.baidu.com/urls?site=$SITE&token=$TOKEN"
  echo ""
  sleep 1  # 避免请求过快
done

echo "✅ 推送完成!"
echo "📊 请前往百度站长平台查看收录情况"
echo "   https://ziyuan.baidu.com/"
'''

    with open('submit_to_baidu.sh', 'w', encoding='utf-8') as f:
        f.write(script)

    print("✅ 创建 submit_to_baidu.sh")

def create_360_submission_script():
    """创建360站长平台提交脚本"""
    urls = generate_baidu_urls()

    script = f'''#!/bin/bash
# 360站长平台sitemap提交脚本
# 360站长平台: http://zhanzhang.so.com/

echo "🚀 360站长平台提交指南"
echo ""
echo "1. 访问 http://zhanzhang.so.com/"
echo "2. 添加网站并验证"
echo "3. 数据提交 > Sitemap提交"
echo "4. 提交以下URL:"
echo ""
echo "   https://jichangspeed.com/sitemap.xml"
echo ""
echo "✅ 提交后等待360抓取收录"
'''

    with open('submit_to_360.sh', 'w', encoding='utf-8') as f:
        f.write(script)

    print("✅ 创建 submit_to_360.sh")

def create_sogou_submission_script():
    """创建搜狗站长平台提交脚本"""
    script = '''#!/bin/bash
# 搜狗站长平台提交脚本
# 搜狗站长平台: http://zhanzhang.sogou.com/

echo "🚀 搜狗站长平台提交指南"
echo ""
echo "1. 访问 http://zhanzhang.sogou.com/"
echo "2. 添加网站并验证"
echo "3. 网址提交 > sitemap提交"
echo "4. 提交以下URL:"
echo ""
echo "   https://jichangspeed.com/sitemap.xml"
echo ""
echo "✅ 提交后等待搜狗抓取收录"
'''

    with open('submit_to_sogou.sh', 'w', encoding='utf-8') as f:
        f.write(script)

    print("✅ 创建 submit_to_sogou.sh")

def create_local_seo_guide():
    """创建本地SEO优化指南"""
    guide = f'''# 本地 SEO 优化指南

## 🎯 国内搜索引擎提交

### 1. 百度站长平台 (优先级: ⭐⭐⭐⭐⭐)

**网址**: https://ziyuan.baidu.com/

**提交步骤**:
1. 注册并登录百度站长平台
2. 添加网站: jichangspeed.com
3. 验证网站所有权 (HTML标签验证或文件验证)
4. 链接提交 > 主动推送
5. 获取推送接口的token
6. 运行脚本: `bash submit_to_baidu.sh`

**重要功能**:
- 主动推送: 新内容快速收录
- Sitemap提交: 批量提交URL
- 抓取诊断: 检查抓取问题
- 索引量查询: 查看收录情况

---

### 2. 360站长平台 (优先级: ⭐⭐⭐)

**网址**: http://zhanzhang.so.com/

**提交步骤**:
1. 注册并登录360站长平台
2. 添加网站并验证
3. 数据提交 > Sitemap提交
4. 提交: `https://jichangspeed.com/sitemap.xml`

---

### 3. 搜狗站长平台 (优先级: ⭐⭐⭐)

**网址**: http://zhanzhang.sogou.com/

**提交步骤**:
1. 注册并登录搜狗站长平台
2. 添加网站并验证
3. 网址提交 > sitemap提交
4. 提交: `https://jichangspeed.com/sitemap.xml`

---

### 4. 神马搜索 (优先级: ⭐⭐)

**网址**: https://zhanzhang.sm.cn/

**说明**: 神马是移动搜索引擎,主要用于UC浏览器

---

### 5. 头条搜索 (优先级: ⭐⭐)

**网址**: https://zhanzhang.toutiao.com/

**说明**: 今日头条的搜索引擎

---

## 📊 提交后的监控

### 百度
- 每周检查索引量变化
- 关注抓取频次和抓取异常
- 查看搜索关键词和展现量

### 检查收录
```bash
# 百度
site:jichangspeed.com

# Google (对比)
site:jichangspeed.com
```

---

## 💡 优化建议

1. **定期更新内容**
   - 每周至少更新1-2篇文章
   - 更新后立即提交到百度

2. **优化移动端**
   - 百度移动优先索引
   - 确保移动端体验良好

3. **提升页面速度**
   - 百度会考虑页面加载速度
   - 使用CDN加速

4. **内容质量**
   - 原创高质量内容
   - 避免采集和重复内容

5. **用户体验**
   - 降低跳出率
   - 提升停留时间

---

## 📈 预期效果

- **1-2周**: 百度开始收录主要页面
- **1个月**: 收录50%+页面
- **3个月**: 长尾关键词开始有排名
- **6个月**: 核心关键词进入前3页

---

## 🛠️ 可用脚本

- `submit_to_baidu.sh` - 百度主动推送
- `submit_to_360.sh` - 360提交指南
- `submit_to_sogou.sh` - 搜狗提交指南

---

**创建时间**: {datetime.now().strftime("%Y-%m-%d")}
**总页面数**: {len(glob.glob("*.html"))} 个
'''

    with open('LOCAL_SEO_GUIDE.md', 'w', encoding='utf-8') as f:
        f.write(guide)

    print("✅ 创建 LOCAL_SEO_GUIDE.md")

def main():
    from datetime import datetime

    print("🚀 本地 SEO 强化 - 国内搜索引擎优化\n")

    # 创建提交脚本
    create_baidu_submission_script()
    create_360_submission_script()
    create_sogou_submission_script()
    create_local_seo_guide()

    print("\n" + "="*60)
    print("📊 本地 SEO 工具创建完成")
    print("="*60)

    urls = generate_baidu_urls()
    print(f"\n📄 网站页面总数: {len(urls)} 个")

    print("\n📋 下一步操作:")
    print("   1. 阅读 LOCAL_SEO_GUIDE.md 了解详细步骤")
    print("   2. 在百度站长平台添加并验证网站")
    print("   3. 获取推送token后编辑 submit_to_baidu.sh")
    print("   4. 运行 bash submit_to_baidu.sh 提交URL")
    print("   5. 手动提交 sitemap.xml 到360和搜狗")

    print("\n📈 预期效果:")
    print("   • 提升百度/360/搜狗收录")
    print("   • 覆盖国内主流搜索引擎")
    print("   • 获得更多中文用户流量")
    print("   • 长尾词在国内搜索引擎排名")

if __name__ == '__main__':
    main()
