#!/bin/bash
# 百度站长平台主动推送脚本
# 使用方法:
# 1. 在百度站长平台获取推送接口的token
# 2. 替换下面的 YOUR_BAIDU_TOKEN
# 3. 运行: bash submit_to_baidu.sh

SITE="jichangspeed.com"
TOKEN="YOUR_BAIDU_TOKEN"  # 替换为你的token

# 要推送的URL列表
urls=(
  "https://jichangspeed.com/airport.html"
  "https://jichangspeed.com/airport14-jichang-pingce.html"
  "https://jichangspeed.com/airport15-jichang-pingce.html"
  "https://jichangspeed.com/airport16-jichang-pingce.html"
  "https://jichangspeed.com/airport17-jichang-pingce.html"
  "https://jichangspeed.com/airport18-jichang-pingce.html"
  "https://jichangspeed.com/airport19-jichang-pingce.html"
  "https://jichangspeed.com/airport20-jichang-pingce.html"
  "https://jichangspeed.com/airport21-jichang-pingce.html"
  "https://jichangspeed.com/airport22-jichang-pingce.html"
  "https://jichangspeed.com/airport23-jichang-pingce.html"
  "https://jichangspeed.com/airport24-jichang-pingce.html"
  "https://jichangspeed.com/airport25-jichang-pingce.html"
  "https://jichangspeed.com/airport26-jichang-pingce.html"
  "https://jichangspeed.com/airport27-jichang-pingce.html"
  "https://jichangspeed.com/airport28-jichang-pingce.html"
  "https://jichangspeed.com/airport29-jichang-pingce.html"
  "https://jichangspeed.com/airport30-jichang-pingce.html"
  "https://jichangspeed.com/baoyun-jichang-pingce.html"
  "https://jichangspeed.com/blog-chatgpt-jichang.html"
)

echo "🚀 开始向百度推送URL..."

for url in "${urls[@]}"; do
  curl -H 'Content-Type:text/plain' \
    --data-binary "$url" \
    "http://data.zz.baidu.com/urls?site=$SITE&token=$TOKEN"
  echo ""
  sleep 1  # 避免请求过快
done

echo "✅ 推送完成!"
echo "📊 请前往百度站长平台查看收录情况"
echo "   https://ziyuan.baidu.com/"
