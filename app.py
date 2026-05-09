
"""import os
import pandas as pd
import streamlit as st
from transformers import pipeline
from utils.preprocessing import preprocess_text
from utils.risk_assessment import assess_risk

# ------------------ STREAMLIT SETUP ------------------
st.set_page_config(page_title="Mental Health Text Analyzer", layout="centered")
st.title("🧠 Mental Health Text Analyzer")

# ------------------ LOAD MODELS ------------------
@st.cache_resource
def load_models():
    sentiment_model = pipeline("sentiment-analysis")
    emotion_model = pipeline(
        "text-classification",
        model="bhadresh-savani/distilbert-base-uncased-emotion",
        return_all_scores=True
    )
    return sentiment_model, emotion_model

sentiment_model, emotion_model = load_models()

# ------------------ CSV INITIALIZATION ------------------
csv_file = os.path.join("data", "analysis_history.csv")
if not os.path.exists(csv_file) or os.path.getsize(csv_file) == 0:
    df = pd.DataFrame(columns=[
        "Text",
        "Preprocessed_Text",
        "Sentiment_Label",
        "Sentiment_Score",
        "Dominant_Emotion",
        "Risk_Level"
    ])
    df.to_csv(csv_file, index=False)

# ------------------ TABS ------------------
tab1, tab2 = st.tabs(["Analyze", "History"])

# ------------------ ANALYZE TAB ------------------
with tab1:
    st.write("Enter any text (journal entry, tweet, or message) to analyze its sentiment and emotional tone.")
    user_input = st.text_area(
        "✍️ Enter your text here:",
        height=150,
        key="analyze_input"
    )

    if st.button("🔍 Analyze", key="analyze_button"):
        if not user_input.strip():
            st.warning("⚠️ Please enter some text before analyzing.")
        else:
            with st.spinner("Analyzing... please wait..."):
                # Preprocess
                text = preprocess_text(user_input)

                # Sentiment Analysis
                sentiment = sentiment_model(text)[0]
                st.subheader("📝 Sentiment Analysis")
                st.write(f"**Label:** {sentiment['label']}")
                st.write(f"**Confidence:** {sentiment['score']*100:.2f}%")

                # Emotion Analysis
                emotions = emotion_model(text)[0]
                sorted_emotions = sorted(emotions, key=lambda x: x['score'], reverse=True)
                st.subheader("💬 Emotion Breakdown")
                for emo in sorted_emotions:
                    st.write(f"- {emo['label']}: {emo['score']*100:.2f}%")

                # Risk Assessment
                dominant_emotion = sorted_emotions[0]['label']
                risk = assess_risk(dominant_emotion, sentiment['label'])
                st.subheader("🚨 Mental Health Risk Level")
                st.write(f"**Risk Assessment:** {risk}")

                # Save to CSV
                data_row = {
                    "Text": user_input,
                    "Preprocessed_Text": text,
                    "Sentiment_Label": sentiment['label'],
                    "Sentiment_Score": sentiment['score'],
                    "Dominant_Emotion": dominant_emotion,
                    "Risk_Level": risk
                }

                df = pd.read_csv(csv_file)
                df = pd.concat([df, pd.DataFrame([data_row])], ignore_index=True)
                df.to_csv(csv_file, index=False)
                st.success("✅ Analysis saved to history.")


# ------------------ HISTORY TAB ------------------
with tab2:
    st.subheader("📊 Analysis History")

    if os.path.exists(csv_file) and os.path.getsize(csv_file) > 0:
        df = pd.read_csv(csv_file)
        st.dataframe(df)

        # Add Clear History button
        if st.button("🗑️ Clear History", key="clear_history_button"):
            # Reset CSV to just headers
            df = pd.DataFrame(columns=[
                "Text",
                "Preprocessed_Text",
                "Sentiment_Label",
                "Sentiment_Score",
                "Dominant_Emotion",
                "Risk_Level"
            ])
            df.to_csv(csv_file, index=False)
            st.success("✅ History cleared!")

            # Reload the empty CSV to display the updated table
            df = pd.read_csv(csv_file)
            st.dataframe(df)

    else:
        st.info("No analysis history found. Perform some analyses first!")"""




import os
import pandas as pd
import streamlit as st
from transformers import pipeline
from utils.preprocessing import preprocess_text
from utils.risk_assessment import assess_risk

# ------------------ STREAMLIT SETUP ------------------
st.set_page_config(page_title="🧠 Mental Health Analyzer", layout="centered")
st.markdown(
    "<h1 style='text-align:center; color:#3E8E7E;'>🧠 Mental Health Text Analyzer</h1>",
    unsafe_allow_html=True,
)

# ------------------ LOAD MODELS ------------------
@st.cache_resource
def load_models():
    sentiment_model = pipeline("sentiment-analysis")
    emotion_model = pipeline(
        "text-classification",
        model="bhadresh-savani/distilbert-base-uncased-emotion",
        return_all_scores=True
    )
    return sentiment_model, emotion_model

sentiment_model, emotion_model = load_models()

# ------------------ CSV INITIALIZATION ------------------
csv_file = os.path.join("data", "analysis_history.csv")
if not os.path.exists("data"):
    os.makedirs("data")

if not os.path.exists(csv_file) or os.path.getsize(csv_file) == 0:
    df = pd.DataFrame(columns=[
        "Text",
        "Preprocessed_Text",
        "Sentiment_Label",
        "Sentiment_Score",
        "Dominant_Emotion",
        "Risk_Level"
    ])
    df.to_csv(csv_file, index=False)

# ------------------ TABS ------------------
tab1, tab2, tab3 = st.tabs(["Analyze", "History", "💡 Suggestions"])


# ------------------ ANALYZE TAB ------------------
with tab1:
    st.markdown("### ✍️ Enter any text below to analyze:")
    user_input = st.text_area("", height=150, placeholder="Type or paste your thoughts here...")

    if st.button("🔍 Analyze Now", use_container_width=True):
        if not user_input.strip():
            st.warning("⚠️ Please enter some text before analyzing.")
        else:
            with st.spinner("Analyzing... please wait..."):
                text = preprocess_text(user_input)
                sentiment = sentiment_model(text)[0]
                emotions = emotion_model(text)[0]
                sorted_emotions = sorted(emotions, key=lambda x: x['score'], reverse=True)
                dominant_emotion = sorted_emotions[0]['label']
                risk = assess_risk(dominant_emotion, sentiment['label'])

                st.markdown("### 🧾 Analysis Results")
                col1, col2, col3 = st.columns(3)

                with col1:
                    st.markdown(
                        f"<div style='background:#000000;padding:15px;border-radius:10px;'><b>Sentiment:</b><br>{sentiment['label']} ({sentiment['score']*100:.2f}%)</div>",
                        unsafe_allow_html=True,
                    )
                with col2:
                    st.markdown(
                        f"<div style='background:#000000;padding:15px;border-radius:10px;'><b>Dominant Emotion:</b><br>{dominant_emotion}</div>",
                        unsafe_allow_html=True,
                    )
                with col3:
                    color = "#28121E" if 'High' in risk else "#021602" if 'Moderate' in risk else "#060424"
                    st.markdown(
                        f"<div style='background:{color};padding:15px;border-radius:10px;'><b>Risk Level:</b><br>{risk}</div>",
                        unsafe_allow_html=True,
                    )

                # ---- Emotion Breakdown ----
                st.markdown("### 💬 Emotion Breakdown")
                for emo in sorted_emotions:
                    st.progress(emo['score'])
                    st.write(f"**{emo['label']}** — {emo['score']*100:.2f}%")

                # ---- Save to History ----
                data_row = {
                    "Text": user_input,
                    "Preprocessed_Text": text,
                    "Sentiment_Label": sentiment['label'],
                    "Sentiment_Score": sentiment['score'],
                    "Dominant_Emotion": dominant_emotion,
                    "Risk_Level": risk
                }
                df = pd.read_csv(csv_file)
                df = pd.concat([df, pd.DataFrame([data_row])], ignore_index=True)
                df.to_csv(csv_file, index=False)

                st.success("✅ Analysis saved to history.")


# ------------------ HISTORY TAB ------------------
with tab2:
    st.subheader("📜 Previous Analyses")

    if os.path.exists(csv_file) and os.path.getsize(csv_file) > 0:
        df = pd.read_csv(csv_file)
        st.dataframe(df, use_container_width=True)

        # ---------------- Buttons ----------------
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("🗑️ Clear History", use_container_width=True):
                df = pd.DataFrame(columns=[
                    "Text",
                    "Preprocessed_Text",
                    "Sentiment_Label",
                    "Sentiment_Score",
                    "Dominant_Emotion",
                    "Risk_Level"
                ])
                df.to_csv(csv_file, index=False)
                st.success("✅ History cleared!")

        with col2:
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("⬇️ Download History",
                               data=csv,
                               file_name="analysis_history.csv",
                               mime="text/csv",
                               use_container_width=True)

        st.markdown("---")

        # ---------------- Data Visualizations ----------------
        st.subheader("📊 Data Visualization")

        # 1️⃣ Sentiment Distribution
        st.markdown("#### Sentiment Distribution")
        sentiment_counts = df["Sentiment_Label"].value_counts()
        st.bar_chart(sentiment_counts)

        # 2️⃣ Emotion Distribution
        st.markdown("#### Dominant Emotion Breakdown")
        emotion_counts = df["Dominant_Emotion"].value_counts()
        st.pyplot(emotion_counts.plot.pie(autopct="%1.1f%%", figsize=(4, 4)).get_figure())

        # 3️⃣ Risk Level Trend
        st.markdown("#### Risk Level Over Entries")
        risk_map = {"Low Risk": 1, "Moderate Risk": 2, "High Risk": 3}
        df["Risk_Score"] = df["Risk_Level"].map(risk_map)
        st.line_chart(df["Risk_Score"], height=250)

    else:
        st.info("No analysis history found yet. Perform an analysis to get started!")

# ------------------ SUGGESTIONS TAB ------------------
with tab3:
    st.subheader("💡 Personalized Suggestions")

    if os.path.exists(csv_file) and os.path.getsize(csv_file) > 0:
        df = pd.read_csv(csv_file)

        if not df.empty:
            # Get last analysis result
            last_row = df.iloc[-1]
            sentiment = last_row["Sentiment_Label"]
            emotion = last_row["Dominant_Emotion"]

            st.markdown(f"**🧠 Last Analyzed Sentiment:** {sentiment}")
            st.markdown(f"**💬 Dominant Emotion:** {emotion}")
            st.write("---")

            # Define suggestions
            suggestions = {
                "joy": [
                    "Keep a gratitude journal to maintain your positive mood.",
                    "Share your happiness with friends or family.",
                    "Engage in creative hobbies that inspire you."
                ],
                "sadness": [
                    "Talk to someone you trust about your feelings.",
                    "Try doing light physical activity like walking.",
                    "Listen to uplifting or calming music.",
                    "Consider journaling your thoughts for self-reflection."
                ],
                "anger": [
                    "Take deep breaths before reacting to situations.",
                    "Try short meditation or breathing exercises.",
                    "Engage in physical activities to release tension.",
                    "Write down what triggered your anger and reflect calmly."
                ],
                "fear": [
                    "Try grounding techniques to stay present.",
                    "Talk about your fears with a friend or counselor.",
                    "Challenge negative thoughts with positive affirmations."
                ],
                "love": [
                    "Spend time with loved ones and nurture relationships.",
                    "Express appreciation and gratitude openly.",
                    "Do acts of kindness for others."
                ],
                "surprise": [
                    "Take time to process unexpected changes.",
                    "Embrace flexibility and curiosity about new experiences."
                ],
                "neutral": [
                    "Keep exploring new experiences to bring balance.",
                    "Maintain mindfulness to stay emotionally aware."
                ]
            }

            # Fallback suggestion set
            default_suggestions = [
                "Practice mindfulness and self-care daily.",
                "Ensure you get enough rest and hydration.",
                "Maintain a regular sleep schedule and balanced diet."
            ]

            # Display personalized suggestions
            st.subheader("🪄 Recommended Actions for You:")
            if emotion.lower() in suggestions:
                for s in suggestions[emotion.lower()]:
                    st.markdown(f"✅ {s}")
            else:
                for s in default_suggestions:
                    st.markdown(f"✅ {s}")

            # Sentiment-based extra advice
            st.write("---")
            if sentiment.lower() == "negative":
                st.warning("💭 You seem to be experiencing some negative thoughts. Remember, reaching out to someone or journaling can help.")
            elif sentiment.lower() == "positive":
                st.success("🌟 Keep up the positivity! Continue doing what makes you happy and fulfilled.")
            else:
                st.info("😌 You seem calm and balanced. Stay consistent with healthy habits.")
        else:
            st.info("No previous analyses found. Run an analysis first to get personalized suggestions.")
    else:
        st.info("No analysis data available yet. Please analyze some text first.")
