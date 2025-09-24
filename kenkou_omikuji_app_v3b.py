import streamlit as st
import pandas as pd
import random
from datetime import datetime
import os

# アドバイスリスト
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

# CSVファイルの保存先（ドキュメントフォルダ内）
documents_path = os.path.join(os.path.expanduser("~"), "Documents")
os.makedirs(documents_path, exist_ok=True)
log_file = os.path.join(documents_path, "kenkou_omikuji_log.csv")

# ログ読み込み
if os.path.exists(log_file):
    try:
        log_df = pd.read_csv(log_file)
    except:
        log_df = pd.DataFrame(columns=["名前", "日付", "アドバイス"])
else:
    log_df = pd.DataFrame(columns=["名前", "日付", "アドバイス"])

# Streamlit UI
st.set_page_config(page_title="健康おみくじ", page_icon="🎯")
st.title("🎯 健康おみくじ")
st.write("1日1回まで引けるおみくじです。")

name = st.text_input("あなたのお名前を入力してください：")

if name:
    today = datetime.now().strftime("%Y-%m-%d")
    already_drawn = ((log_df["名前"] == name) & (log_df["日付"] == today)).any()

    if already_drawn:
        st.warning(f"{name} さんは今日はすでに引いています。")
    else:
        if st.button("おみくじを引く"):
            advice = random.choice(advice_list)
            st.success(f"✨ 今日のアドバイス ✨\n\n**{advice}**")
            new_entry = pd.DataFrame([[name, today, advice]], columns=["名前", "日付", "アドバイス"])
            log_df = pd.concat([log_df, new_entry], ignore_index=True)
            log_df.to_csv(log_file, index=False)

    if st.button("過去の履歴を見る"):
        user_history = log_df[log_df["名前"] == name]
        if user_history.empty:
            st.info(f"{name} さんの履歴はありません。")
        else:
            st.dataframe(user_history.sort_values("日付", ascending=False), use_container_width=True)
