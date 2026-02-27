#!/usr/bin/env python3
"""
艾瑞克農地評量工具 - 圖標生成腳本
自動生成 192x192 和 512x512 的 PNG 圖標
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_icon(size, filename):
    """生成圖標"""
    # 建立畫布
    img = Image.new('RGB', (size, size), color='white')
    draw = ImageDraw.Draw(img)
    
    # 背景漸層（簡化版：使用純色）
    bg_color = (102, 126, 234)  # #667eea
    draw.rectangle([(0, 0), (size, size)], fill=bg_color)
    
    # 繪製山的形狀
    mountain_color = (255, 255, 255, 80)  # 半透明白色
    mountain_points = [
        (size * 0.1, size * 0.7),
        (size * 0.3, size * 0.3),
        (size * 0.5, size * 0.5),
        (size * 0.7, size * 0.2),
        (size * 0.9, size * 0.7)
    ]
    
    # 由於 PIL 不直接支援半透明，我們用白色疊加
    overlay = Image.new('RGBA', (size, size), (255, 255, 255, 0))
    overlay_draw = ImageDraw.Draw(overlay)
    overlay_draw.polygon(mountain_points, fill=(255, 255, 255, 80))
    
    # 將 overlay 貼到主圖上
    img = img.convert('RGBA')
    img = Image.alpha_composite(img, overlay)
    
    # 繪製農田線條
    line_color = (255, 255, 255, 100)
    line_width = max(1, int(size * 0.02))
    for i in range(1, 4):
        y = size * (0.7 + i * 0.06)
        overlay_draw.line(
            [(size * 0.1, y), (size * 0.9, y)],
            fill=line_color,
            width=line_width
        )
    
    # 繪製打勾符號
    check_color = (255, 255, 255)
    check_width = max(2, int(size * 0.04))
    
    check_points = [
        (size * 0.3, size * 0.55),
        (size * 0.42, size * 0.67),
        (size * 0.7, size * 0.35)
    ]
    
    for i in range(len(check_points) - 1):
        draw.line(
            [check_points[i], check_points[i + 1]],
            fill=check_color,
            width=check_width
        )
    
    # 繪製文字
    try:
        # 嘗試使用系統字體
        font_size = int(size * 0.12)
        font = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", font_size)
    except:
        # 如果失敗，使用預設字體
        font = ImageFont.load_default()
    
    text = "農地"
    
    # 計算文字位置（置中）
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    text_x = (size - text_width) / 2
    text_y = size * 0.88 - text_height / 2
    
    draw.text((text_x, text_y), text, fill=(255, 255, 255), font=font)
    
    # 轉回 RGB 並儲存
    img = img.convert('RGB')
    img.save(filename, 'PNG')
    print(f"✅ 已生成：{filename}")

def main():
    """主程式"""
    print("🏞️ 艾瑞克農地評量工具 - 圖標生成器")
    print("=" * 50)
    print()
    
    # 確保在正確的目錄
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # 生成兩個尺寸的圖標
    create_icon(192, 'icon-192.png')
    create_icon(512, 'icon-512.png')
    
    print()
    print("=" * 50)
    print("🎉 圖標生成完成！")
    print()
    print("📁 檔案位置：")
    print(f"   {script_dir}/icon-192.png")
    print(f"   {script_dir}/icon-512.png")
    print()
    print("💡 下一步：")
    print("   1. App 已經可以使用了！")
    print("   2. 啟動伺服器：bash start-server.sh")
    print("   3. 用手機開啟測試")
    print()

if __name__ == '__main__':
    main()
