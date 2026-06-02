import streamlit as st
from datetime import datetime, time

# #課題３
# st.title("課題３：BMIを計算する")

# h = st.text_input("身長を入力(m)")
# w = st.text_input("体重を入力(kg)")

# if h and w:
#     h = float(h) #文字列を数値に変換、入力されてから返還するためにif分の中に入れる
#     w = float(w)
#     bmi = w / (h ** 2)
#     st.write("あなたのBMIは" + str(round(bmi, 2)) + "です。") #strで文字列に直して表示

#--------------------------------------------------------------------------------

#復習課題１
# st.title("簡単な計算アプリ")

# x = st.text_input("一つ目の数字を入力してください")
# y = st.text_input("二つ目の数字を入力してください")

# if x and y:
#     wa = int(x) + int(y)
#     sa = int(x) - int(y)
#     su = int(x) * int(y)
#     hi = int(x) / int(y)

#     st.write("和は" + str(wa) + "です。")
#     st.write("差は" + str(sa) + "です。")
#     st.write("積は" + str(su) + "です。")
#     st.write("商は" + str(hi) + "です。")

#--------------------------------------------------------------------------------

# st.title("挨拶メッセージ")
# name = st.text_input("名前を入力してください")
# age = st.text_input("年齢を入力してください")

# if name and age:
#     st.write("こんにちは" + name + "さん、あなたの年齢は" + age + "歳ですね。")

#--------------------------------------------------------------------------------

# items = ["PC", "充電器", "ノート", "教科書"]

# for item in items:
#     st.checkbox(item)

#--------------------------------------------------------------------------------

# weather = st.selectbox(options=["晴れ", "雨", "雪"], label="今日の天気は？")
# temperature = st.slider(min_value=0, max_value=50, label="今日の気温は？")

# if st.button("コーデを提案する"):
#     st.subheader("おすすめコーデは？")
#     if weather == "晴れ":
#         if temperature < 18:
#             st.write("上着が必要です")
#         else:
#             st.write("上着は必要ありません")
#     elif weather == "雨":
#         st.write("傘が必要です")
#     else:
#         st.write("雪なので外に出ないほうが良いでしょう")

#--------------------------------------------------------------------------------


# items = ["pc", "ノート"]

# new_item = st.text_input("新しいアイテムを入力してください")

# #　リストに要素を追加

# if new_item:
#     items.append(new_item)

# st.subheader("必須アイテム：")

# for item in items:
#     st.checkbox(item)



#リストに入力した項目を追加していくやつ---------------------------------------------
# if "items" not in st.session_state:
#     st.session_state["items"] = ["PC", "充電器"]


# new_item = st.text_input("新しいアイテムを入力：")


# if st.button("追加") and new_item:
#     st.session_state["items"] = st.session_state["items"] + [new_item]



# st.subheader("持ち物リスト")
# for item in st.session_state["items"]:
#     st.checkbox(item)

#--------------------------------------------------------------------------------

# fav_color = st.selectbox(
#     label = "好きな868ボスは？",
#     options = ["夕子", "レダー", "音鳴", "牢王", "刃弐", "芹沢", "ケイン"],
#     help = "以下から選んでください"
# )
# st.write("あなたの好きなボスは" + fav_color)

# if fav_color == "夕子":
#     st.write("懐古")
# elif fav_color == "音鳴":
#     st.write("いいよね、わかる")

# countries = st.multiselect(
#     label = "旅行で行きたい国は？",
#     options = ["日本", "韓国", "フランス"],
#     default = "韓国",
#     help = "国を複数選んでね"
# )

# for country in countries:
#     st.write(country + "に行けるといいですね")

# st.slider(
#     label = "年齢を入力してください",
#     min_value = 20,
#     max_value = 70,
#     value = 40,
#     step = 10
# )

# # st.time_input(
# #     label = "１限目の開始時間は",
# #     value = time(9,0),
# #     step = 60*30
# # )

# time_value = st.time_input(
#     label="時刻を選択してください",
#     value=time(12,0)
# )

#--------------------------------------------------------------------------------

# st.write("メイン画面")
# st.header("自己紹介")
# st.write("名前：ハラ")

# with st.expander("詳細"):
#     st.write("生年月日：20xx.xx.xx")

#     col1, col2, col3 = st.columns(3)

#     with col1:
#         st.header("Cat")
#         st.image("https://static.streamlit.io/examples/cat.jpg")
#     with col2:
#         st.header("Dog")
#         st.image("https://static.streamlit.io/examples/dog.jpg")
#     with col3:
#         st.header("Owl")
#         st.image("https://static.streamlit.io/examples/owl.jpg")


# st.sidebar.write("サイドバー")

# houhou = st.sidebar.selectbox(
#     "連絡方法を選択してください",
#     ("メール", "電話", "LINE")
# )
# st.sidebar.write("連絡方法は" + houhou + "です")

#--------------------------------------------------------------------------------

# if "count" not in st.session_state:
#     st.session_state["count"] = 1

# count = 1
# if st.button("カウンター"):
#     st.session_state["count"] = st.session_state["count"] + 1

# st.write(st.session_state["count"])

#--------------------------------------------------------------------------------

st.title("第7回 Streamlit 状態管理演習")
st.caption("st.session_state を使って今日の気分を記録しましょう。")


if "kibun_history" not in st.session_state:
    st.session_state["kibun_history"] = []

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("嬉しい"):
        st.session_state["kibun_history"].append("嬉しい")

with col2:
    if st.button("悲しい"):
        st.session_state["kibun_history"].append("悲しい")
with col3:
    if st.button("眠い"):
        st.session_state["kibun_history"].append("眠い")
with col4:
    if st.button("お腹すいた"):
        st.session_state["kibun_history"].append("お腹すいた")
for kibun in st.session_state["kibun_history"]:
    st.write(kibun)