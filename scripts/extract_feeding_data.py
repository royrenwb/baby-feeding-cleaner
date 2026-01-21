#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
宝宝喂养记录提取脚本 - 增强版
从微信聊天记录中提取喂养数据，支持命令行参数
"""

import re
import json
import csv
import argparse
import os
from pathlib import Path
from typing import List, Dict, Optional

def smart_extract_feeding_records(file_path: str) -> List[Dict]:
    """智能提取喂养记录 - 宽松匹配"""

    feeding_records = []
    current_date = None

    date_pattern = re.compile(r'^#### (\d{4}-\d{2}-\d{2})$')

    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()

            # 检查日期
            date_match = date_pattern.match(line)
            if date_match:
                current_date = date_match.group(1)
                continue

            if not current_date:
                continue

            # 更宽松的匹配: 包含喝+数字
            if not ('喝' in line and re.search(r'\d{2,3}', line)):
                continue

            # 排除明显不相关的行
            if any(keyword in line for keyword in ['小红书', 'http', '视频', '图片', '链接']):
                continue

            # 提取时间
            time_match = re.search(r'(\d{1,2})[：:点]\s*(\d{0,2})\s*(?:分?)', line)
            if not time_match:
                # 尝试从消息时间戳提取
                timestamp_match = re.search(r'\*\*(\d{2}):(\d{2}):\d{2}', line)
                if timestamp_match:
                    time_match = timestamp_match

            if not time_match:
                continue

            hour = time_match.group(1).zfill(2)
            minute = time_match.group(2).zfill(2) if time_match.group(2) else '00'
            time = f"{hour}:{minute}"

            # 提取奶量 - 查找接近"喝"的数字
            amount_match = re.search(r'喝[^0-9]{0,10}(\d{2,3})(?:\s*ml|毫升)?', line)
            if not amount_match:
                # 尝试其他模式
                amount_match = re.search(r'(\d{2,3})\s*(?:ml|毫升)', line)

            if not amount_match:
                continue

            amount = int(amount_match.group(1))

            # 奶类型
            milk_type = '奶粉'
            if '母乳' in line:
                milk_type = '母乳'
            elif '无乳糖' in line:
                milk_type = '无乳糖奶粉'

            # 段数
            stage = ''
            stage_match = re.search(r'(\d)\s*段', line)
            if stage_match:
                stage = f"{stage_match.group(1)}段"

            # 备注
            note = ''
            if '药' in line or '消旋' in line or '地衣' in line or '头孢' in line or '孢' in line:
                note_parts = []
                if '消旋' in line:
                    note_parts.append('消旋')
                if '地衣' in line:
                    note_parts.append('地衣')
                if '头孢' in line or '孢' in line:
                    note_parts.append('头孢')
                if note_parts:
                    note = '加药: ' + '+'.join(note_parts)

            # 时间段
            hour_int = int(hour)
            time_period = '白天' if 6 <= hour_int < 22 else '夜间'

            record = {
                'date': current_date,
                'time': time,
                'amount': amount,
                'type': milk_type,
                'stage': stage,
                'note': note,
                'time_period': time_period
            }

            feeding_records.append(record)

    return feeding_records


def save_to_csv(records: List[Dict], output_path: str):
    """保存为CSV格式"""

    with open(output_path, 'w', encoding='utf-8-sig', newline='') as f:
        fieldnames = ['date', 'time', 'amount', 'type', 'stage', 'note', 'time_period']
        fieldnames_cn = ['日期', '时间', '奶量(ml)', '奶类型', '奶粉段数', '备注', '时间段']

        writer = csv.DictWriter(f, fieldnames=fieldnames)

        # 写入中文表头
        writer.writerow(dict(zip(fieldnames, fieldnames_cn)))

        # 写入数据
        for record in records:
            writer.writerow(record)

    print(f"✅ CSV文件已保存: {output_path}")


def save_to_json(records: List[Dict], output_path: str):
    """保存为JSON格式"""

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"✅ JSON文件已保存: {output_path}")


def print_statistics(records: List[Dict]):
    """打印统计信息"""

    print("\n" + "="*50)
    print("📊 数据提取统计")
    print("="*50)
    print(f"总记录数: {len(records)}")

    if records:
        dates = sorted(set(r['date'] for r in records))
        print(f"日期范围: {dates[0]} 到 {dates[-1]}")
        print(f"时间跨度: {len(dates)} 天")

        # 按类型统计
        types = {}
        for r in records:
            types[r['type']] = types.get(r['type'], 0) + 1
        print(f"\n按类型统计:")
        for t, count in types.items():
            print(f"  - {t}: {count} 次")

        # 按时间段统计
        day_count = sum(1 for r in records if r['time_period'] == '白天')
        night_count = sum(1 for r in records if r['time_period'] == '夜间')
        print(f"\n按时间段统计:")
        print(f"  - 白天(6:00-22:00): {day_count} 次")
        print(f"  - 夜间(22:00-6:00): {night_count} 次")

        # 平均奶量
        avg_amount = sum(r['amount'] for r in records) / len(records)
        print(f"\n平均单次奶量: {avg_amount:.1f} ml")

        print(f"\n前5条记录示例:")
        for i, record in enumerate(records[:5], 1):
            print(f"{i}. {record['date']} {record['time']} - {record['amount']}ml {record['type']}")


def main():
    """主函数"""

    # 解析命令行参数
    parser = argparse.ArgumentParser(
        description='从微信聊天记录中提取宝宝喂养数据',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  # 基本用法
  python3 extract_feeding_data.py --input 聊天记录.md

  # 指定输出目录
  python3 extract_feeding_data.py --input 聊天记录.md --output-dir /path/to/output

  # 自定义文件名
  python3 extract_feeding_data.py --input 聊天记录.md --csv-name 2026年1月.csv
        """
    )

    parser.add_argument(
        '--input', '-i',
        required=True,
        help='输入的聊天记录Markdown文件路径'
    )

    parser.add_argument(
        '--output-dir', '-o',
        default=None,
        help='输出文件的目录（默认为输入文件所在目录）'
    )

    parser.add_argument(
        '--csv-name',
        default='喂养记录_清洗版.csv',
        help='CSV输出文件名（默认: 喂养记录_清洗版.csv）'
    )

    parser.add_argument(
        '--json-name',
        default='喂养记录_清洗版.json',
        help='JSON输出文件名（默认: 喂养记录_清洗版.json）'
    )

    args = parser.parse_args()

    # 检查输入文件
    input_file = Path(args.input)
    if not input_file.exists():
        print(f"❌ 错误: 文件不存在: {args.input}")
        return

    # 确定输出目录
    if args.output_dir:
        output_dir = Path(args.output_dir)
    else:
        output_dir = input_file.parent

    # 创建输出目录（如果不存在）
    output_dir.mkdir(parents=True, exist_ok=True)

    # 输出文件路径
    output_csv = output_dir / args.csv_name
    output_json = output_dir / args.json_name

    print("🚀 开始提取喂养记录...")
    print(f"📁 读取文件: {input_file}")
    print(f"📂 输出目录: {output_dir}\n")

    # 提取数据
    records = smart_extract_feeding_records(str(input_file))

    # 去重 - 基于日期+时间+奶量
    unique_records = []
    seen = set()
    for record in records:
        key = (record['date'], record['time'], record['amount'])
        if key not in seen:
            seen.add(key)
            unique_records.append(record)

    print(f"原始提取: {len(records)} 条")
    print(f"去重后: {len(unique_records)} 条\n")

    if len(unique_records) == 0:
        print("⚠️  警告: 没有提取到任何喂养记录")
        print("请检查输入文件格式是否正确，或文件中是否包含喂养相关信息")
        return

    # 按日期和时间排序
    unique_records.sort(key=lambda x: (x['date'], x['time']))

    # 保存文件
    save_to_csv(unique_records, str(output_csv))
    save_to_json(unique_records, str(output_json))

    # 打印统计
    print_statistics(unique_records)

    print("\n" + "="*50)
    print("✨ 数据清洗完成！")
    print("="*50)


if __name__ == "__main__":
    main()
