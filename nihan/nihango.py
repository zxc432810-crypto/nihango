import os
import sys
import json
import random
import argparse
from pathlib import Path

# 嘗試載入 python-docx（若不存在，會在產生 Word 檔時跳過）
has_docx = True
try:
    from docx import Document
except ModuleNotFoundError:
    has_docx = False


# 平假名、片假名（含濁音、半濁音、拗音）
hiragana = [
    'あ','い','う','え','お','か','き','く','け','こ',
    'さ','し','す','せ','そ','た','ち','つ','て','と',
    'な','に','ぬ','ね','の','は','ひ','ふ','へ','ほ',
    'ま','み','む','め','も','や','ゆ','よ','ら','り','る','れ','ろ','わ','を','ん',
    'が','ぎ','ぐ','げ','ご','ざ','じ','ず','ぜ','ぞ','だ','ぢ','づ','で','ど',
    'ば','び','ぶ','べ','ぼ','ぱ','ぴ','ぷ','ぺ','ぽ',
    'きゃ','きゅ','きょ','しゃ','しゅ','しょ','ちゃ','ちゅ','ちょ',
    'にゃ','にゅ','にょ','ひゃ','ひゅ','ひょ','みゃ','みゅ','みょ',
    'りゃ','りゅ','りょ','ぎゃ','ぎゅ','ぎょ','じゃ','じゅ','じょ','びゃ','びゅ','びょ','ぴゃ','ぴゅ','ぴょ'
]

katakana = [
    'ア','イ','ウ','エ','オ','カ','キ','ク','ケ','コ',
    'サ','シ','ス','セ','ソ','タ','チ','ツ','テ','ト',
    'ナ','ニ','ヌ','ネ','ノ','ハ','ヒ','フ','ヘ','ホ',
    'マ','ミ','ム','メ','モ','ヤ','ユ','ヨ','ラ','リ','ル','レ','ロ','ワ','ヲ','ン',
    'ガ','ギ','グ','ゲ','ゴ','ザ','ジ','ズ','ゼ','ゾ','ダ','ヂ','ヅ','デ','ド',
    'バ','ビ','ブ','ベ','ボ','パ','ピ','プ','ペ','ポ',
    'キャ','キュ','キョ','シャ','シュ','ショ','チャ','チュ','チョ',
    'ニャ','ニュ','ニョ','ヒャ','ヒュ','ヒョ','ミャ','ミュ','ミョ',
    'リャ','リュ','リョ','ギャ','ギュ','ギョ','ジャ','ジュ','ジョ','ビャ','ビュ','ビョ','ピャ','ピュ','ピョ'
]

def make_docx(h_list, k_list, out_dir):
        """產生 Word 文件並儲存在 out_dir（若缺 python-docx，回傳 None）。"""
        if not has_docx:
                print("未安裝 python-docx，已跳過 Word 檔產生。若要啟用，請安裝：python -m pip install python-docx")
                return None

        random.shuffle(h_list)
        random.shuffle(k_list)

        doc = Document()
        doc.add_heading('日語50音隨機練習表（含濁音・半濁音・拗音）', level=1)

        doc.add_heading('平假名（ひらがな）', level=2)
        rows, cols = (len(h_list) // 10) + 1, 10
        table = doc.add_table(rows=rows, cols=cols)
        table.style = 'Table Grid'
        index = 0
        for r in range(rows):
                for c in range(cols):
                        if index < len(h_list):
                                table.cell(r, c).text = h_list[index]
                                index += 1

        doc.add_page_break()
        doc.add_heading('片假名（カタカナ）', level=2)
        rows, cols = (len(k_list) // 10) + 1, 10
        table = doc.add_table(rows=rows, cols=cols)
        table.style = 'Table Grid'
        index = 0
        for r in range(rows):
                for c in range(cols):
                        if index < len(k_list):
                                table.cell(r, c).text = k_list[index]
                                index += 1

        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, '日語50音隨機練習表.docx')
        doc.save(out_path)
        return out_path


def make_html(h_list, k_list, out_dir):
        """產生靜態 HTML 並儲存在 out_dir，回傳檔案路徑。"""
        # 不要改變原始陣列的順序
        h = h_list.copy()
        k = k_list.copy()
        random.shuffle(h)
        random.shuffle(k)

        h_json = json.dumps(h, ensure_ascii=False)
        k_json = json.dumps(k, ensure_ascii=False)

        html = f"""<!doctype html>
<html lang="ja">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>日語50音隨機練習表</title>
    <style>
        body{{font-family:Segoe UI, 'Yu Gothic', 'MS PGothic', Arial, sans-serif; padding:20px}}
        h1{{text-align:center}}
        .controls{{margin:10px 0; text-align:center}}
        table{{border-collapse:collapse; width:100%; max-width:900px; margin:10px auto}}
        td, th{{border:1px solid #ccc; padding:10px; text-align:center; font-size:20px}}
        .grid td{{width:10%}}
        @media print{{
            button{{display:none}}
            .controls{{display:none}}
        }}
    </style>
</head>
<body>
    <h1>日語50音隨機練習表（含濁音・半濁音・拗音）</h1>
    <div class="controls">
        <button id="btn-hiragana">顯示平假名</button>
        <button id="btn-katakana">顯示片假名</button>
        <button id="btn-both">同時顯示</button>
        <button id="btn-shuffle">重新亂序</button>
        <button id="btn-print">列印 / 儲存為 PDF</button>
    </div>

    <div id="content"></div>

    <script>
        const hiragana = {h_json};
        const katakana = {k_json};

        function shuffle(arr){{
            for (let i = arr.length - 1; i > 0; i--) {{
                const j = Math.floor(Math.random() * (i + 1));
                [arr[i], arr[j]] = [arr[j], arr[i]];
            }}
        }}

        function makeTable(items, title){{
            const cols = 10;
            let html = `<h2 style="text-align:center">${{title}}</h2>`;
            html += '<table class="grid" role="grid"><tbody>';
            for (let r = 0; r < Math.ceil(items.length / cols); r++) {{
                html += '<tr>';
                for (let c = 0; c < cols; c++) {{
                    const idx = r * cols + c;
                    const val = items[idx] || '';
                    html += `<td>${{val}}</td>`;
                }}
                html += '</tr>';
            }}
            html += '</tbody></table>';
            return html;
        }}

        function render(mode='both'){{
            const h = [...hiragana];
            const k = [...katakana];
            if (mode === 'hiragana') {{
                shuffle(h);
                document.getElementById('content').innerHTML = makeTable(h, '平假名（ひらがな）');
            }} else if (mode === 'katakana') {{
                shuffle(k);
                document.getElementById('content').innerHTML = makeTable(k, '片假名（カタカナ）');
            }} else {{
                shuffle(h); shuffle(k);
                document.getElementById('content').innerHTML = makeTable(h, '平假名（ひらがな）') + makeTable(k, '片假名（カタカナ）');
            }}
        }}

        document.getElementById('btn-hiragana').addEventListener('click', ()=>render('hiragana'));
        document.getElementById('btn-katakana').addEventListener('click', ()=>render('katakana'));
        document.getElementById('btn-both').addEventListener('click', ()=>render('both'));
        document.getElementById('btn-shuffle').addEventListener('click', ()=>render('both'));
        document.getElementById('btn-print').addEventListener('click', ()=>window.print());

        // 首次載入顯示兩種
        render('both');
    </script>
</body>
</html>"""

        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, '日語50音隨機練習表.html')
        with open(out_path, 'w', encoding='utf-8') as f:
                f.write(html)
        return out_path


def parse_args():
        p = argparse.ArgumentParser(description='產生日語50音練習表（HTML / DOCX）')
        p.add_argument('--html', action='store_true', help='產生 HTML 檔')
        p.add_argument('--docx', action='store_true', help='產生 Word (.docx) 檔')
        p.add_argument('--out-dir', type=str, default=None, help='輸出根目錄（預設：HTML 為腳本資料夾，DOCX 為桌面\\日本語）')
        return p.parse_args()


def main():
        args = parse_args()

        # 若沒有指定任何旗標，預設產生兩者
        want_html = args.html
        want_docx = args.docx
        if not (want_html or want_docx):
                want_html = want_docx = True

        # 決定輸出目錄
        out_dir = args.out_dir
        produced = []
        if want_html:
                html_dir = out_dir if out_dir else os.path.dirname(__file__)
                html_path = make_html(hiragana, katakana, html_dir)
                produced.append(('html', html_path))

        if want_docx:
                # docx 預設到桌面\日本語，或使用 --out-dir
                if out_dir:
                        docx_dir = out_dir
                else:
                        desktop = os.path.join(os.path.expanduser('~'), 'Desktop')
                        docx_dir = os.path.join(desktop, '日本語')
                docx_path = make_docx(hiragana, katakana, docx_dir)
                produced.append(('docx', docx_path))

        for kind, path in produced:
                if path:
                        print(f'已產生 {kind}：{path}')
                else:
                        print(f'{kind} 未產生')


if __name__ == '__main__':
        main()
