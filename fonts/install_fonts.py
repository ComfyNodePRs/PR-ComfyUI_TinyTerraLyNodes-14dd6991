#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字体安装和管理工具
Font Installation and Management Tool
"""

import os
import sys
import json
import shutil
from pathlib import Path

def get_font_config_path():
    """获取字体配置文件路径"""
    return Path(__file__).parent / "font_config.json"

def load_font_config():
    """加载字体配置"""
    config_path = get_font_config_path()
    if config_path.exists():
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {
        "chinese_fonts": {},
        "english_fonts": {},
        "default_settings": {
            "chinese_font": "微软雅黑",
            "english_font": "Times New Roman"
        }
    }

def save_font_config(config):
    """保存字体配置"""
    config_path = get_font_config_path()
    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)

def install_font_file(font_file_path, font_name, is_chinese=True):
    """安装字体文件到插件目录"""
    fonts_dir = Path(__file__).parent
    font_file = Path(font_file_path)
    
    if not font_file.exists():
        print(f"❌ 字体文件不存在: {font_file_path}")
        return False
    
    # 复制字体文件到fonts目录
    target_path = fonts_dir / font_file.name
    try:
        shutil.copy2(font_file, target_path)
        print(f"✅ 字体文件已复制到: {target_path}")
    except Exception as e:
        print(f"❌ 复制字体文件失败: {e}")
        return False
    
    # 更新配置文件
    config = load_font_config()
    font_category = "chinese_fonts" if is_chinese else "english_fonts"
    
    config[font_category][font_name] = {
        "name": font_name,
        "paths": [str(target_path)],
        "fallback": str(target_path)
    }
    
    save_font_config(config)
    print(f"✅ 字体 '{font_name}' 已添加到配置")
    return True

def remove_font(font_name, is_chinese=True):
    """从配置中移除字体"""
    config = load_font_config()
    font_category = "chinese_fonts" if is_chinese else "english_fonts"
    
    if font_name in config[font_category]:
        del config[font_category][font_name]
        save_font_config(config)
        print(f"✅ 字体 '{font_name}' 已从配置中移除")
        return True
    else:
        print(f"❌ 字体 '{font_name}' 不存在于配置中")
        return False

def list_fonts():
    """列出所有已配置的字体"""
    config = load_font_config()
    
    print("\n📝 已配置的中文字体:")
    for font_name, font_info in config.get("chinese_fonts", {}).items():
        print(f"  • {font_name}")
        for path in font_info.get("paths", []):
            exists = "✅" if os.path.exists(path) else "❌"
            print(f"    {exists} {path}")
    
    print("\n📝 已配置的英文字体:")
    for font_name, font_info in config.get("english_fonts", {}).items():
        print(f"  • {font_name}")
        for path in font_info.get("paths", []):
            exists = "✅" if os.path.exists(path) else "❌"
            print(f"    {exists} {path}")

def add_system_font(font_name, system_paths, is_chinese=True):
    """添加系统字体到配置"""
    config = load_font_config()
    font_category = "chinese_fonts" if is_chinese else "english_fonts"
    
    # 验证至少有一个路径存在
    valid_paths = [path for path in system_paths if os.path.exists(path)]
    if not valid_paths:
        print(f"❌ 所有指定的字体路径都不存在")
        return False
    
    config[font_category][font_name] = {
        "name": font_name,
        "paths": system_paths,
        "fallback": valid_paths[0]
    }
    
    save_font_config(config)
    print(f"✅ 系统字体 '{font_name}' 已添加到配置")
    print(f"   有效路径: {valid_paths}")
    return True

def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("""
🎨 字体管理工具 Font Management Tool

用法 Usage:
  python install_fonts.py list                           # 列出所有字体
  python install_fonts.py install <文件路径> <字体名> [c|e]  # 安装字体文件
  python install_fonts.py remove <字体名> [c|e]           # 移除字体
  python install_fonts.py system <字体名> <路径1,路径2> [c|e] # 添加系统字体

参数说明:
  c = 中文字体 (默认)
  e = 英文字体

示例 Examples:
  python install_fonts.py list
  python install_fonts.py install ./SimSun.ttf 宋体 c
  python install_fonts.py system Arial "C:/Windows/Fonts/arial.ttf" e
  python install_fonts.py remove 宋体 c
        """)
        return
    
    command = sys.argv[1].lower()
    
    if command == "list":
        list_fonts()
    
    elif command == "install":
        if len(sys.argv) < 4:
            print("❌ 缺少参数: install <文件路径> <字体名> [c|e]")
            return
        
        font_file = sys.argv[2]
        font_name = sys.argv[3]
        is_chinese = len(sys.argv) < 5 or sys.argv[4].lower() != "e"
        
        install_font_file(font_file, font_name, is_chinese)
    
    elif command == "remove":
        if len(sys.argv) < 3:
            print("❌ 缺少参数: remove <字体名> [c|e]")
            return
        
        font_name = sys.argv[2]
        is_chinese = len(sys.argv) < 4 or sys.argv[3].lower() != "e"
        
        remove_font(font_name, is_chinese)
    
    elif command == "system":
        if len(sys.argv) < 4:
            print("❌ 缺少参数: system <字体名> <路径1,路径2> [c|e]")
            return
        
        font_name = sys.argv[2]
        paths = sys.argv[3].split(",")
        is_chinese = len(sys.argv) < 5 or sys.argv[4].lower() != "e"
        
        add_system_font(font_name, paths, is_chinese)
    
    else:
        print(f"❌ 未知命令: {command}")

if __name__ == "__main__":
    main()