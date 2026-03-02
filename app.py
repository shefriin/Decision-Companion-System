import streamlit as st
from decision_engine import TravelDecisionEngine
from chat_interface import parse_user_input

st.set_page_config(page_title="India Travel Decision Companion")

st.title(" Travel Decision Companion System - INDIA")

engine = TravelDecisionEngine("C:/Users/hp/Desktop/data/destinations.csv")

user_text = st.text_area("Enter your travel description:")

if st.button("Get Recommendation"):

    if not user_text.strip():
        st.warning("Please enter a description.")
        st.stop()

    parsed = parse_user_input(user_text)

    if parsed is None:
        st.error(
            "⚠️ This system is designed specifically for travel decision-making within India.\n\n"
            "Please describe your travel plans, destination preferences, budget, or interests."
        )
        st.stop()

    weights, mentioned, state, region, budget_type, budget_value = parsed

    # Comparison Mode
    if len(mentioned) >= 2:

        result = engine.compare_destinations(
            mentioned,
            weights,
            budget_type,
            budget_value
        )

        st.subheader("⚖️ Comparison Result")
        st.success(result)

        alternatives = engine.suggest_alternatives(
            weights,
            mentioned,
            state,
            region
        )

        st.subheader("💡 Other Alternatives")
        for _, row in alternatives.iterrows():
            st.write(
                f"- {row['destination']} "
                f"({row['state']}) "
                f"| ₹{row['avg_daily_budget']}"
            )

    else:

        ranked, explanation = engine.recommend(
            weights,
            state,
            region,
            budget_type,
            budget_value
        )

        if ranked is None:
            st.error(explanation[0])
        else:
            st.subheader("🏆 Top Recommended Destinations")

            for _, row in ranked.iterrows():
                st.write(
                    f"- {row['destination']} "
                    f"({row['state']}) "
                    f"| ₹{row['avg_daily_budget']}"
                )

            st.subheader("🧠 Why This Is Recommended")
            st.success(explanation[0])