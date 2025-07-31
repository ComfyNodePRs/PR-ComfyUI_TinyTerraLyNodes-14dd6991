# TinyTerraLyNodes Changelog

## Version 2.0.7 Enhanced by Ly-a11

### 🎨 Major New Features

#### Advanced Font System
- **Smart Language Detection**: Automatically detects Chinese/English text and applies appropriate fonts
- **High-Quality Rendering**: 2x supersampling anti-aliasing eliminates text blur
- **Dual Font Support**: 
  - Chinese: 方正仿宋 (FangSong), 微软雅黑 (Microsoft YaHei), 宋体 (SimSun), 黑体 (SimHei)
  - English: Times New Roman, Arial, Calibri, Consolas
- **Cross-Platform Compatibility**: Windows, macOS, and Linux font paths
- **Extensible Configuration**: JSON-based font management system

#### Enhanced User Interface
- **Independent Font Size Controls**: Separate controls for X, Y, and Z axis labels
- **Perfect Layout**: Complete border alignment and centering for all configurations
- **Clean Text Display**: Automatic removal of file extensions (.safetensors, .ckpt, etc.)
- **Unified Styling**: Consistent font sizes for professional appearance

#### Developer Tools
- **Font Management CLI**: `fonts/install_fonts.py` for easy font installation
- **Font Preview System**: `fonts/font_samples.py` for generating font samples
- **Comprehensive Documentation**: Detailed setup and customization guides

### 🔧 Technical Improvements

#### Rendering Quality
- 2x supersampling with LANCZOS resampling for sharp text
- Improved color contrast (black text on white background by default)
- Better text positioning and alignment algorithms

#### Font Loading System
- Multi-path font fallback system
- Automatic system font detection
- Bundled font support for guaranteed compatibility
- Error handling and graceful degradation

#### Configuration Management
- `fonts/font_config.json`: Central font configuration
- `fonts/README.md`: Complete setup and customization guide
- `fonts/install_fonts.py`: Command-line font management tool
- `fonts/font_samples.py`: Font preview generation tool

### 🌐 Internationalization
- Chinese language support with proper font rendering
- Mixed Chinese-English text handling
- Unicode character support
- Cultural typography considerations (Chinese calligraphy fonts)

### 📝 Documentation
- Updated README with contributor credits
- Comprehensive font system documentation
- Installation and usage guides
- Troubleshooting and FAQ sections

### 🚀 Performance
- Optimized font loading with caching
- Efficient text measurement algorithms
- Reduced memory usage in font rendering
- Faster startup with smart font detection

### 🎯 User Experience
- Intuitive font selection in advPlot images node
- Real-time font preview capabilities
- Clear error messages and fallback handling
- Seamless upgrade path from original version

---

**Contributors:**
- Original Development: [TinyTerra](https://github.com/TinyTerra)
- Enhanced Features: [Ly-a11](https://github.com/Ly-a11)

**Support the Original Author:** [Buy TinyTerra a Coffee](https://buymeacoffee.com/tinyterra)