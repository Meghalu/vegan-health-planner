import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="Vegan Health Tool", page_icon="🌱")

st.title("🌱 Personal Vegan Nutrition Planner")
st.write("Aligning your health reports with your kitchen inventory.")

# 2. Sidebar for Health Reports
st.sidebar.header("Health Markers")
health_focus = st.sidebar.multiselect(
    "Select areas from your health report:",
    ["Low Iron", "High Cholesterol", "Low B12", "Low Vitamin D", "Blood Sugar Balance"]
)

# 3. Main Input Section
st.header("What's in your kitchen?")
inventory = st.text_area("List your available ingredients (e.g., Tofu, Spinach, Lentils, Rice):")

cooking_time = st.slider("Available cooking time (minutes):", 5, 60, 20)

# 4. Simple Logic Engine
if st.button("Generate My Plan"):
    if not inventory:
        st.warning("Please list some ingredients first!")
    else:
        st.subheader("Your Personalized Strategy")
        
        # Displaying Health Advice
        if "Low Iron" in health_focus:
            st.info("💡 **Health Tip:** Pair your greens with citrus (Vitamin C) to boost iron absorption.")
        if "High Cholesterol" in health_focus:
            st.info("💡 **Health Tip:** Prioritize oats and legumes today to increase soluble fiber.")

        # Displaying a Sample Recipe Recommendation
        st.success(f"Based on your {cooking_time} min window, we recommend:")
        st.write(f"**A 'One-Pan' Scramble using:** {inventory}")
        st.write("- **Method:** Saute ingredients with turmeric and black pepper.")
        st.write("- **Efficiency:** Uses minimal dishes and hits your nutritional markers.")

# 5. Visual Goal Tracker
st.progress(65)
st.caption("Daily Nutrient Goal Completion: 65%")
