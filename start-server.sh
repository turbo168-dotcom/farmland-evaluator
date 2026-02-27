#!/bin/bash
# 艾瑞克農地評量工具 - 本地測試伺服器

echo "🏞️ 艾瑞克農地評量工具"
echo "━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📱 啟動本地伺服器..."
echo ""

# 獲取本機 IP
IP=$(/sbin/ifconfig | grep "inet " | grep -v 127.0.0.1 | awk '{print $2}' | head -1)

echo "✅ 伺服器已啟動！"
echo ""
echo "📲 請用手機瀏覽器開啟："
echo ""
echo "   http://$IP:8000"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "💡 提示："
echo "   • 確保手機和電腦在同一個 Wi-Fi"
echo "   • 開啟後可以「加入主畫面」"
echo "   • 按 Ctrl+C 停止伺服器"
echo ""

# 啟動 Python HTTP 伺服器
cd "$(dirname "$0")"
python3 -m http.server 8000