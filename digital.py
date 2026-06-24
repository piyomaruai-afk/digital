import tkinter as tk
from tkinter import font, messagebox
from datetime import datetime

# -----------------------------
# 設定
# -----------------------------
BACKGROUND_COLOR = "#1e1e1e"
TEXT_COLOR = "#00ff99"
FONT_FAMILY = "Consolas"

ALARM_TIME = "21:00:00"  # 例
alarm_triggered = False


# -----------------------------
# 時計更新
# -----------------------------
def update_clock():
    global alarm_triggered

    now = datetime.now()

    time_text = now.strftime("%H:%M:%S")
    date_text = now.strftime("%Y/%m/%d")
    weekday_text = now.strftime("%A")

    clock_label.config(text=time_text)
    date_label.config(text=f"{date_text} ({weekday_text})")

    # アラーム
    current_time = now.strftime("%H:%M:%S")

    if current_time == ALARM_TIME and not alarm_triggered:
        alarm_triggered = True
        messagebox.showinfo(
            "アラーム",
            f"{ALARM_TIME}になりました！"
        )

    root.after(1000, update_clock)


# -----------------------------
# メイン画面
# -----------------------------
root = tk.Tk()

root.title("Digital Clock")
root.configure(bg=BACKGROUND_COLOR)

# 常に最前面
root.attributes("-topmost", True)

# ウィンドウサイズ
root.geometry("500x220")

# フォント
clock_font = font.Font(
    family=FONT_FAMILY,
    size=48,
    weight="bold"
)

date_font = font.Font(
    family=FONT_FAMILY,
    size=18
)

# 時計
clock_label = tk.Label(
    root,
    font=clock_font,
    fg=TEXT_COLOR,
    bg=BACKGROUND_COLOR
)
clock_label.pack(pady=(30, 10))

# 日付・曜日
date_label = tk.Label(
    root,
    font=date_font,
    fg="white",
    bg=BACKGROUND_COLOR
)
date_label.pack()

# アラーム表示
alarm_label = tk.Label(
    root,
    text=f"Alarm : {ALARM_TIME}",
    font=("Arial", 12),
    fg="orange",
    bg=BACKGROUND_COLOR
)
alarm_label.pack(pady=15)

update_clock()

root.mainloop()