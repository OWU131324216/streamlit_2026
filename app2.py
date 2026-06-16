import streamlit as st


st.title("イーブイフレンズ")
st.subheader("色に応じたイーブイフレンズを紹介します")

# 1. 色の選択肢をリストで作成します

color_options = ["赤色", "青色", "黄色", "緑色", "ピンク色", "紫色", "水色", "黒色", "茶色"]


# 2. セレクトボックスをサイドバーに配置
selected_color = st.sidebar.selectbox("色を選んでください", options=color_options)

# 3. 決定ボタンをサイドバーに配置し、演出を追加
if st.sidebar.button("決定"):
    # st.balloons()
    st.subheader(f"{selected_color}のイーブイフレンズ")


    # レイアウト用に2つのカラムを作成します
    col1, col2 = st.columns(2)

    # 4. 選ばれた色に応じて表示する内容を分岐させます

    if selected_color == "赤色":
        with col1:

            st.image("02.JPG")
        with col2:

            st.header("ブースター")
            st.write("ほのおタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0136")
                st.write("高さ：0.9m")
                st.write("重さ：25.0kg")



    elif selected_color == "青色":
        with col1:
            st.image("03.JPG")
        with col2:
            st.header("シャワーズ")
            st.write("みずタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0134")
                st.write("高さ：1.0m")
                st.write("重さ：29.0kg")

    elif selected_color == "黄色":
        with col1:
            st.image("05.JPG")
        with col2:
            st.header("サンダース")
            st.write("でんきタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0135")
                st.write("高さ：0.8m")
                st.write("重さ：24.5kg")

    elif selected_color == "緑色":
        with col1:
            st.image("04.JPG")
        with col2:
            st.header("リーフィア")
            st.write("くさタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0470")
                st.write("高さ：1.0m")
                st.write("重さ：25.5kg")

    elif selected_color == "ピンク色":
        with col1:
            st.image("09.PNG")
        with col2:
            st.header("ニンフィア")
            st.write("フェアリータイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0700")
                st.write("高さ：1.0m")
                st.write("重さ：23.5kg")

    elif selected_color == "紫色":
        with col1:
            st.image("08.PNG")
        with col2:
            st.header("エーフィ")
            st.write("エスパータイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0196")
                st.write("高さ：0.9m")
                st.write("重さ：26.5kg")

    elif selected_color == "水色":
        with col1:
            st.image("06.JPG")
        with col2:
            st.header("グレイシア")
            st.write("こおりタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0471")
                st.write("高さ：0.8m")
                st.write("重さ：25.9kg")

    elif selected_color == "黒色":
        with col1:
            st.image("07.JPG")
        with col2:
            st.header("ブラッキー")
            st.write("あくタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0136")
                st.write("高さ：0.9m")
                st.write("重さ：25.0kg")

    elif selected_color == "茶色":
        with col1:
            st.image("data:image/jpeg;base64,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")
        with col2:
            st.header("イーブイ")
            st.write("ノーマルタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0133")
                st.write("高さ：0.3m")
                st.write("重さ：6.5kg")
