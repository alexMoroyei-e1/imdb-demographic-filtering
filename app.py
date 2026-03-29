import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="IMDb Demographic Filtering App", layout="wide")

st.title("IMDb Demographic Filtering Movie Recommender")
st.write("This app ranks movies using the IMDb weighted rating formula.")

uploaded_file = st.file_uploader("Upload IMDb Movies CSV file", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file, encoding="latin1", engine="python", on_bad_lines="skip")

        st.subheader("Raw Dataset")
        st.dataframe(df.head())

        # Clean column names
        df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

        # Rename columns
        df.rename(columns={
            'number_of_votes': 'vote_count',
            'rating': 'vote_average'
        }, inplace=True)

        # Check required columns
        required_cols = ['movie_name', 'vote_count', 'vote_average', 'genre', 'year', 'duration_min']
        missing_cols = [col for col in required_cols if col not in df.columns]

        if missing_cols:
            st.error(f"Missing required columns: {missing_cols}")
        else:
            # Convert numeric columns
            df['vote_count'] = pd.to_numeric(df['vote_count'], errors='coerce').fillna(0)
            df['vote_average'] = pd.to_numeric(df['vote_average'], errors='coerce').fillna(0)

            # Compute C and m
            C = df['vote_average'].mean()
            m = df['vote_count'].quantile(0.90)

            st.write(f"**Mean Rating (C):** {C:.2f}")
            st.write(f"**Minimum Votes Threshold (m):** {m:.2f}")

            # Filter qualified movies
            qualified = df[df['vote_count'] >= m].copy()

            # Weighted rating formula
            def weighted_rating(x, m=m, C=C):
                v = x['vote_count']
                R = x['vote_average']
                return (v / (v + m) * R) + (m / (v + m) * C)

            qualified['score'] = qualified.apply(weighted_rating, axis=1)

            top_10 = qualified.sort_values('score', ascending=False)[
                ['movie_name', 'vote_count', 'vote_average', 'score', 'genre', 'year', 'duration_min']
            ].head(10)

            st.subheader("Top 10 Movies by Weighted Rating")
            st.dataframe(top_10)

            st.subheader("Bar Chart of Top 10 Movies")
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.bar(top_10['movie_name'], top_10['score'])
            ax.set_title("Top 10 Movies by Weighted Rating")
            ax.set_xlabel("Movie Name")
            ax.set_ylabel("Weighted Rating Score")
            plt.xticks(rotation=45, ha='right')
            plt.tight_layout()
            st.pyplot(fig)

    except Exception as e:
        st.error(f"An error occurred: {e}")
else:
    st.info("Please upload your IMDb CSV dataset to continue.")