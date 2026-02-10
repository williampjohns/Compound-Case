import streamlit as st
import copy
from datetime import date, timedelta, datetime

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Compound - Onboarding Portal",
    page_icon="\U0001f4bc",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Design system CSS
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
        /* ── Global ─────────────────────────────────────────────── */
        .main { background-color: #F8FAFC; }

        h1, h2, h3, h4, h5 {
            color: #0A1628 !important;
            font-weight: 700 !important;
        }
        h1 { font-size: 2.25rem !important; }
        h2 { font-size: 1.75rem !important; }

        p, li, span, div { color: #334155; line-height: 1.6; }

        hr {
            border: none !important;
            border-top: 1px solid #E2E8F0 !important;
            margin: 1.5rem 0 !important;
        }

        /* ── Sidebar ────────────────────────────────────────────── */
        section[data-testid="stSidebar"] { background-color: #0A1628; }
        section[data-testid="stSidebar"] * { color: #CBD5E1 !important; }
        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 { color: #FFFFFF !important; }
        section[data-testid="stSidebar"] .stRadio label span { color: #E2E8F0 !important; }
        section[data-testid="stSidebar"] hr { border-top: 1px solid #1E293B !important; }
        section[data-testid="stSidebar"] button {
            background-color: #1E293B !important;
            color: #CBD5E1 !important;
            border: 1px solid #334155 !important;
        }
        section[data-testid="stSidebar"] button:hover {
            background-color: #334155 !important;
            color: #FFFFFF !important;
        }

        /* ── Buttons ────────────────────────────────────────────── */
        .stButton > button {
            border-radius: 8px !important;
            font-weight: 600 !important;
            font-size: 0.875rem !important;
            padding: 0.5rem 1.25rem !important;
            transition: all 0.2s ease !important;
            width: 100%;
        }
        .stButton > button[kind="primary"] {
            background-color: #3B82F6 !important;
            color: #FFFFFF !important;
            border: none !important;
        }
        .stButton > button[kind="primary"]:hover {
            background-color: #2563EB !important;
            box-shadow: 0 4px 12px rgba(59, 130, 246, 0.35) !important;
        }
        .stButton > button[kind="secondary"] {
            background-color: #FFFFFF !important;
            color: #334155 !important;
            border: 1px solid #CBD5E1 !important;
        }
        .stButton > button[kind="secondary"]:hover {
            background-color: #F1F5F9 !important;
            border-color: #94A3B8 !important;
        }

        /* ── Progress bar ───────────────────────────────────────── */
        .stProgress > div > div > div > div {
            background-color: #3B82F6 !important;
            border-radius: 6px !important;
        }
        .stProgress > div > div > div {
            background-color: #E2E8F0 !important;
            border-radius: 6px !important;
        }

        /* ── Metrics ────────────────────────────────────────────── */
        [data-testid="stMetricValue"] {
            color: #0A1628 !important;
            font-size: 2rem !important;
            font-weight: 700 !important;
        }
        [data-testid="stMetricLabel"] {
            color: #64748B !important;
            font-size: 0.8rem !important;
            font-weight: 600 !important;
            text-transform: uppercase !important;
            letter-spacing: 0.05em !important;
        }

        /* ── Alerts ─────────────────────────────────────────────── */
        div[data-testid="stAlert"] { border-radius: 8px !important; }

        /* ── Captions ───────────────────────────────────────────── */
        .stCaption, [data-testid="stCaptionContainer"] { color: #64748B !important; }

        /* ── Form elements ──────────────────────────────────────── */
        .stTextInput > div > div > input,
        .stTextArea > div > div > textarea,
        .stSelectbox > div > div,
        .stMultiSelect > div > div {
            border-radius: 8px !important;
            border-color: #CBD5E1 !important;
        }
        .stTextInput > div > div > input:focus,
        .stTextArea > div > div > textarea:focus {
            border-color: #3B82F6 !important;
            box-shadow: 0 0 0 1px #3B82F6 !important;
        }

        /* ── Container borders ──────────────────────────────────── */
        div[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 12px !important; }

        /* ── File uploader ──────────────────────────────────────── */
        [data-testid="stFileUploader"] { border-radius: 12px !important; }

        /* ── Hide default Streamlit elements ────────────────────── */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}

        /* ── Chat ──────────────────────────────────────────────── */
        .chat-bubble {
            max-width: 75%;
            padding: 0.65rem 1rem;
            border-radius: 12px;
            font-size: 0.9rem;
            line-height: 1.5;
            margin-bottom: 0.5rem;
        }
        .chat-bubble-client {
            background: #EFF6FF;
            color: #1E40AF;
            margin-left: auto;
            border-bottom-right-radius: 4px;
        }
        .chat-bubble-advisor {
            background: #F1F5F9;
            color: #334155;
            margin-right: auto;
            border-bottom-left-radius: 4px;
        }
        .chat-sender {
            font-size: 0.7rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #94A3B8;
            margin-bottom: 0.15rem;
        }
        .chat-time {
            font-size: 0.7rem;
            color: #94A3B8;
            margin-top: 0.1rem;
        }
        .chat-row-right { display: flex; flex-direction: column; align-items: flex-end; }
        .chat-row-left { display: flex; flex-direction: column; align-items: flex-start; }

        /* ── Activity feed ─────────────────────────────────────── */
        .activity-dot {
            width: 8px; height: 8px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 0.5rem;
            flex-shrink: 0;
        }
        .activity-row {
            display: flex;
            align-items: center;
            padding: 0.5rem 0;
            border-bottom: 1px solid #F1F5F9;
        }
        .activity-row:last-child { border-bottom: none; }

        /* ── Login page ────────────────────────────────────────── */
        .login-container {
            max-width: 420px;
            margin: 6rem auto 0 auto;
            text-align: center;
        }
        .login-logo {
            width: 56px; height: 56px;
            background: linear-gradient(135deg, #3B82F6 0%, #1D4ED8 100%);
            border-radius: 14px; display: inline-flex;
            align-items: center; justify-content: center;
            margin-bottom: 1rem;
        }
        .login-logo span { color: #fff; font-weight: 700; font-size: 1.6rem; }
        .login-title {
            font-size: 1.75rem; font-weight: 700; color: #0A1628;
            margin: 0 0 0.25rem 0;
        }
        .login-subtitle {
            color: #64748B; font-size: 0.95rem; margin: 0 0 2rem 0;
        }
        .login-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 2rem 1.75rem;
            text-align: left;
            margin-bottom: 1rem;
        }
        .login-card-title {
            font-size: 0.75rem; font-weight: 600; text-transform: uppercase;
            letter-spacing: 0.08em; color: #64748B; margin: 0 0 1rem 0;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Reusable HTML components
# ---------------------------------------------------------------------------

def _compound_header(subtitle=None):
    right = ""
    if subtitle:
        right = f'<span style="color:#64748B;font-size:0.875rem;">{subtitle}</span>'
    st.markdown(
        f"""
        <div style="display:flex;align-items:center;justify-content:space-between;
                    padding:0 0 1.25rem 0;margin-bottom:0.5rem;
                    border-bottom:1px solid #E2E8F0;">
            <div style="display:flex;align-items:center;gap:0.75rem;">
                <div style="width:36px;height:36px;
                            background:linear-gradient(135deg,#3B82F6 0%,#1D4ED8 100%);
                            border-radius:8px;display:flex;align-items:center;
                            justify-content:center;">
                    <span style="color:#fff;font-weight:700;font-size:1.1rem;">C</span>
                </div>
                <span style="font-size:1.2rem;font-weight:700;color:#0A1628;">
                    Compound
                </span>
            </div>
            {right}
        </div>
        """,
        unsafe_allow_html=True,
    )


def _section_heading(text):
    st.markdown(
        f"""
        <p style="font-size:0.75rem;font-weight:600;text-transform:uppercase;
                  letter-spacing:0.08em;color:#64748B;margin:1.5rem 0 0.75rem 0;">
            {text}
        </p>
        """,
        unsafe_allow_html=True,
    )


def _status_badge_html(label, color):
    bg_map = {
        "blue": ("#EFF6FF", "#3B82F6"),
        "green": ("#F0FDF4", "#10B981"),
        "red": ("#FEF2F2", "#EF4444"),
        "yellow": ("#FFFBEB", "#F59E0B"),
        "gray": ("#F1F5F9", "#64748B"),
    }
    bg, fg = bg_map.get(color, bg_map["gray"])
    return (
        f'<span style="display:inline-block;padding:0.2rem 0.65rem;'
        f"border-radius:9999px;font-size:0.75rem;font-weight:600;"
        f'background:{bg};color:{fg};">{label}</span>'
    )


# ---------------------------------------------------------------------------
# Hardcoded data
# ---------------------------------------------------------------------------
INITIAL_TASKS = [
    {
        "id": 1,
        "title": "Upload Tax Returns (Last 2 Years)",
        "description": "Please upload your federal and state tax returns for 2023 and 2024.",
        "type": "upload",
        "status": "completed",
        "due_date": "Feb 10, 2026",
        "files": ["2024_tax_return.pdf", "2023_tax_return.pdf"],
        "advisor_comment": None,
        "time_estimate": 10,
        "days_until_due": -2,
    },
    {
        "id": 2,
        "title": "Sign Investment Management Agreement",
        "description": "Review and electronically sign your IMA. This authorizes us to manage your investments.",
        "type": "signature",
        "status": "pending",
        "due_date": "Feb 12, 2026",
        "advisor_comment": None,
        "time_estimate": 5,
        "days_until_due": 4,
    },
    {
        "id": 3,
        "title": "Provide CPA Contact Information",
        "description": "Share your CPA's name, email, and phone so we can coordinate tax planning.",
        "type": "form",
        "status": "overdue",
        "due_date": "Feb 6, 2026",
        "advisor_comment": "Hey! Just checking in \u2014 do you need help finding a CPA? Happy to provide recommendations.",
        "time_estimate": 5,
        "days_until_due": -2,
    },
    {
        "id": 4,
        "title": "Complete Financial Questionnaire",
        "description": "Help us understand your financial goals and risk tolerance (10 questions).",
        "type": "form",
        "status": "pending",
        "due_date": "Feb 16, 2026",
        "advisor_comment": "This is the most important task \u2014 helps me understand your goals!",
        "time_estimate": 15,
        "days_until_due": 8,
    },
    {
        "id": 5,
        "title": "Schedule Kickoff Call",
        "description": "Book a 60-minute kickoff call to discuss your financial goals.",
        "type": "calendar",
        "status": "pending",
        "due_date": "Feb 10, 2026",
        "advisor_comment": None,
        "time_estimate": 2,
        "days_until_due": 2,
    },
]

INITIAL_CLIENTS = [
    {
        "name": "Sarah Martinez",
        "email": "sarah.m@email.com",
        "progress": 80,
        "status": "In Progress",
        "days_elapsed": 5,
        "tasks_complete": 4,
        "tasks_total": 5,
        "next_task": "Schedule kickoff call",
        "velocity": "fast",
        "last_activity": "2 hours ago",
        "unread_messages": 0,
        "tasks": [
            {"title": "Upload Tax Returns", "status": "completed",
             "submitted": {"files": ["2024_martinez_return.pdf", "2023_martinez_return.pdf"]}},
            {"title": "Sign Investment Management Agreement", "status": "completed",
             "submitted": {"signed_by": "Sarah A. Martinez", "signed_date": "Feb 4, 2026"}},
            {"title": "Provide CPA Contact Information", "status": "completed",
             "submitted": {"cpa_name": "Robert Kim", "cpa_firm": "Kim & Associates",
                           "cpa_email": "robert@kimcpa.com", "cpa_phone": "(415) 555-0192"}},
            {"title": "Complete Financial Questionnaire", "status": "completed",
             "submitted": {"goal": "Retirement planning", "time_horizon": "10 - 20 years",
                           "risk_tolerance": "Moderate", "income": "$250,000 - $500,000",
                           "net_worth": "$1,000,000 - $5,000,000",
                           "accounts": "Brokerage, Roth IRA, 401(k) Rollover"}},
            {"title": "Schedule Kickoff Call", "status": "pending", "submitted": None},
        ],
    },
    {
        "name": "James Chen",
        "email": "james.c@email.com",
        "progress": 40,
        "status": "Stalled",
        "days_elapsed": 12,
        "tasks_complete": 2,
        "tasks_total": 5,
        "next_task": "Upload tax returns (2 days overdue)",
        "velocity": "slow",
        "last_activity": "5 days ago",
        "unread_messages": 2,
        "tasks": [
            {"title": "Upload Tax Returns", "status": "pending", "submitted": None},
            {"title": "Sign Investment Management Agreement", "status": "completed",
             "submitted": {"signed_by": "James W. Chen", "signed_date": "Jan 28, 2026"}},
            {"title": "Provide CPA Contact Information", "status": "completed",
             "submitted": {"cpa_name": "Lisa Tran", "cpa_firm": "Tran Tax Services",
                           "cpa_email": "lisa@trantax.com", "cpa_phone": "(650) 555-0847"}},
            {"title": "Complete Financial Questionnaire", "status": "pending", "submitted": None},
            {"title": "Schedule Kickoff Call", "status": "pending", "submitted": None},
        ],
    },
    {
        "name": "Emily Rodriguez",
        "email": "emily.r@email.com",
        "progress": 100,
        "status": "Completed",
        "days_elapsed": 6,
        "tasks_complete": 5,
        "tasks_total": 5,
        "next_task": "None \u2014 Ready to launch",
        "velocity": "fast",
        "last_activity": "1 day ago",
        "unread_messages": 0,
        "tasks": [
            {"title": "Upload Tax Returns", "status": "completed",
             "submitted": {"files": ["2024_rodriguez_return.pdf", "2023_rodriguez_return.pdf"]}},
            {"title": "Sign Investment Management Agreement", "status": "completed",
             "submitted": {"signed_by": "Emily R. Rodriguez", "signed_date": "Feb 2, 2026"}},
            {"title": "Provide CPA Contact Information", "status": "completed",
             "submitted": {"cpa_name": "David Park", "cpa_firm": "Park & Williams CPAs",
                           "cpa_email": "dpark@parkwilliams.com", "cpa_phone": "(212) 555-0331"}},
            {"title": "Complete Financial Questionnaire", "status": "completed",
             "submitted": {"goal": "Wealth preservation", "time_horizon": "5 - 10 years",
                           "risk_tolerance": "Conservative", "income": "$500,000 - $1,000,000",
                           "net_worth": "$5,000,000 - $10,000,000",
                           "accounts": "Brokerage, Traditional IRA, Trust"}},
            {"title": "Schedule Kickoff Call", "status": "completed",
             "submitted": {"date": "Feb 10, 2026", "time": "10:00 AM"}},
        ],
    },
    {
        "name": "Michael Thompson",
        "email": "michael.t@email.com",
        "progress": 60,
        "status": "In Progress",
        "days_elapsed": 4,
        "tasks_complete": 3,
        "tasks_total": 5,
        "next_task": "Complete financial questionnaire (due in 2 days)",
        "velocity": "normal",
        "last_activity": "30 minutes ago",
        "unread_messages": 1,
        "tasks": [
            {"title": "Upload Tax Returns", "status": "completed",
             "submitted": {"files": ["2024_thompson_return.pdf", "2023_thompson_return.pdf"]}},
            {"title": "Sign Investment Management Agreement", "status": "completed",
             "submitted": {"signed_by": "Michael B. Thompson", "signed_date": "Feb 4, 2026"}},
            {"title": "Provide CPA Contact Information", "status": "completed",
             "submitted": {"cpa_name": "Angela Foster", "cpa_firm": "Foster Accounting Group",
                           "cpa_email": "angela@fosteraccounting.com", "cpa_phone": "(312) 555-0614"}},
            {"title": "Complete Financial Questionnaire", "status": "pending", "submitted": None},
            {"title": "Schedule Kickoff Call", "status": "pending", "submitted": None},
        ],
    },
]

# ---------------------------------------------------------------------------
# Task templates for new client onboarding
# ---------------------------------------------------------------------------
STANDARD_TASKS = [
    {"title": "Upload Tax Returns (Last 2 Years)", "default": True},
    {"title": "Sign Investment Management Agreement", "default": True},
    {"title": "Provide CPA Contact Information", "default": True},
    {"title": "Complete Financial Questionnaire", "default": True},
    {"title": "Schedule Kickoff Call", "default": True},
]

OPTIONAL_TASKS = [
    {"title": "Connect Investment Accounts via Plaid", "default": False},
    {"title": "Upload Estate Planning Documents", "default": False},
    {"title": "Complete Beneficiary Designations", "default": False},
]

# ---------------------------------------------------------------------------
# Chat messages (pre-populated)
# ---------------------------------------------------------------------------
INITIAL_MESSAGES = {
    "Alex Johnson": [
        {"sender": "advisor", "name": "Will Johnson", "text": "Welcome aboard, Alex! I'm excited to work with you. Let me know if you have any questions as you go through the onboarding tasks.", "time": "Feb 3, 9:15 AM"},
        {"sender": "client", "name": "Alex Johnson", "text": "Thanks Will! Quick question — for the tax returns, do you need both federal and state?", "time": "Feb 3, 10:42 AM"},
        {"sender": "advisor", "name": "Will Johnson", "text": "Great question! Yes, both federal and state for 2023 and 2024 if possible. If you don't have state returns that's OK, just upload what you have.", "time": "Feb 3, 10:58 AM"},
        {"sender": "client", "name": "Alex Johnson", "text": "Perfect, I'll get those uploaded today.", "time": "Feb 3, 11:05 AM"},
    ],
    "Sarah Martinez": [
        {"sender": "advisor", "name": "Will Johnson", "text": "Hi Sarah! You're flying through onboarding — just the kickoff call left. Want me to send you some time slots?", "time": "Feb 5, 2:30 PM"},
        {"sender": "client", "name": "Sarah Martinez", "text": "Yes please! I'm pretty flexible next week. Mornings work best.", "time": "Feb 5, 3:12 PM"},
        {"sender": "advisor", "name": "Will Johnson", "text": "I'll have some options for you by end of day. You're almost at the finish line!", "time": "Feb 5, 3:20 PM"},
    ],
    "James Chen": [
        {"sender": "advisor", "name": "Will Johnson", "text": "Hey James — just checking in. I noticed the tax return upload is still pending. Do you need any help tracking those down?", "time": "Feb 1, 11:00 AM"},
        {"sender": "client", "name": "James Chen", "text": "Hi Will, sorry for the delay. My CPA is pulling together the 2024 return still. Should have it by next week.", "time": "Feb 2, 9:30 AM"},
        {"sender": "advisor", "name": "Will Johnson", "text": "No worries at all! If it helps, I can reach out to Lisa at Tran Tax directly to coordinate. Just let me know.", "time": "Feb 2, 9:45 AM"},
    ],
    "Michael Thompson": [
        {"sender": "advisor", "name": "Will Johnson", "text": "Michael, great progress so far! The financial questionnaire is next — it's the most important one as it helps me understand your goals.", "time": "Feb 5, 10:00 AM"},
        {"sender": "client", "name": "Michael Thompson", "text": "Thanks Will. I want to sit down and really think through the answers. Planning to do it this weekend.", "time": "Feb 5, 12:15 PM"},
    ],
    "Emily Rodriguez": [
        {"sender": "advisor", "name": "Will Johnson", "text": "Emily, you're all done! Everything looks great. Looking forward to our kickoff call on Feb 10.", "time": "Feb 6, 4:00 PM"},
        {"sender": "client", "name": "Emily Rodriguez", "text": "Thank you Will! Really impressed with how smooth this process was. See you Monday!", "time": "Feb 6, 4:30 PM"},
    ],
}

# ---------------------------------------------------------------------------
# Activity feed data (pre-populated)
# ---------------------------------------------------------------------------
INITIAL_ACTIVITY_FEED = [
    {"icon": "green", "text": "<strong>Emily Rodriguez</strong> completed all onboarding tasks", "time": "1 day ago"},
    {"icon": "blue", "text": "<strong>Michael Thompson</strong> uploaded tax returns", "time": "2 hours ago"},
    {"icon": "blue", "text": "<strong>Sarah Martinez</strong> completed the financial questionnaire", "time": "3 hours ago"},
    {"icon": "yellow", "text": "<strong>James Chen</strong> sent you a message", "time": "5 hours ago"},
    {"icon": "red", "text": "<strong>James Chen</strong> — tax return upload is now overdue", "time": "1 day ago"},
    {"icon": "blue", "text": "<strong>Michael Thompson</strong> signed the Investment Management Agreement", "time": "2 days ago"},
    {"icon": "green", "text": "<strong>Emily Rodriguez</strong> scheduled kickoff call for Feb 10", "time": "2 days ago"},
    {"icon": "blue", "text": "<strong>Sarah Martinez</strong> provided CPA contact information", "time": "3 days ago"},
]

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

TASK_TYPE_ICONS = {
    "upload": "\U0001f4c1",
    "signature": "\u270d\ufe0f",
    "form": "\U0001f4dd",
    "calendar": "\U0001f4c5",
}

STATUS_BADGE = {
    "In Progress": ("In Progress", "blue"),
    "Completed": ("Completed", "green"),
    "Stalled": ("Stalled", "red"),
}

VELOCITY_ICONS = {"fast": "\U0001f7e2", "normal": "\U0001f7e1", "slow": "\U0001f534"}


def calculate_progress(tasks):
    total = len(tasks)
    completed = sum(1 for t in tasks if t["status"] == "completed")
    pct = (completed / total * 100) if total else 0
    return pct, completed, total


def get_due_date_label(days_until_due):
    if days_until_due < 0:
        return f"\U0001f534 Overdue by {abs(days_until_due)} days"
    if days_until_due == 0:
        return "\U0001f7e1 Due today"
    if days_until_due == 1:
        return "\U0001f7e1 Due tomorrow"
    if days_until_due <= 3:
        return f"\U0001f7e1 Due in {days_until_due} days"
    return f"Due in {days_until_due} days"


def prioritize_tasks(tasks):
    """Sort tasks by urgency: overdue first, then due-soon, then rest, completed last."""
    def _score(t):
        s = 0
        if t["status"] == "completed":
            return -10000
        if t["status"] == "overdue" or t.get("days_until_due", 99) < 0:
            s += 1000
        if t.get("days_until_due", 99) <= 3:
            s += 50
        if t.get("advisor_comment"):
            s += 25
        return s
    return sorted(tasks, key=_score, reverse=True)


def predict_completion(client):
    if client["status"] == "Completed":
        return None
    remaining = client["tasks_total"] - client["tasks_complete"]
    v = client.get("velocity", "normal")
    factor = {"fast": 1, "normal": 1.5, "slow": 3}.get(v, 1.5)
    total_est = client["days_elapsed"] + remaining * factor
    if total_est <= 7:
        return f"\U0001f7e2 Est. {int(total_est)} days total (On track)"
    if total_est <= 10:
        return f"\U0001f7e1 Est. {int(total_est)} days total (Slightly delayed)"
    return f"\U0001f534 Est. {int(total_est)} days total (At risk)"


# ---------------------------------------------------------------------------
# Client Portal — task cards
# ---------------------------------------------------------------------------

def render_task_card(task):
    is_complete = task["status"] == "completed"
    is_overdue = task["status"] == "overdue" or task.get("days_until_due", 99) < 0

    with st.container(border=True):
        if is_complete:
            st.markdown(
                f'<p style="font-size:1.1rem;font-weight:600;color:#94A3B8;'
                f'text-decoration:line-through;margin:0;">'
                f'\u2713 &nbsp;{task["title"]}</p>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<p style="color:#94A3B8;font-size:0.8rem;margin:0.25rem 0 0 0;">'
                f'Completed &nbsp;\u00b7&nbsp; Due {task["due_date"]}</p>',
                unsafe_allow_html=True,
            )
            if "files" in task:
                for f in task["files"]:
                    st.markdown(
                        f'<p style="color:#64748B;font-size:0.8rem;margin:0.15rem 0 0 1.5rem;">'
                        f'\u2022 {f}</p>',
                        unsafe_allow_html=True,
                    )
        else:
            icon = TASK_TYPE_ICONS.get(task["type"], "\U0001f4cb")
            st.markdown(
                f'<p style="font-size:1.1rem;font-weight:600;color:#0A1628;margin:0;">'
                f'{icon} &nbsp;{task["title"]}</p>',
                unsafe_allow_html=True,
            )

            # Due date + time estimate row
            due_label = get_due_date_label(task.get("days_until_due", 99))
            time_est = task.get("time_estimate")
            time_str = f" &nbsp;\u00b7&nbsp; ~{time_est} min" if time_est else ""
            st.markdown(
                f'<p style="color:#64748B;font-size:0.8rem;margin:0.25rem 0 0.5rem 0;">'
                f'{due_label}{time_str}</p>',
                unsafe_allow_html=True,
            )

            # Overdue banner
            if is_overdue and not is_complete:
                days_over = abs(task.get("days_until_due", 0))
                st.markdown(
                    f'<div style="background:#FEF2F2;border-left:4px solid #EF4444;'
                    f'padding:0.6rem 1rem;border-radius:8px;margin-bottom:0.75rem;">'
                    f'<span style="color:#DC2626;font-weight:600;">\u26a0\ufe0f OVERDUE</span>'
                    f'<span style="color:#991B1B;margin-left:0.5rem;">'
                    f'This task was due {days_over} days ago</span></div>',
                    unsafe_allow_html=True,
                )

            st.markdown(
                f'<p style="color:#334155;font-size:0.9rem;margin:0 0 0.5rem 0;">'
                f'{task["description"]}</p>',
                unsafe_allow_html=True,
            )

            # Advisor comment
            if task.get("advisor_comment"):
                st.info(f"**From your advisor:** {task['advisor_comment']}")

            if st.button(
                "Complete This Task \u2192",
                key=f"complete_{task['id']}",
                type="primary",
            ):
                st.session_state.current_task = task["id"]
                st.rerun()


# ---------------------------------------------------------------------------
# Task detail pages
# ---------------------------------------------------------------------------

def _mark_task_complete(task_id, **extra):
    for t in st.session_state.tasks:
        if t["id"] == task_id:
            t["status"] = "completed"
            t.update(extra)
    st.session_state.current_task = None
    st.rerun()


def _back_button(label="\u2190 Back to Tasks"):
    if st.button(label, type="secondary"):
        st.session_state.current_task = None
        st.rerun()


def _task_page_header(title, description):
    _compound_header("Your advisor: Will Johnson")
    st.markdown("")
    _back_button()
    st.markdown("")
    st.markdown(f"## {title}")
    st.markdown(
        f'<p style="color:#64748B;font-size:0.95rem;margin:-0.5rem 0 1.5rem 0;">'
        f'{description}</p>',
        unsafe_allow_html=True,
    )


def render_task_page(task):
    renderers = {
        "upload": _render_upload_page,
        "signature": _render_signature_page,
        "calendar": _render_calendar_page,
    }
    if task["type"] == "form" and task["id"] == 3:
        _render_cpa_form_page(task)
    elif task["type"] == "form" and task["id"] == 4:
        _render_questionnaire_page(task)
    else:
        renderers[task["type"]](task)


def _render_upload_page(task):
    _task_page_header("Upload Tax Returns", task["description"])
    with st.container(border=True):
        st.markdown("##### 2024 Tax Return")
        uploaded_2024 = st.file_uploader(
            "2024 Federal & State Tax Return", type=["pdf", "png", "jpg"],
            key="upload_2024", label_visibility="collapsed",
        )
    with st.container(border=True):
        st.markdown("##### 2023 Tax Return")
        uploaded_2023 = st.file_uploader(
            "2023 Federal & State Tax Return", type=["pdf", "png", "jpg"],
            key="upload_2023", label_visibility="collapsed",
        )
    st.markdown("")
    if uploaded_2024 and uploaded_2023:
        if st.button("Submit Documents \u2192", type="primary"):
            _mark_task_complete(task["id"], files=[uploaded_2024.name, uploaded_2023.name])
    else:
        st.info("Please upload both years' tax returns to continue.")


def _render_signature_page(task):
    _task_page_header("Sign Investment Management Agreement", task["description"])
    with st.container(border=True):
        st.markdown("##### Investment Management Agreement")
        st.markdown("""
**Compound Advisory, LLC** ("Advisor") and the undersigned client ("Client")
agree to the following terms:

1. **Scope of Services.** Advisor will provide discretionary investment
   management services for the Client's accounts.

2. **Fees.** The annual advisory fee is 0.50% of assets under management,
   billed quarterly in arrears.

3. **Custody.** Client assets will be held at a qualified custodian.
   Advisor will not take physical custody of Client funds.

4. **Termination.** Either party may terminate this agreement with
   30 days' written notice.

5. **Fiduciary Duty.** Advisor acknowledges its fiduciary duty to act
   in the Client's best interest at all times.
""")
    st.markdown("")
    agreed = st.checkbox("I have read and agree to the terms above")
    st.markdown(
        '<p style="color:#0A1628;font-weight:600;font-size:0.9rem;margin:1rem 0 0.25rem 0;">'
        "Type your full legal name as your electronic signature</p>",
        unsafe_allow_html=True,
    )
    signature = st.text_input("Full Legal Name", label_visibility="collapsed", placeholder="e.g. John A. Smith")
    st.markdown("")
    if agreed and signature.strip():
        if st.button("Sign Agreement \u2192", type="primary"):
            _mark_task_complete(task["id"], signed_by=signature.strip())
    elif agreed and not signature.strip():
        st.warning("Please type your full legal name to sign.")
    else:
        st.info("Please review the agreement and check the box to continue.")


def _render_cpa_form_page(task):
    _task_page_header("Provide CPA Contact Information", task["description"])
    with st.container(border=True):
        with st.form("cpa_form"):
            cpa_name = st.text_input("CPA Full Name", placeholder="e.g. Jane Doe")
            cpa_firm = st.text_input("Firm Name (optional)", placeholder="e.g. Doe & Associates")
            cpa_email = st.text_input("CPA Email Address", placeholder="e.g. jane@doeaccounting.com")
            cpa_phone = st.text_input("CPA Phone Number", placeholder="e.g. (555) 123-4567")
            st.markdown("")
            submitted = st.form_submit_button("Submit CPA Info \u2192", type="primary")
    if submitted:
        if cpa_name.strip() and cpa_email.strip() and cpa_phone.strip():
            _mark_task_complete(task["id"])
        else:
            st.error("Please fill in the CPA's name, email, and phone number.")


def _render_questionnaire_page(task):
    _task_page_header("Financial Questionnaire", task["description"])
    with st.container(border=True):
        with st.form("questionnaire_form"):
            st.markdown("##### 1. What is your primary financial goal?")
            st.selectbox("Primary goal", label_visibility="collapsed",
                         options=["Select one...", "Retirement planning", "Wealth preservation",
                                  "Growing my investments", "Saving for a major purchase", "Estate planning"], key="q1")
            st.markdown("##### 2. What is your investment time horizon?")
            st.selectbox("Time horizon", label_visibility="collapsed",
                         options=["Select one...", "Less than 3 years", "3 - 5 years",
                                  "5 - 10 years", "10 - 20 years", "20+ years"], key="q2")
            st.markdown("##### 3. How would you describe your risk tolerance?")
            st.select_slider("Risk tolerance", label_visibility="collapsed",
                             options=["Very Conservative", "Conservative", "Moderate", "Aggressive", "Very Aggressive"],
                             value="Moderate", key="q3")
            st.markdown("##### 4. What is your estimated annual household income?")
            st.selectbox("Income", label_visibility="collapsed",
                         options=["Select one...", "Under $100,000", "$100,000 - $250,000",
                                  "$250,000 - $500,000", "$500,000 - $1,000,000", "Over $1,000,000"], key="q4")
            st.markdown("##### 5. What is your estimated net worth (excluding primary residence)?")
            st.selectbox("Net worth", label_visibility="collapsed",
                         options=["Select one...", "Under $500,000", "$500,000 - $1,000,000",
                                  "$1,000,000 - $5,000,000", "$5,000,000 - $10,000,000", "Over $10,000,000"], key="q5")
            st.markdown("##### 6. Do you have any existing investment accounts you'd like us to manage?")
            st.multiselect("Account types", label_visibility="collapsed",
                           options=["Brokerage", "Traditional IRA", "Roth IRA", "401(k) Rollover", "Trust", "529 Plan", "Other"], key="q6")
            st.markdown("##### 7. How do you react when your portfolio drops 10% in a month?")
            st.radio("Reaction", label_visibility="collapsed",
                     options=["Sell everything to avoid further losses", "Sell some positions to reduce exposure",
                              "Hold steady and wait for recovery", "Buy more at the lower prices"], key="q7")
            st.markdown("##### 8. Do you have any major liquidity needs in the next 12 months?")
            st.radio("Liquidity", label_visibility="collapsed",
                     options=["No", "Yes - under $50,000", "Yes - $50,000 to $200,000", "Yes - over $200,000"], key="q8")
            st.markdown("##### 9. Are there any sectors or types of investments you want to avoid?")
            st.text_area("Restrictions", label_visibility="collapsed",
                         placeholder="e.g. tobacco, firearms, fossil fuels, etc.", key="q9")
            st.markdown("##### 10. Is there anything else you'd like your advisor to know?")
            st.text_area("Additional info", label_visibility="collapsed",
                         placeholder="Anything else on your mind...", key="q10")
            st.markdown("")
            submitted = st.form_submit_button("Submit Questionnaire \u2192", type="primary")
    if submitted:
        if st.session_state.q1 == "Select one..." or st.session_state.q2 == "Select one...":
            st.error("Please answer at least the first two questions.")
        else:
            _mark_task_complete(task["id"])


def _render_calendar_page(task):
    _task_page_header("Schedule Your Kickoff Call", task["description"])
    with st.container(border=True):
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("##### Select a date")
            min_date = date.today() + timedelta(days=1)
            max_date = date.today() + timedelta(days=30)
            selected_date = st.date_input("Date", label_visibility="collapsed",
                                          min_value=min_date, max_value=max_date, value=min_date)
        with col2:
            st.markdown("##### Select a time")
            time_slots = ["9:00 AM", "9:30 AM", "10:00 AM", "10:30 AM", "11:00 AM", "11:30 AM",
                          "1:00 PM", "1:30 PM", "2:00 PM", "2:30 PM", "3:00 PM", "3:30 PM", "4:00 PM", "4:30 PM"]
            selected_time = st.selectbox("Time", label_visibility="collapsed", options=time_slots)
        st.markdown("---")
        st.markdown(
            f'<p style="color:#334155;font-size:0.95rem;">'
            f'<strong>Your selection:</strong> '
            f'{selected_date.strftime("%A, %B %d, %Y")} at {selected_time} '
            f'(60 min with Will Johnson)</p>',
            unsafe_allow_html=True,
        )
    st.markdown("")
    if st.button("Confirm & Book Call \u2192", type="primary"):
        _mark_task_complete(task["id"])


# ---------------------------------------------------------------------------
# Chat / Messaging
# ---------------------------------------------------------------------------

def _init_messages():
    if "messages" not in st.session_state:
        st.session_state.messages = copy.deepcopy(INITIAL_MESSAGES)


def _render_chat_bubbles(thread_name, viewer_role):
    """Render chat bubbles for a conversation thread."""
    _init_messages()
    messages = st.session_state.messages.get(thread_name, [])
    if not messages:
        st.markdown(
            '<p style="color:#94A3B8;font-size:0.9rem;font-style:italic;'
            'text-align:center;padding:1.5rem 0;">No messages yet. Start the conversation!</p>',
            unsafe_allow_html=True,
        )
        return

    for msg in messages:
        is_mine = msg["sender"] == viewer_role
        align_class = "chat-row-right" if is_mine else "chat-row-left"
        bubble_class = "chat-bubble chat-bubble-client" if is_mine else "chat-bubble chat-bubble-advisor"
        sender_label = "You" if is_mine else msg["name"]

        st.markdown(
            f'<div class="{align_class}">'
            f'<div class="chat-sender">{sender_label}</div>'
            f'<div class="{bubble_class}">{msg["text"]}</div>'
            f'<div class="chat-time">{msg["time"]}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )


def _render_chat_input(thread_name, sender_role, sender_name, input_key):
    """Render a message input and send button."""
    _init_messages()
    col_input, col_btn = st.columns([0.85, 0.15])
    with col_input:
        new_msg = st.text_input(
            "Type a message",
            placeholder="Type your message...",
            key=input_key,
            label_visibility="collapsed",
        )
    with col_btn:
        if st.button("Send", key=f"send_{input_key}", type="primary"):
            if new_msg.strip():
                if thread_name not in st.session_state.messages:
                    st.session_state.messages[thread_name] = []
                st.session_state.messages[thread_name].append({
                    "sender": sender_role,
                    "name": sender_name,
                    "text": new_msg.strip(),
                    "time": datetime.now().strftime("%b %d, %I:%M %p"),
                })
                st.rerun()


def render_client_chat():
    """Chat section for the client portal."""
    _section_heading("MESSAGES")
    with st.container(border=True):
        st.markdown(
            '<p style="font-weight:600;color:#0A1628;font-size:1rem;margin:0 0 0.75rem 0;">'
            'Chat with your advisor</p>',
            unsafe_allow_html=True,
        )
        client_name = st.session_state.get("user_name", "Alex Johnson")
        _render_chat_bubbles(client_name, "client")
        st.markdown("---")
        _render_chat_input(client_name, "client", client_name, "client_chat_input")


def render_advisor_chat(client_name):
    """Chat section for the advisor client detail view."""
    _section_heading("MESSAGES")
    with st.container(border=True):
        st.markdown(
            f'<p style="font-weight:600;color:#0A1628;font-size:1rem;margin:0 0 0.75rem 0;">'
            f'Conversation with {client_name}</p>',
            unsafe_allow_html=True,
        )
        _render_chat_bubbles(client_name, "advisor")
        st.markdown("---")
        _render_chat_input(client_name, "advisor", "Will Johnson", f"advisor_chat_{client_name}")


# ---------------------------------------------------------------------------
# Activity Feed
# ---------------------------------------------------------------------------

def render_activity_feed():
    """Recent activity feed for the advisor dashboard."""
    _section_heading("RECENT ACTIVITY")
    dot_colors = {
        "green": "#10B981",
        "blue": "#3B82F6",
        "red": "#EF4444",
        "yellow": "#F59E0B",
    }
    with st.container(border=True):
        # Combine hardcoded feed with any dynamic entries
        feed = st.session_state.get("activity_feed", INITIAL_ACTIVITY_FEED)
        for item in feed[:8]:
            dot_color = dot_colors.get(item["icon"], "#94A3B8")
            st.markdown(
                f'<div class="activity-row">'
                f'<span class="activity-dot" style="background:{dot_color};"></span>'
                f'<span style="color:#334155;font-size:0.85rem;flex:1;">{item["text"]}</span>'
                f'<span style="color:#94A3B8;font-size:0.75rem;white-space:nowrap;'
                f'margin-left:1rem;">{item["time"]}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )


# ---------------------------------------------------------------------------
# Client Portal — main view
# ---------------------------------------------------------------------------

def render_client_portal():
    current = st.session_state.get("current_task")
    if current is not None:
        task = next((t for t in st.session_state.tasks if t["id"] == current), None)
        if task:
            render_task_page(task)
            return

    _compound_header("Your advisor: Will Johnson")
    st.markdown("")

    st.markdown("## Welcome back \U0001f44b")
    st.markdown(
        '<p style="color:#64748B;font-size:1rem;margin:-0.5rem 0 1.5rem 0;">'
        "Complete these tasks to activate your account. We're here to help "
        "if you need anything.</p>",
        unsafe_allow_html=True,
    )

    # Smart estimate banner
    incomplete = [t for t in st.session_state.tasks if t["status"] != "completed"]
    if incomplete:
        overdue_count = sum(
            1 for t in incomplete
            if t["status"] == "overdue" or t.get("days_until_due", 99) < 0
        )
        total_mins = sum(t.get("time_estimate", 0) for t in incomplete)
        if overdue_count > 0:
            st.warning(
                f"You have **{overdue_count} overdue** task(s). "
                "Completing these first will get you back on track!"
            )
        else:
            st.info(
                f"Estimated time to complete: **~{total_mins} minutes** across "
                f"{len(incomplete)} tasks. You're doing great!"
            )

    # Progress card
    pct, completed, total = calculate_progress(st.session_state.tasks)
    with st.container(border=True):
        _section_heading("ONBOARDING PROGRESS")
        st.progress(pct / 100)
        c1, c2 = st.columns([0.5, 0.5])
        with c1:
            st.markdown(
                f'<p style="font-size:0.9rem;color:#334155;margin:0.5rem 0 0 0;">'
                f'<strong>{completed} of {total}</strong> tasks complete</p>',
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f'<p style="font-size:0.9rem;color:#3B82F6;font-weight:600;'
                f'text-align:right;margin:0.5rem 0 0 0;">{int(pct)}%</p>',
                unsafe_allow_html=True,
            )

    if pct == 100:
        st.success("All tasks complete! Your advisor will be in touch shortly.")
        st.balloons()

    # Task list — smart-sorted
    _section_heading("YOUR TASKS")
    sorted_tasks = prioritize_tasks(st.session_state.tasks)
    for task in sorted_tasks:
        render_task_card(task)

    # Chat with advisor
    st.markdown("")
    render_client_chat()

    st.markdown("")
    st.info(
        "**Need help?** Your advisor Will is available to answer questions. "
        "Contact him at will.johnson@compound.com"
    )


# ---------------------------------------------------------------------------
# Advisor Dashboard
# ---------------------------------------------------------------------------

def render_client_card(client, index):
    with st.container(border=True):
        col1, col2, col3, col4, col5 = st.columns([0.22, 0.28, 0.22, 0.14, 0.14])

        with col1:
            st.markdown(
                f'<p style="font-weight:600;color:#0A1628;margin:0;font-size:0.95rem;">'
                f'{client["name"]}</p>'
                f'<p style="color:#64748B;font-size:0.8rem;margin:0.15rem 0 0 0;">'
                f'{client["email"]}</p>',
                unsafe_allow_html=True,
            )

        with col2:
            st.progress(client["progress"] / 100)
            st.markdown(
                f'<p style="color:#64748B;font-size:0.8rem;margin:0;">'
                f'{client["progress"]}% complete '
                f'({client["tasks_complete"]}/{client["tasks_total"]} tasks)</p>',
                unsafe_allow_html=True,
            )

        with col3:
            label, color = STATUS_BADGE.get(client["status"], (client["status"], "gray"))
            vel = client.get("velocity", "normal")
            vel_icon = VELOCITY_ICONS.get(vel, "")
            st.markdown(
                f'{_status_badge_html(label, color)} &nbsp;{vel_icon}',
                unsafe_allow_html=True,
            )
            last_act = client.get("last_activity", "")
            unread = client.get("unread_messages", 0)
            extra = f' &nbsp;\u00b7&nbsp; {unread} unread' if unread else ""
            st.markdown(
                f'<p style="color:#64748B;font-size:0.75rem;margin:0.35rem 0 0 0;">'
                f'Active {last_act}{extra}</p>',
                unsafe_allow_html=True,
            )
            pred = predict_completion(client)
            if pred:
                st.markdown(
                    f'<p style="font-size:0.75rem;margin:0.15rem 0 0 0;">{pred}</p>',
                    unsafe_allow_html=True,
                )

        with col4:
            if st.button("View", key=f"view_{index}", type="primary"):
                st.session_state.current_client = index
                st.rerun()

        with col5:
            if client["status"] != "Completed":
                if st.button("Remind", key=f"remind_{index}", type="secondary"):
                    st.session_state[f"reminded_{index}"] = datetime.now()
                    st.rerun()

    # Reminder toast
    reminded_at = st.session_state.get(f"reminded_{index}")
    if reminded_at and isinstance(reminded_at, datetime):
        st.success(
            f"Reminder sent to {client['name']} at {client['email']} "
            f"({reminded_at.strftime('%I:%M %p')})"
        )

    # Existing notes
    notes = st.session_state.get("client_notes", {}).get(client["name"], [])
    if notes:
        for note in notes:
            st.markdown(
                f'<p style="color:#64748B;font-size:0.8rem;margin:0.15rem 0 0 0;">'
                f'\U0001f5d2\ufe0f {note["timestamp"]}: {note["text"]}</p>',
                unsafe_allow_html=True,
            )


def render_client_detail(client):
    _compound_header("Advisor HQ")
    st.markdown("")
    if st.button("\u2190 Back to Pipeline", type="secondary"):
        st.session_state.current_client = None
        st.rerun()
    if "tasks" not in client:
        client["tasks"] = []
    st.markdown("")

    # Client header card
    with st.container(border=True):
        col_h1, col_h2 = st.columns([0.55, 0.45])
        with col_h1:
            st.markdown(f"## {client['name']}")
            st.markdown(
                f'<p style="color:#64748B;font-size:0.9rem;margin:-0.5rem 0 0 0;">'
                f'{client["email"]}</p>',
                unsafe_allow_html=True,
            )
        with col_h2:
            label, color = STATUS_BADGE.get(client["status"], (client["status"], "gray"))
            vel = client.get("velocity", "normal")
            vel_icon = VELOCITY_ICONS.get(vel, "")
            st.markdown(
                f'{_status_badge_html(label, color)} &nbsp;{vel_icon}',
                unsafe_allow_html=True,
            )
            st.progress(client["progress"] / 100)
            st.markdown(
                f'<p style="color:#64748B;font-size:0.8rem;margin:0;">'
                f'{client["tasks_complete"]}/{client["tasks_total"]} tasks complete '
                f'&nbsp;\u00b7&nbsp; {client["days_elapsed"]} days elapsed</p>',
                unsafe_allow_html=True,
            )

    # Advisor actions
    _section_heading("ACTIONS")
    a1, a2, a3 = st.columns(3)
    cname = client["name"]
    with a1:
        if st.button("Add Internal Note", key=f"detail_note_{cname}", type="secondary"):
            st.session_state[f"show_note_{cname}"] = True
    with a2:
        if st.button("Send Reminder Email", key=f"detail_remind_{cname}", type="secondary"):
            st.success(f"Reminder sent to {client['email']}")
    with a3:
        if client["status"] != "Completed":
            if st.button("Override \u2014 Mark Complete", key=f"detail_override_{cname}", type="secondary"):
                st.session_state[f"confirm_override_{cname}"] = True

    # Override confirmation
    if st.session_state.get(f"confirm_override_{cname}"):
        st.warning("This will mark all tasks as complete. Are you sure?")
        oc1, oc2, _ = st.columns([0.15, 0.15, 0.7])
        with oc1:
            if st.button("Yes, override", key=f"yes_override_{cname}", type="primary"):
                for t in client.get("tasks", []):
                    t["status"] = "completed"
                client["status"] = "Completed"
                client["progress"] = 100
                client["tasks_complete"] = client["tasks_total"]
                st.session_state.pop(f"confirm_override_{cname}", None)
                st.rerun()
        with oc2:
            if st.button("Cancel", key=f"cancel_override_{cname}", type="secondary"):
                st.session_state.pop(f"confirm_override_{cname}", None)
                st.rerun()

    # Note form
    if st.session_state.get(f"show_note_{cname}"):
        with st.container(border=True):
            note_text = st.text_area(
                "Internal note (only visible to advisors)",
                key=f"note_input_{cname}",
            )
            nc1, nc2, _ = st.columns([0.15, 0.15, 0.7])
            with nc1:
                if st.button("Save Note", key=f"save_note_{cname}", type="primary"):
                    if note_text.strip():
                        if "client_notes" not in st.session_state:
                            st.session_state.client_notes = {}
                        if cname not in st.session_state.client_notes:
                            st.session_state.client_notes[cname] = []
                        st.session_state.client_notes[cname].append({
                            "text": note_text.strip(),
                            "timestamp": datetime.now().strftime("%b %d, %I:%M %p"),
                        })
                    st.session_state.pop(f"show_note_{cname}", None)
                    st.rerun()
            with nc2:
                if st.button("Cancel", key=f"cancel_note_{cname}", type="secondary"):
                    st.session_state.pop(f"show_note_{cname}", None)
                    st.rerun()

    # Existing notes
    notes = st.session_state.get("client_notes", {}).get(cname, [])
    if notes:
        _section_heading("INTERNAL NOTES")
        for note in notes:
            with st.container(border=True):
                st.markdown(
                    f'<p style="color:#334155;font-size:0.85rem;margin:0;">{note["text"]}</p>'
                    f'<p style="color:#94A3B8;font-size:0.75rem;margin:0.25rem 0 0 0;">{note["timestamp"]}</p>',
                    unsafe_allow_html=True,
                )

    # Task-by-task breakdown
    _section_heading("TASK DETAILS")
    for task in client.get("tasks", []):
        is_done = task["status"] == "completed"
        data = task.get("submitted")
        with st.container(border=True):
            if is_done:
                st.markdown(
                    f'<p style="font-size:1rem;font-weight:600;color:#10B981;margin:0;">'
                    f'\u2713 &nbsp;{task["title"]}</p>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f'<p style="font-size:1rem;font-weight:600;color:#94A3B8;margin:0;">'
                    f'\u25CB &nbsp;{task["title"]}</p>',
                    unsafe_allow_html=True,
                )
            if not is_done:
                st.markdown(
                    '<p style="color:#94A3B8;font-size:0.85rem;font-style:italic;'
                    'margin:0.25rem 0 0 0;">Awaiting client submission</p>',
                    unsafe_allow_html=True,
                )
            elif data:
                if "files" in data:
                    for f in data["files"]:
                        st.markdown(
                            f'<p style="color:#334155;font-size:0.85rem;margin:0.2rem 0 0 1.25rem;">'
                            f'\u2022 {f}</p>', unsafe_allow_html=True,
                        )
                if "signed_by" in data:
                    st.markdown(
                        f'<p style="color:#334155;font-size:0.85rem;margin:0.25rem 0 0 0;">'
                        f'Signed by <strong>{data["signed_by"]}</strong> on '
                        f'{data.get("signed_date", "N/A")}</p>', unsafe_allow_html=True,
                    )
                if "cpa_name" in data:
                    c1, c2 = st.columns(2)
                    with c1:
                        st.markdown(
                            f'<p style="color:#334155;font-size:0.85rem;margin:0.25rem 0 0 0;">'
                            f'<strong>Name:</strong> {data["cpa_name"]}<br>'
                            f'<strong>Firm:</strong> {data.get("cpa_firm", "N/A")}</p>',
                            unsafe_allow_html=True,
                        )
                    with c2:
                        st.markdown(
                            f'<p style="color:#334155;font-size:0.85rem;margin:0.25rem 0 0 0;">'
                            f'<strong>Email:</strong> {data["cpa_email"]}<br>'
                            f'<strong>Phone:</strong> {data["cpa_phone"]}</p>',
                            unsafe_allow_html=True,
                        )
                if "goal" in data:
                    c1, c2 = st.columns(2)
                    with c1:
                        st.markdown(
                            f'<p style="color:#334155;font-size:0.85rem;margin:0.25rem 0 0 0;">'
                            f'<strong>Goal:</strong> {data["goal"]}<br>'
                            f'<strong>Time Horizon:</strong> {data["time_horizon"]}<br>'
                            f'<strong>Risk Tolerance:</strong> {data["risk_tolerance"]}</p>',
                            unsafe_allow_html=True,
                        )
                    with c2:
                        st.markdown(
                            f'<p style="color:#334155;font-size:0.85rem;margin:0.25rem 0 0 0;">'
                            f'<strong>Income:</strong> {data["income"]}<br>'
                            f'<strong>Net Worth:</strong> {data["net_worth"]}<br>'
                            f'<strong>Accounts:</strong> {data["accounts"]}</p>',
                            unsafe_allow_html=True,
                        )
                if "date" in data and "time" in data:
                    st.markdown(
                        f'<p style="color:#334155;font-size:0.85rem;margin:0.25rem 0 0 0;">'
                        f'Scheduled for <strong>{data["date"]}</strong> at '
                        f'<strong>{data["time"]}</strong></p>',
                        unsafe_allow_html=True,
                    )

    # Chat with this client
    st.markdown("")
    render_advisor_chat(client["name"])


# ---------------------------------------------------------------------------
# Add New Client dialog
# ---------------------------------------------------------------------------

@st.dialog("Add New Client", width="large")
def add_client_dialog():
    st.markdown(
        '<p style="color:#64748B;font-size:0.9rem;margin:0 0 1.25rem 0;">'
        "Enter the client's information and select which onboarding tasks to assign.</p>",
        unsafe_allow_html=True,
    )
    _section_heading("CLIENT INFORMATION")
    c1, c2 = st.columns(2)
    with c1:
        client_name = st.text_input("Full Name", placeholder="e.g. Alex Johnson")
    with c2:
        client_email = st.text_input("Email Address", placeholder="e.g. alex.j@email.com")
    c3, c4 = st.columns(2)
    with c3:
        client_phone = st.text_input("Phone Number", placeholder="e.g. (555) 123-4567")
    with c4:
        client_type = st.selectbox("Client Type", ["Individual", "Joint / Household", "Trust", "Entity"])

    _section_heading("WELCOME EMAIL")
    welcome_msg = st.text_area(
        "Personal message (included in welcome email)",
        value="Welcome to Compound! We're excited to work with you. "
              "Please complete the onboarding tasks below so we can get started.",
        height=80,
    )

    _section_heading("STANDARD TASKS")
    st.markdown(
        '<p style="color:#64748B;font-size:0.8rem;margin:0 0 0.5rem 0;">'
        "These are included for every new client.</p>",
        unsafe_allow_html=True,
    )
    standard_sel = {}
    for task in STANDARD_TASKS:
        standard_sel[task["title"]] = st.checkbox(task["title"], value=True, key=f"std_{task['title']}")

    _section_heading("OPTIONAL TASKS")
    st.markdown(
        '<p style="color:#64748B;font-size:0.8rem;margin:0 0 0.5rem 0;">'
        "Add these based on the client's needs.</p>",
        unsafe_allow_html=True,
    )
    optional_sel = {}
    for task in OPTIONAL_TASKS:
        optional_sel[task["title"]] = st.checkbox(task["title"], value=False, key=f"opt_{task['title']}")

    selected = [t for t, on in {**standard_sel, **optional_sel}.items() if on]
    total_tasks = len(selected)

    st.markdown("---")
    if client_name.strip() and client_email.strip():
        st.markdown(
            f'<p style="color:#334155;font-size:0.9rem;margin:0;">'
            f'<strong>{total_tasks} tasks</strong> will be assigned to '
            f'<strong>{client_name.strip()}</strong> and a welcome email '
            f'will be sent to <strong>{client_email.strip()}</strong>.</p>',
            unsafe_allow_html=True,
        )
    st.markdown("")
    if st.button("Create Client & Send Welcome Email \u2192", type="primary"):
        if not client_name.strip() or not client_email.strip():
            st.error("Please provide the client's name and email address.")
        elif total_tasks == 0:
            st.error("Please select at least one task.")
        else:
            st.session_state.clients.append({
                "name": client_name.strip(),
                "email": client_email.strip(),
                "progress": 0,
                "status": "In Progress",
                "days_elapsed": 0,
                "tasks_complete": 0,
                "tasks_total": total_tasks,
                "next_task": selected[0],
                "velocity": "normal",
                "last_activity": "Just now",
                "unread_messages": 0,
                "tasks": [{"title": t, "status": "pending", "submitted": None} for t in selected],
            })
            st.session_state.new_client_name = client_name.strip()
            st.session_state.new_client_email = client_email.strip()
            st.rerun()


# ---------------------------------------------------------------------------
# Advisor Dashboard — main view
# ---------------------------------------------------------------------------

def _get_clients():
    return st.session_state.clients


def render_advisor_dashboard():
    clients = _get_clients()
    current = st.session_state.get("current_client")
    if current is not None:
        render_client_detail(clients[current])
        return

    _compound_header("Advisor HQ")
    st.markdown("")

    # Title + Add Client
    tc, bc = st.columns([0.75, 0.25])
    with tc:
        st.markdown("## Onboarding Pipeline")
    with bc:
        if st.button("+ Add New Client", type="primary"):
            add_client_dialog()

    # New-client success toast
    if st.session_state.get("new_client_name"):
        name = st.session_state.pop("new_client_name")
        email = st.session_state.pop("new_client_email", "")
        st.success(f"**{name}** has been added and a welcome email was sent to {email}.")

    st.markdown("")

    # Metric cards
    mc1, mc2, mc3, mc4 = st.columns(4)
    with mc1:
        with st.container(border=True):
            st.metric("Active Onboardings", len(clients))
    with mc2:
        with st.container(border=True):
            avg_p = sum(c["progress"] for c in clients) / len(clients) if clients else 0
            st.metric("Avg Completion", f"{int(avg_p)}%")
    with mc3:
        with st.container(border=True):
            avg_d = sum(c["days_elapsed"] for c in clients) / len(clients) if clients else 0
            st.metric("Avg Time", f"{int(avg_d)} days", delta="-7 days", delta_color="inverse")
    with mc4:
        with st.container(border=True):
            stalled = sum(1 for c in clients if c["status"] == "Stalled")
            st.metric("Stalled", stalled, delta_color="off")

    # Activity feed
    render_activity_feed()

    # Quick actions
    _section_heading("QUICK ACTIONS")
    qa1, qa2, qa3 = st.columns(3)
    with qa1:
        if st.button("Remind All Stalled Clients", type="secondary"):
            n = sum(1 for c in clients if c["status"] == "Stalled")
            if n:
                st.success(f"Reminders sent to {n} stalled client(s).")
            else:
                st.info("No stalled clients right now.")
    with qa2:
        if st.button("Export Pipeline Report", type="secondary"):
            st.info("Report exported to downloads.")
    with qa3:
        if st.button("Add Internal Note (Bulk)", key="bulk_note_btn", type="secondary"):
            st.session_state.show_bulk_note = True

    if st.session_state.get("show_bulk_note"):
        with st.container(border=True):
            bulk_client = st.selectbox(
                "Select client",
                [c["name"] for c in clients],
                key="bulk_note_client",
            )
            bulk_text = st.text_area("Note", key="bulk_note_text")
            bn1, bn2, _ = st.columns([0.12, 0.12, 0.76])
            with bn1:
                if st.button("Save", key="bulk_note_save", type="primary"):
                    if bulk_text.strip():
                        if "client_notes" not in st.session_state:
                            st.session_state.client_notes = {}
                        if bulk_client not in st.session_state.client_notes:
                            st.session_state.client_notes[bulk_client] = []
                        st.session_state.client_notes[bulk_client].append({
                            "text": bulk_text.strip(),
                            "timestamp": datetime.now().strftime("%b %d, %I:%M %p"),
                        })
                    st.session_state.pop("show_bulk_note", None)
                    st.rerun()
            with bn2:
                if st.button("Cancel", key="bulk_note_cancel", type="secondary"):
                    st.session_state.pop("show_bulk_note", None)
                    st.rerun()

    # Client overview
    _section_heading("CLIENT OVERVIEW")
    if not clients:
        st.info("No clients yet. Click **+ Add New Client** to get started.")
    for i, client in enumerate(clients):
        render_client_card(client, i)

    # Intelligence section
    _section_heading("INTELLIGENCE & INSIGHTS")

    i1, i2 = st.columns(2)
    with i1:
        with st.container(border=True):
            st.markdown("##### Bottleneck Detection")
            st.markdown(
                '<p style="color:#334155;font-size:0.9rem;line-height:1.8;margin:0;">'
                '<strong style="color:#EF4444;">1.</strong> <strong>Tax Return Upload</strong> '
                '\u2014 35% of clients delay here (avg +3 days)<br>'
                '<strong style="color:#F59E0B;">2.</strong> <strong>Financial Questionnaire</strong> '
                '\u2014 25% delay (avg +2 days)<br>'
                '<strong style="color:#10B981;">3.</strong> <strong>Kickoff Scheduling</strong> '
                '\u2014 Usually smooth (avg same day)</p>',
                unsafe_allow_html=True,
            )
            st.markdown("")
            st.markdown(
                '<p style="color:#64748B;font-size:0.85rem;margin:0;">'
                'Clients who upload tax returns first complete onboarding '
                '<strong>2.3 days faster</strong>.</p>',
                unsafe_allow_html=True,
            )
    with i2:
        with st.container(border=True):
            st.markdown("##### Performance Trends")
            st.markdown(
                '<p style="color:#334155;font-size:0.9rem;line-height:1.8;margin:0;">'
                'Avg completion time: <strong>7 days</strong> '
                '(\u2193 from 8 days) \U0001f7e2<br>'
                'Completion rate: <strong>75%</strong> '
                '(\u2191 from 68%) \U0001f7e2<br>'
                'New onboardings started: <strong>4</strong> '
                '(\u2192 same) \u26aa</p>',
                unsafe_allow_html=True,
            )
            st.markdown("")
            st.markdown(
                '<p style="color:#64748B;font-size:0.85rem;margin:0;">'
                '<strong>Forecast:</strong> At current pace, you\'ll complete '
                '<strong>15 onboardings</strong> this month.</p>',
                unsafe_allow_html=True,
            )

    # Key insights
    _section_heading("KEY INSIGHTS")
    ki1, ki2 = st.columns(2)
    with ki1:
        st.info(
            "**Sarah Martinez** is at 80% and almost done \u2014 just needs to "
            "schedule her kickoff call. Consider sending a reminder."
        )
    with ki2:
        st.warning(
            "**James Chen** has been stalled for 12 days at 40%. "
            "Tax returns are overdue. Reach out to unblock."
        )


# ---------------------------------------------------------------------------
# Login page
# ---------------------------------------------------------------------------

# Demo credentials
DEMO_ACCOUNTS = {
    "advisor": {
        "email": "will.johnson@compound.com",
        "password": "compound",
        "name": "Will Johnson",
        "role": "advisor",
    },
    "client": {
        "email": "client@email.com",
        "password": "compound",
        "name": "Alex Johnson",
        "role": "client",
    },
}


def render_login_page():
    # Hide sidebar on login page
    st.markdown(
        "<style>section[data-testid='stSidebar']{display:none;}</style>",
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="login-container">
            <div class="login-logo"><span>C</span></div>
            <p class="login-title">Compound Planning</p>
            <p class="login-subtitle">Sign in to your onboarding portal</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Center the form
    _, col, _ = st.columns([1, 1.5, 1])
    with col:
        with st.container(border=True):
            _section_heading("SIGN IN")
            email = st.text_input("Email address", placeholder="you@email.com")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            st.markdown("")
            if st.button("Sign In", type="primary"):
                matched = None
                for acct in DEMO_ACCOUNTS.values():
                    if email.strip().lower() == acct["email"] and password == acct["password"]:
                        matched = acct
                        break
                if matched:
                    st.session_state.logged_in = True
                    st.session_state.user_role = matched["role"]
                    st.session_state.user_name = matched["name"]
                    st.session_state.user_email = matched["email"]
                    st.rerun()
                elif email.strip() or password:
                    st.error("Invalid email or password. Try the demo credentials below.")
                else:
                    st.warning("Please enter your email and password.")

        st.markdown("")
        with st.container(border=True):
            st.markdown(
                '<p style="font-size:0.75rem;font-weight:600;text-transform:uppercase;'
                'letter-spacing:0.08em;color:#64748B;margin:0 0 0.75rem 0;">DEMO CREDENTIALS</p>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<p style="color:#334155;font-size:0.85rem;line-height:1.8;margin:0;">'
                '<strong>Advisor login:</strong><br>'
                'will.johnson@compound.com &nbsp;/&nbsp; compound</p>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<p style="color:#334155;font-size:0.85rem;line-height:1.8;margin:0.5rem 0 0 0;">'
                '<strong>Client login:</strong><br>'
                'client@email.com &nbsp;/&nbsp; compound</p>',
                unsafe_allow_html=True,
            )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    # Init data
    if "tasks" not in st.session_state:
        st.session_state.tasks = copy.deepcopy(INITIAL_TASKS)
    if "clients" not in st.session_state:
        st.session_state.clients = copy.deepcopy(INITIAL_CLIENTS)

    # Show login if not authenticated
    if not st.session_state.get("logged_in"):
        render_login_page()
        return

    # Sidebar
    st.sidebar.markdown(
        """
        <div style="display:flex;align-items:center;gap:0.6rem;margin-bottom:1.5rem;">
            <div style="width:28px;height:28px;
                        background:linear-gradient(135deg,#3B82F6 0%,#1D4ED8 100%);
                        border-radius:6px;display:flex;align-items:center;
                        justify-content:center;">
                <span style="color:#fff;font-weight:700;font-size:0.85rem;">C</span>
            </div>
            <span style="font-size:1rem;font-weight:700;color:#FFFFFF !important;">
                Compound
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    role = st.session_state.user_role
    user_name = st.session_state.user_name

    # Show logged-in user info
    st.sidebar.markdown(
        f'<p style="color:#94A3B8 !important;font-size:0.8rem;margin:0 0 1rem 0;">'
        f'Signed in as<br>'
        f'<strong style="color:#FFFFFF !important;">{user_name}</strong></p>',
        unsafe_allow_html=True,
    )

    # Navigation based on role
    if role == "advisor":
        view = st.sidebar.radio(
            "Navigate",
            ["Advisor Dashboard"],
            label_visibility="collapsed",
        )
    else:
        view = st.sidebar.radio(
            "Navigate",
            ["Client Portal"],
            label_visibility="collapsed",
        )

    st.sidebar.markdown("---")

    if st.sidebar.button("Sign Out"):
        st.session_state.clear()
        st.rerun()

    if st.sidebar.button("Reset Demo"):
        role_backup = st.session_state.user_role
        name_backup = st.session_state.user_name
        email_backup = st.session_state.user_email
        st.session_state.clear()
        st.session_state.logged_in = True
        st.session_state.user_role = role_backup
        st.session_state.user_name = name_backup
        st.session_state.user_email = email_backup
        st.session_state.tasks = copy.deepcopy(INITIAL_TASKS)
        st.session_state.clients = copy.deepcopy(INITIAL_CLIENTS)
        st.rerun()

    # Route to correct view
    if role == "client":
        render_client_portal()
    else:
        render_advisor_dashboard()


if __name__ == "__main__":
    main()
