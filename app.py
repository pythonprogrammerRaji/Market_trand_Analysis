# # import streamlit as st
# # import matplotlib.pyplot as plt
# # from agent import run_agent
# # import io

# # st.title("📊 Market Trend Analyzer")

# # file = st.file_uploader("Upload CSV", type=["csv"])

# # if file is not None:
# #     df, trend, insight = run_agent(file)

# #     st.subheader("Trend")
# #     st.success(trend)

# #     df = df.sort_values("Order Date")

# #     fig, ax = plt.subplots()
# #     ax.plot(df["Order Date"], df["Sales"])
# #     ax.set_title("Sales Trend Over Time")
# #     ax.set_xlabel("Date")
# #     ax.set_ylabel("Sales")
# #     ax.tick_params(axis='x', rotation=45)

# #     st.pyplot(fig)

# #     # ✅ Download button
# #     buf = io.BytesIO()
# #     fig.savefig(buf, format="png")
# #     buf.seek(0)

# #     st.download_button(
# #         label="Download Graph",
# #         data=buf,
# #         file_name="sales_trend.png",
# #         mime="image/png"
# #     )

# #     st.subheader("Insight")
# #     st.write(insight)

# #     st.subheader("Metrics")
# #     st.write(df.head())
# #     st.write("Total rows:", len(df))

# import streamlit as st
# import matplotlib.pyplot as plt
# from agent import run_agent

# st.title("📊 Market Trend Analyzer")

# # 🔷 SELECT ANALYSIS TYPE (BUTTONS)
# analysis_type = st.radio(
#     "Select Analysis Type",
#     ["Normal Trend", "Category-wise Trend", "Region-wise Trend"]
# )

# # 🔷 FILE UPLOAD
# file = st.file_uploader("Upload CSV", type=["csv"])

# if file is not None:
#     df, trend, insight = run_agent(file)

#     st.subheader("Trend")
#     st.success(trend)

#     df = df.sort_values("Order Date")

#     # 🔥 GRAPH BASED ON SELECTION
#     fig, ax = plt.subplots()

#     if analysis_type == "Normal Trend":
#         # ax.plot(df["Order Date"], df["Sales"])
#         # 🔷 Monthly grouping
#         df["Month"] = df["Order Date"].dt.to_period("M")
#         monthly_sales = df.groupby("Month")["Sales"].sum()
#         monthly_sales.index = monthly_sales.index.astype(str)

#         ax.plot(monthly_sales.index, monthly_sales.values, marker='o')
#         ax.set_title("Monthly Sales Trend")
#         ax.set_title("Overall Sales Trend")

#     elif analysis_type == "Category-wise Trend":
#         for cat in df["Category"].unique():
#             data = df[df["Category"] == cat]

#             data["Month"] = data["Order Date"].dt.to_period("M")
#             monthly = data.groupby("Month")["Sales"].sum()
#             monthly.index = monthly.index.astype(str)

#             ax.plot(monthly.index, monthly.values, label=cat)

#         ax.legend()
#         ax.set_title("Category-wise Monthly Trend")

#     elif analysis_type == "Region-wise Trend":
#         for reg in df["Region"].unique():
#             data = df[df["Region"] == reg]

#             data["Month"] = data["Order Date"].dt.to_period("M")
#             monthly = data.groupby("Month")["Sales"].sum()
#             monthly.index = monthly.index.astype(str)

#             ax.plot(monthly.index, monthly.values, label=reg)

#         ax.legend()
#         ax.set_title("Region-wise Monthly Trend")
#     ax.tick_params(axis='x', rotation=45)
#     st.pyplot(fig)

#     # 🔷 INSIGHT
#     st.subheader("Insight")
#     st.write(insight)

#     # 🔷 METRICS
#     st.subheader("Metrics")
#     st.write("Total rows:", len(df))
#     st.write(df.head())

import streamlit as st
import matplotlib.pyplot as plt
from agent import run_agent

st.title("📊 Market Trend Analyzer")

# 🔷 SELECT ANALYSIS TYPE
analysis_type = st.radio(
    "Select Analysis Type",
    ["Normal Trend", "Category-wise Trend", "Region-wise Trend"]
)

# 🔷 SELECT CHART TYPE
chart_type = st.selectbox(
    "Select Chart Type",
    ["Line", "Bar", "Scatter"]
)

# 🔷 FILE UPLOAD
file = st.file_uploader("Upload CSV", type=["csv"])

if file is not None:
    df, trend, insight = run_agent(file)

    st.subheader("Trend")
    st.success(trend)

    df = df.sort_values("Order Date")

    # 🔷 CREATE MONTH COLUMN
    df["Month"] = df["Order Date"].dt.to_period("M")

    fig, ax = plt.subplots()

    # 🔥 NORMAL TREND
    if analysis_type == "Normal Trend":
        monthly_sales = df.groupby("Month")["Sales"].sum()
        monthly_sales.index = monthly_sales.index.astype(str)

        if chart_type == "Line":
            ax.plot(monthly_sales.index, monthly_sales.values, marker='o')

        elif chart_type == "Bar":
            ax.bar(monthly_sales.index, monthly_sales.values)

        elif chart_type == "Scatter":
            ax.scatter(monthly_sales.index, monthly_sales.values)

        ax.set_title("Monthly Sales Trend")

    # 🔥 CATEGORY-WISE TREND
    elif analysis_type == "Category-wise Trend":
        for cat in df["Category"].unique():
            data = df[df["Category"] == cat]
            monthly = data.groupby("Month")["Sales"].sum()
            monthly.index = monthly.index.astype(str)

            if chart_type == "Line":
                ax.plot(monthly.index, monthly.values, label=cat)

            elif chart_type == "Bar":
                ax.bar(monthly.index, monthly.values, label=cat)

            elif chart_type == "Scatter":
                ax.scatter(monthly.index, monthly.values, label=cat)


            

        ax.legend()
        ax.set_title("Category-wise Monthly Trend")

    # 🔥 REGION-WISE TREND
    elif analysis_type == "Region-wise Trend":
        for reg in df["Region"].unique():
            data = df[df["Region"] == reg]
            monthly = data.groupby("Month")["Sales"].sum()
            monthly.index = monthly.index.astype(str)

            if chart_type == "Line":
                ax.plot(monthly.index, monthly.values, label=reg)

            elif chart_type == "Bar":
                ax.bar(monthly.index, monthly.values, label=reg)

            elif chart_type == "Scatter":
                ax.scatter(monthly.index, monthly.values, label=reg)
            
        ax.legend()
        ax.set_title("Region-wise Monthly Trend")

    # 🔷 COMMON SETTINGS
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales")
    # Show only some labels (not all)
    for i, label in enumerate(ax.get_xticklabels()):
        if i % 3 != 0:   # show every 3rd label
            label.set_visible(False)

    ax.tick_params(axis='x', rotation=45)
   

    st.pyplot(fig)

    # 🔽 ADD HERE
    import io

    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    buf.seek(0)

    st.download_button(
        label="📥 Download Graph",
        data=buf,
        file_name="sales_trend.png",
        mime="image/png"
    )

    # 🔷 INSIGHT
    st.subheader("Insight")
    st.write(insight)

    # 🔷 METRICS
    st.subheader("Metrics")
    st.write("Total rows:", len(df))
    st.write(df.head())