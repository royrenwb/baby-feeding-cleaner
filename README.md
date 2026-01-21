# 🍼 Baby Feeding Data Cleaner

一个智能的宝宝喂养数据清洗工具，从微信聊天记录中自动提取、清洗并标准化喂养数据，用于后续的数据分析和可视化。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

[English](#english) | [中文](#中文)

---

## 中文

### ✨ 特性

- 🤖 **智能识别**：理解多种口语化表达方式（"喝奶140"、"140ml"、"二百毫升"等）
- 🔍 **自动提取**：自动识别日期、时间、奶量、奶类型、药物备注等信息
- 🧹 **智能清洗**：自动去重、数据验证、格式标准化
- 📊 **多格式输出**：同时生成 CSV（Excel 可打开）和 JSON（Web 应用可用）格式
- ⚡ **命令行友好**：支持灵活的命令行参数，易于集成到工作流
- 📈 **统计分析**：自动计算并展示关键统计指标

### 🎯 使用场景

- 👶 记录和分析宝宝的喂养规律
- 📱 从微信聊天记录中提取喂养数据
- 📊 为数据可视化准备标准化数据
- 🏥 为儿科医生提供详细的喂养记录

### 🚀 快速开始

#### 安装

```bash
# 克隆仓库
git clone https://github.com/你的用户名/baby-feeding-cleaner.git
cd baby-feeding-cleaner

# 确保 Python 3.8+ 已安装
python3 --version
```

#### 基本使用

```bash
# 最简单的用法（输出到输入文件所在目录）
python3 scripts/extract_feeding_data.py --input 聊天记录.md

# 指定输出目录
python3 scripts/extract_feeding_data.py \
  --input 聊天记录.md \
  --output-dir ./output

# 自定义输出文件名
python3 scripts/extract_feeding_data.py \
  --input 聊天记录.md \
  --output-dir ./output \
  --csv-name "2024年1月喂养记录.csv" \
  --json-name "2024年1月喂养记录.json"
```

### 📋 输入格式

脚本接受微信聊天记录导出的 Markdown 格式文件：

```markdown
#### 2025-07-21

**01:09:20 妈妈**: 1：08 喝完奶 140

**05:35:35 妈妈**: 5 点 30 喝完奶 140ml

**09:18:10 爸爸**: 09:17 喝完奶粉 140ml
```

### 📤 输出格式

#### CSV 格式
```csv
日期,时间,奶量(ml),奶类型,奶粉段数,备注,时间段
2025-07-21,01:08,140,奶粉,,,夜间
2025-07-21,05:35,140,奶粉,,,夜间
2025-07-21,09:17,140,奶粉,,,白天
```

#### JSON 格式
```json
[
  {
    "date": "2025-07-21",
    "time": "01:08",
    "amount": 140,
    "type": "奶粉",
    "stage": "",
    "note": "",
    "time_period": "夜间"
  }
]
```

### 🎨 识别能力

脚本能够智能识别以下信息：

| 信息类型 | 识别示例 |
|---------|---------|
| **时间** | "8:30"、"8点30"、"8：30分" |
| **奶量** | "140"、"140ml"、"140毫升"、"二百毫升" |
| **奶类型** | 奶粉、母乳、无乳糖奶粉 |
| **奶粉段数** | "2段"、"3段奶粉" |
| **药物备注** | 消旋、地衣、头孢 |
| **时间段** | 白天（6:00-22:00）、夜间（22:00-6:00） |

### 📊 统计信息

脚本运行后会自动输出：

- ✅ 总记录数和时间跨度
- ✅ 按奶类型统计
- ✅ 白天/夜间分布
- ✅ 平均单次奶量
- ✅ 前 5 条记录示例

示例输出：
```
📊 数据提取统计
==================================================
总记录数: 676
日期范围: 2025-07-21 到 2026-01-19
时间跨度: 134 天

按类型统计:
  - 奶粉: 490 次
  - 母乳: 2 次
  - 无乳糖奶粉: 184 次

按时间段统计:
  - 白天(6:00-22:00): 433 次
  - 夜间(22:00-6:00): 243 次

平均单次奶量: 141.6 ml
```

### 🔧 命令行参数

| 参数 | 简写 | 必需 | 说明 | 默认值 |
|------|------|------|------|--------|
| `--input` | `-i` | ✅ | 输入的聊天记录文件路径 | - |
| `--output-dir` | `-o` | ⭕ | 输出目录 | 输入文件所在目录 |
| `--csv-name` | - | ⭕ | CSV文件名 | 喂养记录_清洗版.csv |
| `--json-name` | - | ⭕ | JSON文件名 | 喂养记录_清洗版.json |
| `--help` | `-h` | ⭕ | 显示帮助信息 | - |

### 🎯 使用技巧

#### 增量更新

当有新的聊天记录时，建议导出完整的聊天记录（包含历史），脚本会自动去重：

```bash
python3 scripts/extract_feeding_data.py \
  --input 完整聊天记录.md \
  --output-dir ./data
```

#### 与 Claude Code Skills 集成

将此项目复制到 Claude Code skills 目录：

```bash
cp -r baby-feeding-cleaner ~/.claude/skills/
```

然后在 Claude 中使用：
```
"使用 baby-feeding-cleaner skill 清洗这个文件"
```

### 🤝 贡献

欢迎贡献！请随意提交 Pull Request。

主要贡献方向：
- 🌍 支持更多语言
- 📱 支持更多聊天平台（钉钉、企业微信等）
- 🎨 改进数据识别算法
- 📊 添加更多统计维度

### 📄 许可证

[MIT License](LICENSE)

### 🙏 致谢

本项目使用 Claude Code 和 Claude Sonnet 4.5 创建。

---

## English

### ✨ Features

- 🤖 **Smart Recognition**: Understands various colloquial expressions
- 🔍 **Auto Extraction**: Automatically identifies date, time, amount, milk type, etc.
- 🧹 **Smart Cleaning**: Auto deduplication, data validation, format standardization
- 📊 **Multi-format Output**: Generates both CSV (Excel-compatible) and JSON formats
- ⚡ **CLI Friendly**: Flexible command-line parameters, easy workflow integration
- 📈 **Statistical Analysis**: Automatic calculation and display of key metrics

### 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/your-username/baby-feeding-cleaner.git
cd baby-feeding-cleaner

# Basic usage
python3 scripts/extract_feeding_data.py --input chat_records.md
```

### 📋 Input Format

Accepts WeChat chat records exported in Markdown format:

```markdown
#### 2025-07-21

**01:09:20 Mom**: 1:08 finished feeding 140ml

**05:35:35 Mom**: 5:30 finished feeding 140ml
```

### 📤 Output Format

**CSV Format** (Excel-compatible):
```csv
Date,Time,Amount(ml),Type,Stage,Note,Period
2025-07-21,01:08,140,Formula,,,Night
2025-07-21,05:35,140,Formula,,,Night
```

**JSON Format** (Web app ready):
```json
[
  {
    "date": "2025-07-21",
    "time": "01:08",
    "amount": 140,
    "type": "Formula",
    "stage": "",
    "note": "",
    "time_period": "Night"
  }
]
```

### 🔧 Command Line Options

| Option | Short | Required | Description | Default |
|--------|-------|----------|-------------|---------|
| `--input` | `-i` | ✅ | Input chat record file path | - |
| `--output-dir` | `-o` | ⭕ | Output directory | Input file directory |
| `--csv-name` | - | ⭕ | CSV output filename | 喂养记录_清洗版.csv |
| `--json-name` | - | ⭕ | JSON output filename | 喂养记录_清洗版.json |

### 🤝 Contributing

Contributions are welcome! Feel free to submit Pull Requests.

### 📄 License

[MIT License](LICENSE)

---

## 📞 Contact

- Issues: [GitHub Issues](https://github.com/your-username/baby-feeding-cleaner/issues)
- Email: royrenwb@gmail.com

---

Made with ❤️ for parents tracking their baby's feeding journey
