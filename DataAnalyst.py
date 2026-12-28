import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# page setup

st.set_page_config(layout="wide")
st.title("Smart Dashboard Data Analystics")

# upload file
file = st.file_uploader("Upload CSV file only")
if file:
    df = pd.read_csv(file)

    # Data preview
    st.subheader("📃Data Preview")
    st.dataframe(df)

    # Detect columns
    numeric_col = df.select_dtypes(include='number').columns.tolist()

    # Sidebar controls
    st.sidebar.header("⚙️ controls")

    chart_type = st.sidebar.selectbox(
        "Select Chart Type",
        ["Bar Chart", "Line Chart", "Pie Chart", ]
    )

    # Select columns
    x_col = st.sidebar.selectbox("Select X-axis", df.columns)

    if numeric_col:
        y_col = st.sidebar.selectbox("Select y-axis", numeric_col)

        st.subheader("📊 Visualization")

        # Bar Chart
        if chart_type == "Bar Chart":
            st.bar_chart(df, x=x_col, y=y_col)

        # Line Chart
        elif chart_type == "Line Chart":
            st.line_chart(df, x=x_col, y=y_col)

        # Pi Chart
        elif chart_type == "Pie Chart":
            pie_data = df.groupby(x_col)[y_col].sum()

            fig, ax = plt.subplots(figsize=(5, 5))
            ax.pie(
                pie_data,
                labels=pie_data.index,
                autopct="%1.1f%%",
                startangle=90,
                pctdistance=0.8
            )

            ax.axis("equal")

            st.pyplot(fig)

        # Statistics
        st.subheader("📈Statistics")
        st.write(df[y_col].describe())
    else:
        st.warning("No numeric columns found in data ❌")