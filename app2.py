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
            st.image("01.JPG")
        with col2:
            st.header("イーブイ")
            st.write("ノーマルタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0133")
                st.write("高さ：0.3m")
                st.write("重さ：6.5kg")
