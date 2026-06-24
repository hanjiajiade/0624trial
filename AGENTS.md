# AGENTS.md - Alacritty Terminal Configuration

## Repository Overview
This is a minimal Alacritty terminal emulator setup with a portable executable and configuration file.

## Key Files
- `Alacritty-v0.17.0-portable.exe` - The terminal emulator executable
- `alacritty.toml` - Main configuration file

## Configuration Details
The terminal is configured with:
- **Window**: 10px padding, full decorations
- **Font**: 12pt size, Microsoft YaHei family
- **Shell**: PowerShell (powershell.exe)

## Usage
- Run the terminal directly from the executable
- Configuration is automatically loaded from alacritty.toml
- No build system or dependencies required

## OpenCode - 讯飞星辰 Maas 模型配置

### Qwen3.6-35B-A3B 配置
- **Provider**: xfyun (`@ai-sdk/openai-compatible`)
- **OpenAI 兼容接口**: `https://maas-api.cn-huabei-1.xf-yun.com/v2`
- **模型 ID**: `xopqwen36v35b`（对应 Qwen3.6-35B-A3B）
- **API Key**: `984b96c5fd0781e4081e2d1709be6cd0:ZjkwZWFlMTVlN2FkYzg4MTIzMzFmYTkz`
- **绑定应用ID**: `71c62504`