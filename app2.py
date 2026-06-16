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

            st.image("https://zukan.pokemon.co.jp/zukan-api/up/images/index/ce7a495289998df2591b160b05db6ab2.png")
        with col2:

            st.header("ブースター")
            st.write("ほのおタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0136")
                st.write("高さ：0.9m")
                st.write("重さ：25.0kg")



    elif selected_color == "青色":
        with col1:
            st.image("https://zukan.pokemon.co.jp/zukan-api/up/images/index/185e0940b953a8bbee052540ab80e229.png")
        with col2:
            st.header("シャワーズ")
            st.write("みずタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0134")
                st.write("高さ：1.0m")
                st.write("重さ：29.0kg")

    elif selected_color == "黄色":
        with col1:
            st.image("https://zukan.pokemon.co.jp/zukan-api/up/images/index/3c882f8bd3ada9d4f19a0f15d7cde3e1.png")
        with col2:
            st.header("サンダース")
            st.write("でんきタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0135")
                st.write("高さ：0.8m")
                st.write("重さ：24.5kg")

    elif selected_color == "緑色":
        with col1:
            st.image("https://zukan.pokemon.co.jp/zukan-api/up/images/index/6cf57d3e35f8fa5254cb5169fdf096e8.png")
        with col2:
            st.header("リーフィア")
            st.write("くさタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0470")
                st.write("高さ：1.0m")
                st.write("重さ：25.5kg")

    elif selected_color == "ピンク色":
        with col1:
            st.image("https://zukan.pokemon.co.jp/zukan-api/up/images/index/d4c0134c677c262ed8c8f8b14862891c.png")
        with col2:
            st.header("ニンフィア")
            st.write("フェアリータイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0700")
                st.write("高さ：1.0m")
                st.write("重さ：23.5kg")

    elif selected_color == "紫色":
        with col1:
            st.image("https://zukan.pokemon.co.jp/zukan-api/up/images/index/6c42e79afa1fec8ea8eb44156c2c41ea.png")
        with col2:
            st.header("エーフィ")
            st.write("エスパータイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0196")
                st.write("高さ：0.9m")
                st.write("重さ：26.5kg")

    elif selected_color == "水色":
        with col1:
            st.image("https://zukan.pokemon.co.jp/zukan-api/up/images/index/0cb34207f244ddb0316bae53ce8652d5.png")
        with col2:
            st.header("グレイシア")
            st.write("こおりタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0471")
                st.write("高さ：0.8m")
                st.write("重さ：25.9kg")

    elif selected_color == "黒色":
        with col1:
            st.image("https://zukan.pokemon.co.jp/zukan-api/up/images/index/848e443ca0d74b92e05ccbee596fbb9e.png")
        with col2:
            st.header("ブラッキー")
            st.write("あくタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0136")
                st.write("高さ：0.9m")
                st.write("重さ：25.0kg")

    elif selected_color == "茶色":
        with col1:
            st.image("https://zukan.pokemon.co.jp/zukan-api/up/images/index/326507f5595907c72d74ac8ea686a6ce.png")
                    with col2:
            st.header("イーブイ")
            st.write("ノーマルタイプ")
            with st.expander("詳細"):
                st.write("図鑑No.：0133")
                st.write("高さ：0.3m")
                st.write("重さ：6.5kg")
