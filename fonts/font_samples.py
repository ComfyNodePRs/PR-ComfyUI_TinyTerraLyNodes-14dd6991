#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字体效果预览工具
Font Effect Preview Tool
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

def create_font_sample(font_path, font_size=48, text="示例文本 Sample Text 123"):
    """创建字体样本图片"""
    try:
        font = ImageFont.truetype(font_path, font_size)
    except:
        print(f"❌ 无法加载字体: {font_path}")
        return None
    
    # 创建临时图像来测量文本尺寸
    temp_img = Image.new('RGB', (1, 1), 'white')
    temp_draw = ImageDraw.Draw(temp_img)
    
    try:
        bbox = temp_draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
    except:
        try:
            text_width, text_height = temp_draw.textsize(text, font=font)
        except:
            text_width = len(text) * font_size // 2
            text_height = font_size
    
    # 创建样本图像
    img_width = max(text_width + 40, 400)
    img_height = text_height + 100
    
    img = Image.new('RGB', (img_width, img_height), 'white')
    draw = ImageDraw.Draw(img)
    
    # 绘制字体名称
    font_name = Path(font_path).stem
    try:
        title_font = ImageFont.truetype(font_path, 24)
    except:
        title_font = font
    
    draw.text((20, 20), f"字体: {font_name}", fill='gray', font=title_font)
    
    # 绘制示例文本
    text_x = (img_width - text_width) // 2
    text_y = 60
    draw.text((text_x, text_y), text, fill='black', font=font)
    
    return img

def preview_all_fonts():
    """预览所有配置的字体"""
    import json
    
    config_path = Path(__file__).parent / "font_config.json"
    if not config_path.exists():
        print("❌ 字体配置文件不存在")
        return
    
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    samples_dir = Path(__file__).parent / "samples"
    samples_dir.mkdir(exist_ok=True)
    
    # 预览中文字体
    print("📝 生成中文字体样本...")
    for font_name, font_info in config.get("chinese_fonts", {}).items():
        paths = font_info.get("paths", [])
        for font_path in paths:
            if os.path.exists(font_path):
                sample = create_font_sample(
                    font_path, 
                    48, 
                    f"{font_name} - 你好啊"
                )
                if sample:
                    output_path = samples_dir / f"chinese_{font_name}.png"
                    sample.save(output_path)
                    print(f"✅ 已生成: {output_path}")
                break
    
    # 预览英文字体
    print("📝 生成英文字体样本...")
    for font_name, font_info in config.get("english_fonts", {}).items():
        paths = font_info.get("paths", [])
        for font_path in paths:
            if os.path.exists(font_path):
                sample = create_font_sample(
                    font_path, 
                    48, 
                    f"{font_name} - Times New Roman Sample 12345"
                )
                if sample:
                    output_path = samples_dir / f"english_{font_name.replace(' ', '_')}.png"
                    sample.save(output_path)
                    print(f"✅ 已生成: {output_path}")
                break
    
    print(f"\n🎨 所有字体样本已保存到: {samples_dir}")

def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("""
🎨 字体预览工具 Font Preview Tool

用法 Usage:
  python font_samples.py preview               # 预览所有字体
  python font_samples.py sample <字体路径>     # 生成单个字体样本

示例 Examples:
  python font_samples.py preview
  python font_samples.py sample C:/Windows/Fonts/simfang.ttf
        """)
        return
    
    command = sys.argv[1].lower()
    
    if command == "preview":
        preview_all_fonts()
    
    elif command == "sample":
        if len(sys.argv) < 3:
            print("❌ 缺少参数: sample <字体路径>")
            return
        
        font_path = sys.argv[2]
        sample = create_font_sample(font_path)
        if sample:
            output_path = f"sample_{Path(font_path).stem}.png"
            sample.save(output_path)
            print(f"✅ 字体样本已保存: {output_path}")
    
    else:
        print(f"❌ 未知命令: {command}")

if __name__ == "__main__":
    main()