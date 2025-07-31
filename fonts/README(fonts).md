# 字体配置说明 / Font Configuration Guide

## 概述 / Overview

本字体系统支持中英文分离渲染，提供高质量的文本显示效果。您可以轻松添加、删除或修改字体配置。

This font system supports separate Chinese and English rendering with high-quality text display. You can easily add, remove, or modify font configurations.

## 配置文件结构 / Configuration File Structure

字体配置位于 `fonts/font_config.json` 文件中：

```json
{
  "chinese_fonts": {
    "字体名称": {
      "name": "显示名称",
      "paths": ["字体文件路径1", "字体文件路径2"],
      "fallback": "备用字体路径"
    }
  },
  "english_fonts": {
    "Font Name": {
      "name": "Display Name", 
      "paths": ["font/file/path1", "font/file/path2"],
      "fallback": "fallback/font/path"
    }
  }
}
```

## 如何添加新字体 / How to Add New Fonts

### 1. 准备字体文件 / Prepare Font Files

将字体文件放置在以下位置之一：
- 系统字体目录（Windows: `C:/Windows/Fonts/`）
- 插件字体目录（`fonts/` 文件夹）
- 自定义路径

### 2. 修改配置文件 / Modify Configuration File

在 `font_config.json` 中添加新字体：

#### 添加中文字体示例：
```json
"楷体": {
  "name": "楷体",
  "paths": [
    "C:/Windows/Fonts/simkai.ttf",
    "/System/Library/Fonts/Kaiti.ttc"
  ],
  "fallback": "C:/Windows/Fonts/simsun.ttc"
}
```

#### 添加英文字体示例：
```json
"Helvetica": {
  "name": "Helvetica",
  "paths": [
    "C:/Windows/Fonts/helvetica.ttf",
    "/System/Library/Fonts/Helvetica.ttc"
  ],
  "fallback": "C:/Windows/Fonts/arial.ttf"
}
```

### 3. 字体文件路径说明 / Font File Path Guidelines

- **Windows**: `C:/Windows/Fonts/字体文件名.ttf`
- **macOS**: `/System/Library/Fonts/字体文件名.ttc`
- **Linux**: `/usr/share/fonts/truetype/字体目录/字体文件名.ttf`
- **相对路径**: `fonts/字体文件名.ttf` (插件目录下)

## 系统支持的字体格式 / Supported Font Formats

- `.ttf` - TrueType Font
- `.ttc` - TrueType Collection 
- `.otf` - OpenType Font

## 字体渲染质量优化 / Font Rendering Quality Optimization

本系统包含以下优化功能：

1. **2倍超采样抗锯齿** - 消除文字边缘锯齿
2. **智能语言检测** - 自动选择合适的中英文字体
3. **多级fallback机制** - 确保字体总能正确加载
4. **高质量缩放** - 使用LANCZOS算法保证清晰度

## 删除字体 / Remove Fonts

从 `font_config.json` 中删除对应的字体配置项即可。

## 推荐字体 / Recommended Fonts

### 中文字体 / Chinese Fonts
- **方正仿宋** - 经典书法风格
- **微软雅黑** - 现代无衬线
- **宋体** - 传统印刷体
- **黑体** - 粗体无衬线

### 英文字体 / English Fonts  
- **Times New Roman** - 经典衬线体
- **Arial** - 现代无衬线
- **Calibri** - 微软现代字体
- **Consolas** - 等宽编程字体

## 故障排除 / Troubleshooting

### 字体不显示 / Font Not Displaying
1. 检查字体文件路径是否正确
2. 确认字体文件存在且可访问
3. 检查字体文件格式是否支持
4. 查看fallback字体是否可用

### 中文显示为方块 / Chinese Characters Show as Squares
1. 确认选择的字体支持中文字符
2. 检查系统是否安装中文字体
3. 尝试使用系统默认中文字体

### 字体模糊 / Font Blurry
1. 确认已启用高质量渲染
2. 检查字体大小设置是否合适
3. 尝试其他字体文件

## 自定义扩展 / Custom Extensions

如需添加特殊字体或自定义功能，可以：

1. 将字体文件放入 `fonts/` 目录
2. 在配置文件中添加相应条目
3. 重启ComfyUI使配置生效

## 技术细节 / Technical Details

- **语言检测阈值**: 中文字符占比>30%认为是中文文本
- **超采样倍数**: 2倍（可在代码中调整）
- **缩放算法**: LANCZOS高质量重采样
- **配置编码**: UTF-8

---

如有问题或建议，请通过GitHub Issues反馈。
For questions or suggestions, please feedback via GitHub Issues.