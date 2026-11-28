
import calendar
import csv
import io
from datetime import date, datetime, timedelta

import streamlit as st
import pandas as pd

from habit_manager import (
    get_habits,
    add_habit,
    update_habit,
    delete_habit,
    check_in_habit,
)
from streak_calculator import (
    calculate_current_streak,
    calculate_longest_streak,
    calculate_monthly_rate,
)


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Momentum | Habit Tracker",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------
# DESIGN SYSTEM
# ---------------------------------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --background: #0b0d17;
        --surface: #131625;
        --surface-light: #1a1e30;
        --border: #272c42;
        --text: #f4f5fb;
        --muted: #9299b2;
        --purple: #a78bfa;
        --mint: #6ee7b7;
        --coral: #fb9b9b;
    }

    .stApp {
        background:
            radial-gradient(circle at 85% 0%, rgba(139, 92, 246, 0.13), transparent 28%),
            radial-gradient(circle at 0% 40%, rgba(45, 212, 191, 0.06), transparent 25%),
            var(--background);
        color: var(--text);
        font-family: 'DM Sans', sans-serif;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        background: #101322;
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
    }

    h1, h2, h3, p, label {
        font-family: 'DM Sans', sans-serif !important;
    }

    h1 {
        color: var(--text) !important;
        font-weight: 800 !important;
        letter-spacing: -1.5px !important;
    }

    h2, h3 {
        color: var(--text) !important;
        font-weight: 700 !important;
    }

    p, label, .stMarkdown {
        color: var(--text);
    }

    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #191e31, #141827);
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 20px;
    }

    [data-testid="stMetricLabel"] {
        color: var(--muted) !important;
        font-size: 0.85rem !important;
    }

    [data-testid="stMetricValue"] {
        color: var(--text) !important;
        font-weight: 800 !important;
    }

    [data-testid="stMetricDelta"] {
        color: var(--mint) !important;
    }

    .brand {
        font-family: 'Manrope', sans-serif;
        font-size: 1.65rem;
        font-weight: 800;
        letter-spacing: -1px;
        color: #ffffff;
        margin-bottom: 2px;
    }

    .brand-mark {
        color: var(--purple);
    }

    .brand-caption {
        color: var(--muted);
        font-size: 0.78rem;
        margin-bottom: 28px;
    }

    .eyebrow {
        color: var(--purple);
        text-transform: uppercase;
        font-size: 0.72rem;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 8px;
    }

    .page-title {
        font-size: 2.2rem;
        font-weight: 800;
        letter-spacing: -1.5px;
        color: var(--text);
        margin-bottom: 4px;
    }

    .page-subtitle {
        color: var(--muted);
        font-size: 0.96rem;
        margin-bottom: 26px;
    }

    .section-title {
        color: var(--text);
        font-size: 1.15rem;
        font-weight: 700;
        margin: 18px 0 12px 0;
    }

    .habit-card {
        background: linear-gradient(145deg, #191e31, #141827);
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 19px;
        margin-bottom: 12px;
    }

    .habit-name {
        font-size: 1.05rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 5px;
    }

    .habit-meta {
        color: var(--muted);
        font-size: 0.82rem;
    }

    .habit-number {
        font-size: 1.55rem;
        font-weight: 800;
        color: var(--mint);
    }

    .soft-card {
        background: #151a2a;
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 20px;
    }

    .welcome-card {
        background: linear-gradient(120deg, #252044, #182b38);
        border: 1px solid #38345d;
        border-radius: 22px;
        padding: 27px;
        margin-bottom: 25px;
    }

    .welcome-title {
        font-size: 1.65rem;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: -0.8px;
        margin-bottom: 7px;
    }

    .welcome-text {
        color: #c2c5d8;
        font-size: 0.92rem;
    }

    .calendar-cell {
        min-height: 88px;
        border: 1px solid var(--border);
        background: #151a2a;
        border-radius: 12px;
        padding: 9px;
        margin-bottom: 8px;
    }

    .calendar-cell.today {
        border: 1px solid var(--purple);
        background: #24203b;
    }

    .calendar-cell.completed {
        border: 1px solid #286b58;
        background: #142c29;
    }

    .calendar-cell.empty {
        background: transparent;
        border: 1px dashed #252a3c;
        opacity: 0.35;
    }

    .calendar-date {
        color: #f4f5fb;
        font-weight: 700;
        font-size: 0.9rem;
    }

    .calendar-status {
        color: var(--muted);
        font-size: 0.68rem;
        margin-top: 12px;
    }

    .calendar-cell.completed .calendar-status {
        color: var(--mint);
    }

    .calendar-cell.today .calendar-status {
        color: var(--purple);
    }

    .stButton > button {
        border-radius: 11px;
        border: 1px solid #373c55;
        background: #20253a;
        color: #f4f5fb;
        font-weight: 600;
        min-height: 40px;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        border-color: var(--purple);
        color: #ffffff;
        background: #30294b;
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(100deg, #8b5cf6, #6d5ce7);
        border: none;
        color: #ffffff;
    }

    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(100deg, #9b72ff, #806eff);
    }

    .stTextInput input,
    .stSelectbox div[data-baseweb="select"],
    .stDateInput input,
    .stNumberInput input {
        background: #171c2d !important;
        color: #ffffff !important;
        border-color: var(--border) !important;
        border-radius: 10px !important;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--border);
        border-radius: 14px;
        overflow: hidden;
    }

    [data-testid="stProgressBar"] > div {
        background: #292e43;
        border-radius: 20px;
    }

    [data-testid="stProgressBar"] > div > div {
        background: linear-gradient(90deg, #8b5cf6, #6ee7b7);
        border-radius: 20px;
    }

    hr {
        border-color: var(--border);
    }

    footer {
        visibility: hidden;
    }

    #MainMenu {
        visibility: hidden;
    }

    .footer-note {
        color: #737b98;
        font-size: 0.76rem;
        text-align: center;
        padding: 24px 0 8px 0;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# HELPERS
# ---------------------------------------------------------

def load_habits():
    try:
        habits = get_habits()
        return habits if isinstance(habits, list) else []
    except Exception as error:
        st.error(f"Unable to load your habits: {error}")
        return []


def parse_checkin_date(checkin):
    if isinstance(checkin, str):
        raw_date = checkin
    elif isinstance(checkin, dict):
        raw_date = checkin.get("date", "")
    else:
        return None

    try:
        return date.fromisoformat(str(raw_date)[:10])
    except (ValueError, TypeError):
        return None


def get_completed_dates(habit):
    completed = set()

    for item in habit.get("check_ins", []):
        parsed = parse_checkin_date(item)
        if parsed:
            completed.add(parsed)

    return completed


def habit_frequency_label(frequency):
    labels = {
        "daily": "Every day",
        "weekdays": "Monday – Friday",
        "weekly": "Once a week",
    }
    return labels.get(str(frequency).lower(), str(frequency).title())


def get_average_completion(habits):
    if not habits:
        return 0

    rates = []

    for habit in habits:
        try:
            rates.append(
                float(calculate_monthly_rate(habit))
            )
        except Exception:
            rates.append(0)

    return round(sum(rates) / len(rates))


def safe_streak(function, habit):
    try:
        return int(function(habit))
    except Exception:
        return 0


def show_page_heading(eyebrow, title, subtitle):
    st.markdown(
        f"""
        <div class="eyebrow">{eyebrow}</div>
        <div class="page-title">{title}</div>
        <div class="page-subtitle">{subtitle}</div>
        """,
        unsafe_allow_html=True,
    )


def show_habit_card(habit, index):
    name = habit.get("name", "Untitled habit")
    frequency = habit_frequency_label(habit.get("frequency", "daily"))
    current = safe_streak(calculate_current_streak, habit)
    longest = safe_streak(calculate_longest_streak, habit)

    st.markdown(
        f"""
        <div class="habit-card">
            <div class="habit-name">{name}</div>
            <div class="habit-meta">{frequency}</div>
            <hr>
            <div style="display:flex; gap:35px;">
                <div>
                    <div class="habit-number">{current}</div>
                    <div class="habit-meta">Current streak</div>
                </div>
                <div>
                    <div class="habit-number">{longest}</div>
                    <div class="habit-meta">Best streak</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_calendar_cell(day_number, status, extra_class=""):
    st.markdown(
        f"""
        <div class="calendar-cell {extra_class}">
            <div class="calendar-date">{day_number}</div>
            <div class="calendar-status">{status}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------
# SIDEBAR NAVIGATION
# ---------------------------------------------------------

with st.sidebar:
    st.markdown(
        """
        <div class="brand"><span class="brand-mark">✦</span> Momentum</div>
        <div class="brand-caption">Small steps. Real progress.</div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### YOUR SPACE")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "My Habits",
            "Check In",
            "Calendar",
            "History",
        ],
        label_visibility="collapsed",
    )

    st.divider()

    st.markdown(
        f"""
        <div class="habit-meta">
            TODAY<br>
            <strong style="color:#f4f5fb;font-size:1rem;">
                {date.today().strftime("%A, %d %B")}
            </strong>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    st.caption("Your progress belongs to you.")


# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

habits = load_habits()
today = date.today()


# ---------------------------------------------------------
# DASHBOARD
# ---------------------------------------------------------

if page == "Dashboard":

    show_page_heading(
        "YOUR PERSONAL SPACE",
        "Your momentum starts here.",
        "Build consistency through small actions, one day at a time.",
    )

    st.markdown(
        f"""
        <div class="welcome-card">
            <div class="eyebrow">A fresh opportunity</div>
            <div class="welcome-title">Make today count ✦</div>
            <div class="welcome-text">
                You don't need a perfect routine. You just need to keep showing up.
                <br>{today.strftime("%A, %d %B %Y")}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    total_habits = len(habits)
    total_checkins = sum(
        len(habit.get("check_ins", []))
        for habit in habits
    )
    completed_today = sum(
        1 for habit in habits
        if today in get_completed_dates(habit)
    )
    average_rate = get_average_completion(habits)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Active habits", total_habits)
    col2.metric("Completed today", f"{completed_today}/{total_habits}")
    col3.metric("Total check-ins", total_checkins)
    col4.metric("Monthly consistency", f"{average_rate}%")

    st.markdown('<div class="section-title">Your daily progress</div>', unsafe_allow_html=True)

    if total_habits:
        daily_progress = completed_today / total_habits
        st.progress(daily_progress)
        st.caption(
            f"You have completed {completed_today} out of "
            f"{total_habits} habits today."
        )
    else:
        st.info("Start by creating your first habit.")

    st.markdown('<div class="section-title">Your habits</div>', unsafe_allow_html=True)

    if habits:
        for index, habit in enumerate(habits):
            left, right = st.columns([4, 1])

            with left:
                show_habit_card(habit, index)

            with right:
                already_done = today in get_completed_dates(habit)

                if already_done:
                    st.success("Completed")
                elif st.button(
                    "＋ Check in",
                    key=f"dashboard_checkin_{habit.get('id', index)}",
                    use_container_width=True,
                ):
                    try:
                        check_in_habit(habit["id"])
                        st.success(f"{habit['name']} completed!")
                        st.rerun()
                    except Exception as error:
                        st.error(f"Could not save check-in: {error}")

    else:
        st.markdown(
            """
            <div class="soft-card">
                <div class="habit-name">Your journey starts with one habit.</div>
                <div class="habit-meta">
                    Add something meaningful that you want to do consistently.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.button("Create your first habit", type="primary"):
            st.session_state["navigate_to_habits"] = True
            st.rerun()

    if st.session_state.pop("navigate_to_habits", False):
        st.info("Choose **My Habits** from the sidebar to create your first habit.")

    st.markdown('<div class="section-title">Your weekly activity</div>', unsafe_allow_html=True)

    # Build the last-seven-days chart in chronological order.
    weekday_order = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    weekly_rows = []

    for offset in range(6, -1, -1):
        chart_day = today - timedelta(days=offset)

        # Count each habit at most once per date.
        # Valid weekend check-ins for daily and weekly habits are included.
        checkin_count = sum(
            1
            for habit in habits
            if chart_day in get_completed_dates(habit)
        )

        weekly_rows.append(
            {
                "Date": chart_day,
                "Day": chart_day.strftime("%a"),
                "Check-ins": checkin_count,
            }
        )

    if habits:
        weekly_data = pd.DataFrame(weekly_rows)

        # Explicit chronological weekday ordering.
        weekly_data["Day"] = pd.Categorical(
            weekly_data["Day"],
            categories=weekday_order,
            ordered=True,
        )

        weekly_data = weekly_data.sort_values("Date")

        st.bar_chart(
            weekly_data,
            x="Day",
            y="Check-ins",
            use_container_width=True,
        )
    else:
        st.caption("Your weekly activity chart will appear once you start checking in.")

# ---------------------------------------------------------
# MY HABITS
# ---------------------------------------------------------

elif page == "My Habits":

    show_page_heading(
        "BUILD YOUR ROUTINE",
        "My habits",
        "Create, update and organise the routines you want to build.",
    )

    with st.expander("＋ Create a new habit", expanded=not habits):

        with st.form("create_habit_form", clear_on_submit=True):

            new_name = st.text_input(
                "Habit name",
                placeholder="Example: Read for 20 minutes",
                max_chars=60,
            )

            new_frequency = st.selectbox(
                "How often?",
                ["daily", "weekdays", "weekly"],
                format_func=lambda value: {
                    "daily": "Every day",
                    "weekdays": "Monday – Friday",
                    "weekly": "Once a week",
                }[value],
            )

            submitted = st.form_submit_button(
                "Create habit",
                type="primary",
                use_container_width=True,
            )

            if submitted:
                cleaned_name = new_name.strip()

                if not cleaned_name:
                    st.warning("Please enter a habit name.")

                elif any(
                    habit.get("name", "").casefold() == cleaned_name.casefold()
                    for habit in habits
                ):
                    st.warning("A habit with this name already exists.")

                else:
                    try:
                        add_habit(cleaned_name, new_frequency)
                        st.success("Your new habit has been created.")
                        st.rerun()
                    except Exception as error:
                        st.error(f"Could not create habit: {error}")

    st.markdown('<div class="section-title">Your current habits</div>', unsafe_allow_html=True)

    if not habits:
        st.info("You haven't created any habits yet.")
    else:
        for index, habit in enumerate(habits):
            habit_id = habit.get("id")

            with st.container(border=True):
                left, right = st.columns([3, 1])

                with left:
                    st.markdown(f"### {habit.get('name', 'Untitled habit')}")
                    st.caption(
                        habit_frequency_label(habit.get("frequency", "daily"))
                    )

                    current = safe_streak(calculate_current_streak, habit)
                    longest = safe_streak(calculate_longest_streak, habit)

                    a, b = st.columns(2)
                    a.metric("Current streak", current)
                    b.metric("Longest streak", longest)

                with right:
                    if st.button(
                        "Edit",
                        key=f"edit_{habit_id}_{index}",
                        use_container_width=True,
                    ):
                        st.session_state["editing_habit"] = habit_id

                    if st.button(
                        "Delete",
                        key=f"delete_{habit_id}_{index}",
                        use_container_width=True,
                    ):
                        st.session_state["deleting_habit"] = habit_id

    editing_id = st.session_state.get("editing_habit")

    if editing_id is not None:
        selected_habit = next(
            (h for h in habits if h.get("id") == editing_id),
            None,
        )

        if selected_habit:
            st.divider()
            st.subheader("Edit habit")

            with st.form("edit_habit_form"):
                edited_name = st.text_input(
                    "Habit name",
                    value=selected_habit.get("name", ""),
                )

                current_frequency = selected_habit.get("frequency", "daily")
                choices = ["daily", "weekdays", "weekly"]

                edited_frequency = st.selectbox(
                    "Frequency",
                    choices,
                    index=choices.index(current_frequency)
                    if current_frequency in choices else 0,
                    format_func=lambda value: {
                        "daily": "Every day",
                        "weekdays": "Monday – Friday",
                        "weekly": "Once a week",
                    }[value],
                )

                save_edit = st.form_submit_button(
                    "Save changes",
                    type="primary",
                )

                if save_edit:
                    if not edited_name.strip():
                        st.warning("Habit name cannot be empty.")
                    else:
                        try:
                            update_habit(
                                editing_id,
                                edited_name.strip(),
                                edited_frequency,
                            )
                            st.session_state.pop("editing_habit", None)
                            st.success("Habit updated.")
                            st.rerun()
                        except Exception as error:
                            st.error(f"Could not update habit: {error}")

            if st.button("Cancel editing"):
                st.session_state.pop("editing_habit", None)
                st.rerun()

    deleting_id = st.session_state.get("deleting_habit")

    if deleting_id is not None:
        selected_habit = next(
            (h for h in habits if h.get("id") == deleting_id),
            None,
        )

        if selected_habit:
            st.warning(
                f"Delete **{selected_habit.get('name', 'this habit')}**? "
                "Its saved check-in history will also be deleted."
            )

            confirm_col, cancel_col = st.columns(2)

            with confirm_col:
                if st.button("Confirm delete", type="primary"):
                    try:
                        delete_habit(deleting_id)
                        st.session_state.pop("deleting_habit", None)
                        st.success("Habit deleted.")
                        st.rerun()
                    except Exception as error:
                        st.error(f"Could not delete habit: {error}")

            with cancel_col:
                if st.button("Keep habit"):
                    st.session_state.pop("deleting_habit", None)
                    st.rerun()


# ---------------------------------------------------------
# CHECK IN
# ---------------------------------------------------------

elif page == "Check In":

    show_page_heading(
        "SHOW UP FOR YOURSELF",
        "Daily check-in",
        "Record your progress and celebrate the small wins.",
    )

    if not habits:
        st.info("Create a habit first to start checking in.")

    else:
        selected_habit_id = st.selectbox(
            "Choose a habit",
            options=[habit["id"] for habit in habits],
            format_func=lambda value: next(
                h["name"] for h in habits if h["id"] == value
            ),
        )

        selected_habit = next(
            h for h in habits if h["id"] == selected_habit_id
        )

        completed_dates = get_completed_dates(selected_habit)

        st.markdown(
            f"""
            <div class="soft-card">
                <div class="eyebrow">Selected habit</div>
                <div class="welcome-title">{selected_habit.get('name', '')}</div>
                <div class="habit-meta">
                    {habit_frequency_label(selected_habit.get('frequency', 'daily'))}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")

        selected_date = st.date_input(
            "Choose the date",
            value=today,
            max_value=today,
        )

        if selected_date in completed_dates:
            st.success("This habit is already recorded for that date.")
        else:
            if st.button(
                "Complete check-in",
                type="primary",
                use_container_width=True,
            ):
                try:
                    check_in_habit(selected_habit_id, selected_date)
                    st.success("Check-in saved successfully!")
                    st.balloons()
                    st.rerun()
                except Exception as error:
                    st.error(f"Could not save check-in: {error}")

        st.divider()

        current = safe_streak(calculate_current_streak, selected_habit)
        longest = safe_streak(calculate_longest_streak, selected_habit)

        col1, col2 = st.columns(2)
        col1.metric("Current streak", current)
        col2.metric("Longest streak", longest)

# ---------------------------------------------------------
# CALENDAR
# ---------------------------------------------------------

elif page == "Calendar":

    show_page_heading(
        "SEE YOUR CONSISTENCY",
        "Habit calendar",
        "A simple view of the days you have shown up.",
    )

    if not habits:
        st.info("Create a habit to start building your calendar.")
    else:
        selected_id = st.selectbox(
            "Select a habit",
            options=[habit["id"] for habit in habits],
            format_func=lambda value: next(
                h["name"] for h in habits if h["id"] == value
            ),
        )

        selected_habit = next(
            h for h in habits if h["id"] == selected_id
        )

        completed_dates = get_completed_dates(selected_habit)

        year_col, month_col = st.columns(2)

        with year_col:
            selected_year = st.selectbox(
                "Year",
                options=list(range(today.year - 2, today.year + 1)),
                index=2,
            )

        with month_col:
            selected_month = st.selectbox(
                "Month",
                options=list(range(1, 13)),
                index=today.month - 1,
                format_func=lambda value: calendar.month_name[value],
            )

        st.markdown(
            f"### {calendar.month_name[selected_month]} {selected_year}"
        )

        st.markdown(
            """
            <div style="display:flex;gap:18px;flex-wrap:wrap;margin:10px 0 18px 0;">
                <span style="color:#6ee7b7;">● Completed</span>
                <span style="color:#a78bfa;">● Today</span>
                <span style="color:#9299b2;">● No check-in recorded</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        weekday_columns = st.columns(7)

        for index, weekday in enumerate(
            ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        ):
            weekday_columns[index].markdown(
                f"<div style='text-align:center;color:#9299b2;"
                f"font-size:0.78rem;font-weight:700;margin-bottom:8px;'>"
                f"{weekday[:3]}</div>",
                unsafe_allow_html=True,
            )

        month_calendar = calendar.monthcalendar(
            selected_year,
            selected_month,
        )

        for week in month_calendar:
            day_columns = st.columns(7)

            for index, day_number in enumerate(week):
                with day_columns[index]:
                    if day_number == 0:
                        show_calendar_cell("", "", "empty")
                    else:
                        current_date = date(
                            selected_year,
                            selected_month,
                            day_number,
                        )

                        if current_date in completed_dates:
                            show_calendar_cell(
                                day_number,
                                "✓ Completed",
                                "completed",
                            )
                        elif current_date == today:
                            show_calendar_cell(
                                day_number,
                                "Today",
                                "today",
                            )
                        else:
                            show_calendar_cell(
                                day_number,
                                "No check-in",
                            )

        monthly_rate = calculate_monthly_rate(
            selected_habit,
            selected_year,
            selected_month,
        )

        st.divider()
        st.metric(
            f"{calendar.month_name[selected_month]} completion",
            f"{monthly_rate:.1f}%",
        )


# ---------------------------------------------------------
# HISTORY
# ---------------------------------------------------------

elif page == "History":

    show_page_heading(
        "YOUR JOURNEY SO FAR",
        "Check-in history",
        "Review your recorded progress whenever you need a reminder.",
    )

    if not habits:
        st.info("Your history will appear after you create a habit.")
    else:
        selected_id = st.selectbox(
            "Filter by habit",
            options=["all"] + [habit["id"] for habit in habits],
            format_func=lambda value: (
                "All habits"
                if value == "all"
                else next(
                    h["name"] for h in habits if h["id"] == value
                )
            ),
        )

        records = []

        for habit in habits:
            if selected_id != "all" and habit["id"] != selected_id:
                continue

            for checkin in habit.get("check_ins", []):
                if isinstance(checkin, dict):
                    record_date = parse_checkin_date(checkin)
                    completed_at = checkin.get("completed_at", "")
                else:
                    record_date = parse_checkin_date(checkin)
                    completed_at = ""

                if record_date:
                    records.append(
                        {
                            "Date": record_date.strftime("%d %b %Y"),
                            "Habit": habit.get("name", "Unknown"),
                            "Frequency": habit_frequency_label(
                                habit.get("frequency", "daily")
                            ),
                            "Completed at": str(completed_at),
                            "_sort_date": record_date,
                        }
                    )

        records.sort(
            key=lambda item: item["_sort_date"],
            reverse=True,
        )

        if records:
            display_records = [
                {key: value for key, value in item.items() if key != "_sort_date"}
                for item in records
            ]

            st.dataframe(
                display_records,
                use_container_width=True,
                hide_index=True,
            )

            output = io.StringIO()
            writer = csv.DictWriter(
                output,
                fieldnames=[
                    "Date",
                    "Habit",
                    "Frequency",
                    "Completed at",
                ],
            )
            writer.writeheader()
            writer.writerows(display_records)

            st.download_button(
                "Download history as CSV",
                data=output.getvalue(),
                file_name="momentum_habit_history.csv",
                mime="text/csv",
                type="primary",
            )

        else:
            st.info("No check-ins have been recorded yet.")


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.markdown(
    """
    <div class="footer-note">
        MOMENTUM · Progress over perfection
    </div>
    """,
    unsafe_allow_html=True,
)
