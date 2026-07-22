import streamlit as st

from recommender import build_rules, generate_recommendations

st.set_page_config(page_title="E-commerce Recommendations", page_icon="🛍️", layout="wide")

st.title("E-commerce Recommendation System")
st.write(
    "This demo uses association rule mining to suggest products that often appear together in customer baskets."
)

transactions = [
    ["Laptop", "Mouse", "USB Cable"],
    ["Laptop", "Mouse"],
    ["Laptop", "Keyboard"],
    ["Mouse", "USB Cable"],
    ["Keyboard", "USB Cable"],
    ["Monitor", "Keyboard"],
    ["Monitor", "Laptop"],
    ["Monitor", "Mouse"],
    ["Headphones", "USB Cable"],
    ["Headphones", "Laptop"],
]

all_items = sorted({item for txn in transactions for item in txn})

with st.sidebar:
    st.header("Mining settings")
    min_support = st.slider("Minimum support", 0.1, 0.6, 0.2, 0.1)
    min_confidence = st.slider("Minimum confidence", 0.3, 1.0, 0.5, 0.1)
    st.caption("Higher thresholds produce fewer but stronger rules.")

rules = build_rules(transactions, min_support=min_support, min_confidence=min_confidence)

selected_items = st.multiselect("Select items in the current basket", all_items, default=["Laptop", "Mouse"])

if selected_items:
    recommendations = generate_recommendations(selected_items, rules)
else:
    recommendations = []

col1, col2 = st.columns([1.1, 0.9])

with col1:
    st.subheader("Recommended add-ons")
    if recommendations:
        for rec in recommendations:
            st.success(f"{rec['item']} — confidence {rec['confidence']:.2f}, support {rec['support']:.2f}")
    else:
        st.info("No strong recommendations were found for this basket yet.")

with col2:
    st.subheader("Association rules")
    if rules:
        rule_data = [
            {
                "If": ", ".join(rule["antecedent"]),
                "Then": ", ".join(rule["consequent"]),
                "Support": rule["support"],
                "Confidence": rule["confidence"],
            }
            for rule in rules[:8]
        ]
        st.dataframe(rule_data, use_container_width=True)
    else:
        st.warning("Try lowering the thresholds to reveal more association rules.")

st.caption("Association rule mining finds patterns such as 'customers who buy A also tend to buy B'.")
