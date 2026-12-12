
import streamlit as st

st.set_page_config(
    page_title="Weekly Dinner Planner",
    page_icon="🍽️",
    layout="wide"
)

def display_dinners(data):

    st.title("🍽️ Weekly Dinner Planner")

    week = data.get("week", "")
    meals = data.get("meals", {})

    st.subheader(f"Week of {week}")

    days = [
        "monday",
        "tuesday",
        "wednesday",
        "thursday",
        "friday",
        "saturday",
        "sunday"
    ]

    cols = st.columns(7)

    for col, day in zip(cols, days):

        dinner = meals.get(day, {}).get("dinner", {})

        recipe = dinner.get("recipe", "Not planned")
        chef = dinner.get("chef", "Unassigned")
        url = dinner.get("url", "")

        with col:
            st.markdown(f"### {day.capitalize()}")

            st.markdown(f"**🍽️ {recipe}**")

            st.markdown(f"👨‍🍳 Chef: {chef}")

            if url:
                st.markdown(f"[View Recipe ↗]({url})")
            else:
                st.caption("No recipe link available")


# Example input data
meal_plan = {
    "week": "2026-12-07",
    "meals": {
        "monday": {
            "dinner": {
                "recipe": "Salmon and Broccoli Bowl",
                "chef": "Pete",
                "url": "https://cooking.nytimes.com/recipes/787068090-roasted-salmon-and-broccoli-bowl?smid=share-url"
            }
        },
        "tuesday": {
            "dinner": {
                "recipe": "Lemon-Miso Tofu with Broccoli",
                "chef": "Morgan",
                "url": "https://cooking.nytimes.com/recipes/1026706-lemon-miso-tofu-with-broccoli"
            }
        },
        "wednesday": {
            "dinner": {
                "recipe": "Brown-Butter Orzo with Butternut Squash",
                "chef": "Morgan",
                "url": "https://example.com/chicken-stir-fry"
            }
        },
        "sunday": {
            "dinner": {
                "recipe": "Chicken Cacciatore",
                "chef": "Pete",
                "url": "https://cooking.nytimes.com/recipes/1015416-chicken-cacciatore?smid=share-url"
            }
        }
    }
}

# Render the UI
display_dinners(meal_plan)
