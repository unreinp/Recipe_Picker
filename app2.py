
import streamlit as st

st.set_page_config(
    page_title="Weekly Dinner Planner",
    page_icon="🍽️",
    layout="wide"
)


# ----------------------------------
# DISPLAY DINNER PLANNER
# ----------------------------------

def display_dinners(data):

    st.markdown("""
    <style>
    .day-card {
        background-color: #FFFFFF !important;
        border: 1px solid #E5DED1 !important;
        border-radius: 15px !important;
        padding: 18px 12px !important;
        min-height: 230px;
        box-shadow: 0 3px 10px rgba(0,0,0,0.06);
        text-align: center;
        margin-bottom: 15px;
    }

    .day-name {
        color: #526B50 !important;
        font-size: 18px !important;
        font-weight: bold !important;
        border-bottom: 2px solid #E8E2D7;
        padding-bottom: 10px;
        margin-bottom: 15px;
    }

    .recipe-name {
        color: #3D4038 !important;
        font-size: 15px !important;
        font-weight: bold !important;
        min-height: 65px;
    }

    .chef-name {
        color: #858579 !important;
        font-size: 13px !important;
        margin-top: 12px;
    }

    .recipe-link {
        display: inline-block;
        background-color: #E8EFE4 !important;
        color: #456044 !important;
        padding: 7px 12px;
        border-radius: 8px;
        text-decoration: none !important;
        font-size: 12px;
        margin-top: 12px;
    }

    .stApp {
        background-color: #F7F4ED;
    }
    </style>
    """, unsafe_allow_html=True)

    st.title("🍽️ Weekly Dinner Planner")

    week = data.get("week", "")
    meals = data.get("meals", {})

    st.subheader(f"Week of {week}")

    days = [
        "monday", "tuesday", "wednesday",
        "thursday", "friday", "saturday", "sunday"
    ]

    cols = st.columns(7, gap="small")

    for col, day in zip(cols, days):

        dinner = meals.get(day, {}).get("dinner", {})

        recipe = dinner.get("recipe", "Not planned")
        chef = dinner.get("chef", "Unassigned")
        url = dinner.get("url", "")

        with col:

            link_html = (
                f'<a class="recipe-link" href="{url}" target="_blank">View Recipe ↗</a>'
                if url else
                '<span>No recipe link available</span>'
            )

            card_html = f"""
            <div class="day-card">
                <div class="day-name">{day.capitalize()}</div>
                <div class="recipe-name">🍽️ {recipe}</div>
                <div class="chef-name">👨‍🍳 Chef: {chef}</div>
                {link_html}
            </div>
            """

            st.markdown(card_html, unsafe_allow_html=True)


# ----------------------------------
# WEEKLY MEAL PLAN DATA
# ----------------------------------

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


# ----------------------------------
# RUN APP
# ----------------------------------

display_dinners(meal_plan)
