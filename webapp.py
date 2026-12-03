import streamlit as st
import pandas as pd

st.title("テスト成績分析アプリ")

uploaded_file = st.file_uploader("成績データのCSVファイルを選択してください",type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file, encoding="utf-8-sig")

    with st.expander("読み込んだCSVデータを確認する"):
        st.dataframe(df,use_container_width=True)

    name = ["出席番号", "氏名"]
    subject = ["国語","数学","英語","理科","社会"]

    st.divider()

    st.header("クラス全体の基本情報")
    number_of_students = len(df)
    total_scores = df["国語"].sum() + df["数学"].sum() + df["英語"].sum() + df["理科"].sum() + df["社会"].sum()
    total_average = total_scores / number_of_students
    total_average = total_average.round(2)
    st.subheader("テストを受けた人数は、"+str(number_of_students)+"人")
    st.subheader("5教科の合計平均点は、"+str(total_average)+"点")
    
    st.header("教科別の成績統計")
    statistics = pd.DataFrame({"平均点": df[subject].mean(),"最高点": df[subject].max(),"中央値": df[subject].median(),"最低点": df[subject].min(),"標準偏差": df[subject].std(ddof=0)})
    statistics = statistics.round(2)
    statistics.index.name = "教科"
    st.dataframe(statistics,use_container_width=True)

    st.divider()

    st.header("教科別のヒストグラム")
    selected_subject = st.selectbox("表示する教科を選択してください",subject)
    scores = df[selected_subject].dropna()
    st.subheader(selected_subject + "の点数分布")
    bins = [0, 10, 20, 30, 40, 50,60, 70, 80, 90, 101]
    labels = ["0～9点", "10～19点", "20～29点","30～39点", "40～49点", "50～59点","60～69点", "70～79点", "80～89点","90～100点"]
    score_bins = pd.cut(scores,bins=bins,labels=labels,right=False)
    histogram = score_bins.value_counts(sort=False)
    histogram.index = histogram.index.astype(str)
    st.bar_chart(histogram)

    st.divider()

    st.header("生徒ごとの成績")
    student_list = df.index.tolist()
    selected_student = st.selectbox( "成績を確認したい生徒を選択してください",student_list,format_func=lambda i: str(df.loc[i, "出席番号"]) + "番 " + str(df.loc[i, "氏名"]))
    student = df.loc[selected_student]
    st.subheader(str(student["氏名"]) + " さんの成績")
    student_scores = student[subject]
    student_total = student_scores.sum()
    st.subheader("5教科の合計点は、"+str(student_total)+"点")
    st.subheader("教科別の点数")
    score_table = pd.DataFrame({"教科": subject,"点数": student_scores.values})
    st.dataframe(score_table,use_container_width=True,hide_index=True)
    st.subheader("教科別の成績グラフ")
    student_chart = pd.DataFrame({"点数": student_scores.values},index=subject)
    st.bar_chart(student_chart)

st.divider()

st.subheader("成績データ入力用のテンプレート")
template = pd.DataFrame({"出席番号": [],"氏名": [],"国語": [],"数学": [],"英語": [],"理科": [],"社会": []})
csv_data = template.to_csv(index=False,encoding="utf-8-sig")
st.download_button(label="成績表テンプレートをダウンロード",data=csv_data.encode("utf-8-sig"),file_name="score_table_template.csv",mime="text/csv")

st.write("サンプルデータ")
sample_data = pd.read_csv("sample_data_40.csv")
csv_sample = sample_data.to_csv(index=False, encoding="utf-8-sig")
st.download_button(label="サンプルデータをダウンロード",data=csv_sample,file_name="sample_data_40.csv",mime="text/csv")