import streamlit as st

st.title('データ解析アプリ')

import pandas as pd

file = st.file_uploader("CSVファイルを選択してください",type="csv")
