
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Amazon Sentiment Analysis",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("amazon_sentiment_analysis.csv")

df = load_data()

df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
df["sentiment_score"] = pd.to_numeric(df["sentiment_score"], errors="coerce")
df["main_category"] = df["category"].astype(str).str.split("|").str[0]


st.title("📊 Amazon Product Review Sentiment Analysis")
st.markdown("### Understanding Customer Opinions and Emotions")
st.markdown("---")

st.sidebar.title("Dashboard Filters")

sentiments = ["All"] + sorted(df["sentiment"].dropna().unique().tolist())
selected_sentiment = st.sidebar.selectbox(
    "Select Sentiment",
    sentiments
)

emotions = ["All"] + sorted(df["dominant_emotion"].dropna().unique().tolist())
selected_emotion = st.sidebar.selectbox(
    "Select Emotion",
    emotions
)

categories = ["All"] + sorted(df["main_category"].dropna().unique().tolist())
selected_category = st.sidebar.selectbox(
    "Select Product Category",
    categories
)

filtered_df = df.copy()

if selected_sentiment != "All":
    filtered_df = filtered_df[
        filtered_df["sentiment"] == selected_sentiment
    ]

if selected_emotion != "All":
    filtered_df = filtered_df[
        filtered_df["dominant_emotion"] == selected_emotion
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["main_category"] == selected_category
    ]

total_reviews = len(filtered_df)
positive_reviews = (filtered_df["sentiment"] == "Positive").sum()
negative_reviews = (filtered_df["sentiment"] == "Negative").sum()
neutral_reviews = (filtered_df["sentiment"] == "Neutral").sum()

positive_percentage = (
    positive_reviews / total_reviews * 100
    if total_reviews > 0 else 0
)

average_rating = filtered_df["rating"].mean()

st.subheader("Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Reviews", f"{total_reviews:,}")
c2.metric("Positive Reviews", f"{positive_reviews:,}")
c3.metric("Negative Reviews", f"{negative_reviews:,}")
c4.metric("Positive Sentiment", f"{positive_percentage:.1f}%")

st.markdown("---")

st.subheader("Sentiment Analysis")

col1, col2 = st.columns(2)

with col1:
    sentiment_counts = filtered_df["sentiment"].value_counts().reset_index()
    sentiment_counts.columns = ["Sentiment", "Count"]

    fig = px.pie(
        sentiment_counts,
        names="Sentiment",
        values="Count",
        title="Sentiment Distribution",
        hole=0.45,
        color="Sentiment",
        color_discrete_map={
            "Positive": "#2ECC71",
            "Negative": "#E74C3C",
            "Neutral": "#F1C40F"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        sentiment_counts,
        x="Sentiment",
        y="Count",
        color="Sentiment",
        title="Sentiment Count",
        text="Count",
        color_discrete_map={
            "Positive": "#2ECC71",
            "Negative": "#E74C3C",
            "Neutral": "#F1C40F"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

st.subheader("Customer Emotion Analysis")

emotion_counts = (
    filtered_df["dominant_emotion"]
    .value_counts()
    .reset_index()
)

emotion_counts.columns = ["Emotion", "Count"]

fig = px.bar(
    emotion_counts,
    x="Emotion",
    y="Count",
    color="Emotion",
    title="Distribution of Dominant Emotions",
    text="Count"
)

fig.update_layout(showlegend=False)
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

st.subheader("Product Rating Analysis")

col3, col4 = st.columns(2)

with col3:
    rating_data = filtered_df.dropna(subset=["rating"])

    fig = px.histogram(
        rating_data,
        x="rating",
        nbins=10,
        title="Rating Distribution",
        color_discrete_sequence=["#3498DB"]
    )

    st.plotly_chart(fig, use_container_width=True)

with col4:
    if not rating_data.empty:
        avg_rating = rating_data.groupby("sentiment")["rating"].mean().reset_index()

        fig = px.bar(
            avg_rating,
            x="sentiment",
            y="rating",
            color="sentiment",
            title="Average Rating by Sentiment",
            text_auto=".2f"
        )

        st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

st.subheader("Product Category Analysis")

category_data = (
    filtered_df.groupby("main_category")
    .size()
    .reset_index(name="Reviews")
    .sort_values("Reviews", ascending=False)
)

fig = px.bar(
    category_data,
    x="main_category",
    y="Reviews",
    title="Reviews by Product Category",
    color="Reviews",
    text="Reviews"
)

fig.update_layout(xaxis_title="Product Category")
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

st.subheader("Customer Review Details")

search_text = st.text_input("Search reviews or product names")

review_data = filtered_df.copy()

if search_text:
    review_data = review_data[
        review_data["review_text"].astype(str).str.contains(
            search_text, case=False, na=False
        )
        | review_data["product_name"].astype(str).str.contains(
            search_text, case=False, na=False
        )
    ]

display_columns = [
    "product_name",
    "rating",
    "sentiment",
    "dominant_emotion",
    "review_text"
]

st.dataframe(
    review_data[display_columns],
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

st.subheader("Project Insights")

if total_reviews > 0:
    st.write(f"Total reviews analyzed: **{total_reviews:,}**")
    st.write(f"Positive reviews: **{positive_reviews:,}**")
    st.write(f"Negative reviews: **{negative_reviews:,}**")
    st.write(f"Neutral reviews: **{neutral_reviews:,}**")

    if pd.notna(average_rating):
        st.write(f"Average product rating: **{average_rating:.2f} / 5**")

    if not emotion_counts.empty:
        st.write(
            f"Most common emotion: **{emotion_counts.iloc[0]['Emotion']}**"
        )
else:
    st.info("No records found for the selected filters.")

st.markdown("---")

st.caption("Amazon Product Review Sentiment Analysis | Built with Python, Pandas, Plotly and Streamlit")
