from tkinter import Tk, Label, Button, PhotoImage
import random

# アドバイス一覧
omikuji_list = [
    "スクワットを10回してみよう！できる範囲でOK！",
    "ラジオ体操をしてみよう！音楽に合わせて体をのびのびと。",
    "今日はよく笑おう。テレビでも、おしゃべりでも、作り笑顔でもOK！",
    "その場で足踏みを30秒してみよう。血の巡りがよくなるよ。",
    "沖縄民謡をひとつ聴いて、心をゆったりさせよう。",
    "ウィンクをしてみよう。鏡に向かってにっこり！",
    "変顔をしてみよう！家族と笑い合って健康に♪",
    "うちなーぐちでしりとりしよう。思い出しながら楽しもう！",
    "お水をコップ一杯飲んでみよう。身体の調子が整うよ。",
    "深呼吸を3回してみよう。鼻から吸って、口からゆっくり吐いてね。"
]

# アニメーション的に1文字ずつ表示
def animate_text(text, index=0):
    if index <= len(text):
        result_label.config(text=text[:index])
        root.after(50, animate_text, text, index + 1)  # 50msごとに更新

# ボタン押下でくじ引き
def draw_omikuji():
    message = random.choice(omikuji_list)
    animate_text(message)

# ウィンドウ設定
root = Tk()
root.title("健康おみくじ")
root.geometry("500x500")
root.configure(bg="#fff8e1")

# おみくじ画像
try:
    box_image = PhotoImage(file="omikuji_box.png")
    box_label = Label(root, image=box_image, bg="#fff8e1")
    box_label.pack(pady=10)
except Exception:
    box_label = Label(root, text="[おみくじ画像]", font=("Helvetica", 14), bg="#fff8e1")
    box_label.pack(pady=10)

# ボタンと表示ラベル
draw_button = Button(root, text="おみくじを引く", command=draw_omikuji,
                     font=("Helvetica", 14), bg="#8bc34a", fg="white", relief="raised")
draw_button.pack(pady=10)

result_label = Label(root, text="", wraplength=400, font=("Helvetica", 14, "bold"),
                     bg="#fff8e1", fg="#333")
result_label.pack(pady=30)

root.mainloop()
