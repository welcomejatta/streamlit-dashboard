import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# Page setup
st.set_page_config(page_title="Dashboard App", layout="wide")
st.title("Dashboard App")

# Upload CSV file
file = st.file_uploader("Upload your CSV file", type=["csv"])

if file is not None:

    try:
        df = pd.read_csv(file)

        # Check empty CSV
        if df.empty:
            st.warning("Your CSV file is empty.")
            st.stop()

        # Data preview
        st.subheader("Data Preview")
        st.dataframe(df.head(), use_container_width=True)

        # Detect numeric columns
        numeric_cols = df.select_dtypes(include="number").columns.tolist()

        if not numeric_cols:
            st.warning("No numeric columns found for visualization.")
            st.stop()

        # Sidebar controls
        st.sidebar.header("Controls")

        chart_type = st.sidebar.selectbox(
            "Select Chart Type",
            ["Line Chart", "Bar Chart", "Scatter Plot"]
        )

        # Select X and Y axis
        x_col = st.sidebar.selectbox("Select X-axis", df.columns)
        y_col = st.sidebar.selectbox("Select Y-axis", numeric_cols)

        # Visualization
        st.subheader("Visualization")
        if chart_type == "Bar Chart":
            chart_data = df[[x_col, y_col]].set_index(x_col)
            st.bar_chart(chart_data)

        elif chart_type == "Line Chart":
            chart_data = df[[x_col, y_col]].set_index(x_col)
            st.line_chart(chart_data)
        elif chart_type == "Scatter Plot":
            fig, ax = plt.subplots()
            ax.scatter(df[x_col], df[y_col])
            ax.set_xlabel(x_col)
            ax.set_ylabel(y_col)
            ax.set_title("Scatter Plot")
            st.pyplot(fig)
            plt.close(fig)
        # Statistics
        st.subheader("Statistics")
        st.write(df[y_col].describe())

    except Exception as e:
        st.error(f"Error reading CSV file: {e}")

else:
    st.info("Please upload a CSV file to visualize the data.")

    