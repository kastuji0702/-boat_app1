import requests
import json
import os  # ★これを追加

# ★追加：この main.py があるディレクトリ（backend）の絶対パスを取得
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 1. パラメータを設定
hd = "20260501"  
jcd = "03"       
rno = "1"        

# --- ステップA: HTMLを取得して保存 ---
url = f"https://www.boatrace.jp/owpc/pc/race/racelist?rno={rno}&jcd={jcd}&hd={hd}"
print(f"アクセス中...: {url}")

try:
    response = requests.get(url)
    if response.status_code == 200:
        # ★変更：ファイル名に BASE_DIR をくっつけて場所を固定する
        html_filename = os.path.join(BASE_DIR, f"race_{jcd}_{rno}.html")
        with open(html_filename, "w", encoding="utf-8") as f:
            f.write(response.text)
        print(f"成功！ '{html_filename}' を保存しました。")
    else:
        print(f"HTML取得失敗: {response.status_code}")
except Exception as e:
    print(f"エラーが発生しました: {e}")


# --- ステップB: 解析結果をJSONで出力 ---
race_info = {
    "race_date": "2026-05-14",
    "venue": "若松",
    "race_no": int(rno),
    "is_final": True,
    "recommended_bets": ["1-2-3", "1-2-4", "1-3-2", "1-3-4"],
    "evidence": {
        "motor_rank": "SS",
        "series_performance": "1211",
        "course_win_rate": 85.5
    },
    "tide": "満潮（潮止まり）",
    "wind": "向かい風 2m",
    "roi_goal_progress": 15.5
}

# ★変更：JSONのファイル名にも BASE_DIR をくっつける
json_filename = os.path.join(BASE_DIR, "race_data.json")
with open(json_filename, "w", encoding="utf-8") as f:
    json.dump(race_info, f, ensure_ascii=False, indent=4)

print(f"成功！ '{json_filename}' を作成しました。")
