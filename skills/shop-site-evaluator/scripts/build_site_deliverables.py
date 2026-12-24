#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI Shop Site Evaluator — 零第三方依赖交付物构建引擎（纯 Python 标准库）
输入：结构化选址评估 JSON 文件
输出：
  1. 标准四表商业财务测算工作簿 (.xlsx)
  2. 全业态五维评分与生死判决表 (.csv)
  3. 交互式商业选址沙盘与单店UE实时算账器 (.html)
用法：
  python3 build_site_deliverables.py --input site_eval_data.json --out-dir ./output
"""
import argparse
import csv
import json
import os
import zipfile
from xml.sax.saxutils import escape


def col_letter(idx: int) -> str:
    res = ""
    n = idx + 1
    while n > 0:
        n, r = divmod(n - 1, 26)
        res = chr(65 + r) + res
    return res


def build_sheet_xml(rows: list) -> str:
    if not rows:
        rows = [["暂无数据"]]
    num_cols = max(len(r) for r in rows)
    cols_xml = []
    for c in range(num_cols):
        max_len = max(len(str(r[c])) if c < len(r) else 8 for r in rows)
        width = min(max(max_len * 1.85 + 4, 13), 52)
        cols_xml.append(f'<col min="{c+1}" max="{c+1}" width="{width:.1f}" customWidth="1"/>')

    sheet_rows = []
    for r_idx, row in enumerate(rows):
        ht = "28" if r_idx == 0 else "22"
        cells = []
        for c_idx, val in enumerate(row):
            ref = f"{col_letter(c_idx)}{r_idx+1}"
            style = "1" if r_idx == 0 else ("3" if isinstance(val, (int, float)) else "2")
            if isinstance(val, (int, float)):
                cells.append(f'<c r="{ref}" s="{style}"><v>{val}</v></c>')
            else:
                cells.append(f'<c r="{ref}" s="{style}" t="inlineStr"><is><t>{escape(str(val))}</t></is></c>')
        sheet_rows.append(f'<row r="{r_idx+1}" ht="{ht}" customHeight="1">{"".join(cells)}</row>')

    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        f'<cols>{"".join(cols_xml)}</cols>'
        f'<sheetData>{"".join(sheet_rows)}</sheetData>'
        '</worksheet>'
    )


def write_xlsx(filepath: str, sheets: list) -> None:
    content_types = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
        '<Default Extension="xml" ContentType="application/xml"/>',
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>',
        '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>',
    ]
    for i in range(len(sheets)):
        content_types.append(
            f'<Override PartName="/xl/worksheets/sheet{i+1}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
        )
    content_types.append("</Types>")

    rels_root = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
        '</Relationships>'
    )

    wb_sheets, wb_rels = [], []
    for i, (name, _) in enumerate(sheets):
        wb_sheets.append(f'<sheet name="{escape(name[:31])}" sheetId="{i+1}" r:id="rId{i+1}"/>')
        wb_rels.append(
            f'<Relationship Id="rId{i+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i+1}.xml"/>'
        )
    wb_rels.append(
        f'<Relationship Id="rId{len(sheets)+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
    )

    workbook_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        f'<sheets>{"".join(wb_sheets)}</sheets></workbook>'
    )
    workbook_rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{"".join(wb_rels)}</Relationships>'
    )
    styles_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        '<fonts count="2">'
        '<font><sz val="11"/><color rgb="FF1E293B"/><name val="PingFang SC"/></font>'
        '<font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="PingFang SC"/></font>'
        '</fonts>'
        '<fills count="3">'
        '<fill><patternFill patternType="none"/></fill>'
        '<fill><patternFill patternType="gray125"/></fill>'
        '<fill><patternFill patternType="solid"><fgColor rgb="FF0F172A"/></patternFill></fill>'
        '</fills>'
        '<borders count="2">'
        '<border><left/><right/><top/><bottom/><diagonal/></border>'
        '<border>'
        '<left style="thin"><color rgb="FFCBD5E1"/></left>'
        '<right style="thin"><color rgb="FFCBD5E1"/></right>'
        '<top style="thin"><color rgb="FFCBD5E1"/></top>'
        '<bottom style="thin"><color rgb="FFCBD5E1"/></bottom><diagonal/>'
        '</border></borders>'
        '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
        '<cellXfs count="4">'
        '<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
        '<xf numFmtId="0" fontId="1" fillId="2" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf>'
        '<xf numFmtId="0" fontId="0" fillId="0" borderId="1" xfId="0" applyFont="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf>'
        '<xf numFmtId="0" fontId="0" fillId="0" borderId="1" xfId="0" applyFont="1" applyBorder="1" applyAlignment="1"><alignment horizontal="right" vertical="center"/></xf>'
        '</cellXfs></styleSheet>'
    )

    with zipfile.ZipFile(filepath, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", "".join(content_types))
        zf.writestr("_rels/.rels", rels_root)
        zf.writestr("xl/workbook.xml", workbook_xml)
        zf.writestr("xl/_rels/workbook.xml.rels", workbook_rels_xml)
        zf.writestr("xl/styles.xml", styles_xml)
        for i, (_, rows) in enumerate(sheets):
            zf.writestr(f"xl/worksheets/sheet{i+1}.xml", build_sheet_xml(rows))


def main():
    parser = argparse.ArgumentParser(description="生成选址评估四表 Excel、CSV 与交互式算账沙盘 HTML")
    parser.add_argument("--input", required=True, help="结构化选址评估 JSON 路径")
    parser.add_argument("--out-dir", required=True, help="输出目录")
    parser.add_argument("--prefix", default="选址评估", help="输出文件名前缀")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)

    os.makedirs(args.out_dir, exist_ok=True)
    xlsx_path = os.path.join(args.out_dir, f"03-{args.prefix}_全业态评分与单店UE测算表.xlsx")
    write_xlsx(
        xlsx_path,
        [
            ("1_周边500m生态底盘", data.get("surroundings", [])),
            ("2_全业态五维评分榜", data.get("category_scores", [])),
            ("3_五类门店UE盈亏对比", data.get("ue_comparison", [])),
            ("4_首选方案12月现金流", data.get("cashflow_12m", [])),
        ],
    )

    csv_path = os.path.join(args.out_dir, f"02-{args.prefix}_全业态五维评分表.csv")
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows(data.get("category_scores", []))

    tpl_path = os.path.join(os.path.dirname(__file__), "..", "templates", "sandbox_template.html")
    with open(tpl_path, "r", encoding="utf-8") as f:
        tpl = f.read()

    title = data.get("target_point", {}).get("name", args.prefix)
    html_out = tpl.replace("__PAGE_TITLE__", escape(title)).replace(
        "__SITE_EVAL_JSON__", json.dumps(data, ensure_ascii=False)
    )
    html_path = os.path.join(args.out_dir, f"02-{args.prefix}_商业沙盘与盈亏算账器.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_out)

    print("DELIVERABLES_BUILT:")
    print("  HTML :", html_path)
    print("  XLSX :", xlsx_path)
    print("  CSV  :", csv_path)


if __name__ == "__main__":
    main()
