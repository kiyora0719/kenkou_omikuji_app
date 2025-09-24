from datetime import datetime
import tkinter as tk
from tkinter import simpledialog, messagebox
import random
import pandas as pd
import os

# アドバイスリスト（くじの中身）
advice_list = [
    "主食・主菜・副菜をバランスよく食べましょう。",
    "野菜や果物を積極的に取り入れてみましょう。",
    "塩分のとりすぎに注意し、だしで味を引き立てましょう。",
    "加工食品を控えて、素材の味を楽しみましょう。",
    "ウォーキングを週3～5回、1回30分程度行いましょう。",
    "室内体操やラジオ体操をしてみましょう。",
    "片足立ちなどのバランストレーニングをしましょう。",
    "転ばないように段差のない安全な環境を整えましょう。",
    "7時間の睡眠を目指して生活リズムを整えましょう。",
    "昼寝は30分以内にとどめましょう。",
    "読書・会話・パズルなど脳への刺激を大切にしましょう。",
    "家族や友人との交流で孤独を防ぎましょう。",
    "滑り止めマットや手すりで安全対策をしましょう。",
    "できる範囲で家事などを続けましょう。",
    "毎日コツコツ、無理のない健康習慣を続けましょう。",
]

# 保存パス（ユーザーのドキュメント内にCSV保存）
documents_path = os.path.join(os.path.expanduser("~"), "Documents")
log_file = os.path.join(documents_path, "kenkou_omikuji_log.csv")

# ログ読み込み or 初期化
if os.path.exists(log_file):
    try:
        log_df = pd.read_csv(log_file)
    except pd.errors.EmptyDataError:
        log_df = pd.DataFrame(columns=["名前", "日付", "アドバイス"])
else:
    log_df = pd.DataFrame(columns=["名前", "日付", "アドバイス"])

# GUI本体
root = tk.Tk()
root.title("健康おみくじ")
root.geometry("520x480")
root.configure(bg="#fff8e1")  # 優しい背景色

# ラベル（タイトル）
title_label = tk.Label(root, text="健康おみくじ", font=("Yu Gothic", 26, "bold"), bg="#fff8e1", fg="#444")
title_label.pack(pady=10)

# ラベル（結果表示）
result_label = tk.Label(root, text="", wraplength=450, font=("Yu Gothic", 22, "bold"),
                        bg="#fff8e1", fg="#111")
result_label.pack(pady=30)

# アニメーションで文字を1文字ずつ表示
def animate_text(text, index=0):
    if index <= len(text):
        result_label.config(text=text[:index])
        root.after(40, animate_text, text, index + 1)

# おみくじを引く処理
def draw_omikuji():
    global log_df  # ← 関数の最初で宣言！

    name = simpledialog.askstring("お名前", "あなたのお名前を入力してください：", parent=root)
    if not name:
        return

    today = datetime.now().strftime("%Y-%m-%d")

    if ((log_df["名前"] == name) & (log_df["日付"] == today)).any():
        messagebox.showinfo("お知らせ", f"{name}さんは今日はすでに引いています。")
        return

    advice = random.choice(advice_list)
    animate_text(advice)

    log_df = pd.concat(
        [log_df, pd.DataFrame([[name, today, advice]], columns=["名前", "日付", "アドバイス"])],
        ignore_index=True
    )
    log_df.to_csv(log_file, index=False)

# 履歴を見る処理
def show_history():
    name = simpledialog.askstring("お名前", "履歴を見たい方のお名前を入力してください：", parent=root)
    if not name:
        return

    user_history = log_df[log_df["名前"] == name]
    if user_history.empty:
        messagebox.showinfo("履歴なし", f"{name}さんの履歴はありません。")
    else:
        history_text = "\n".join(f"{row['日付']}：{row['アドバイス']}" for _, row in user_history.iterrows())
        messagebox.showinfo(f"{name}さんの履歴", history_text)

# ボタン（おみくじ）
draw_button = tk.Button(root, text="おみくじを引く", font=("Yu Gothic", 16), bg="#ffa", command=draw_omikuji)
draw_button.pack(pady=10)

# ボタン（履歴）
history_button = tk.Button(root, text="履歴を見る", font=("Yu Gothic", 14), command=show_history)
history_button.pack(pady=10)

# メインループ開始
root.mainloop()
