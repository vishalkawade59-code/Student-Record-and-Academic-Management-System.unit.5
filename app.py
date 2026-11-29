"""Main Streamlit application entry point for the Academic Performance Analytics Dashboard."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from src.dashboard_pages import (
    render_about_page,
    render_attendance_analytics_page,
    render_data_cleaning_page,
    render_overview_page,
    render_performance_analytics_page,
    render_reports_page,
    render_semester_comparison_page,
    render_student_records_page,
    render_subject_analysis_page,
)
from src.data_generator import save_all_sample_datasets
from src.data_manager import clean_student_dataset, load_csv_dataset
from src.pandas_analysis import apply_filters
from src.ui_theme import inject_custom_css


DEFAULT_DATA_PATH = Path("data/student_academic_records.csv")

PAGES = [
    "1. Overview Dashboard",
    "2. Student Records",
    "3. Performance Analytics",
    "4. Attendance Analytics",
    "5. Subject Analysis",
    "6. Semester Comparison",
    "7. Data Cleaning",
    "8. Reports",
    "9. About Project",
]


def _load_default_dataset() -> pd.DataFrame:
    """Load default clean student dataset, generating sample files if absent."""
    if not DEFAULT_DATA_PATH.exists():
        save_all_sample_datasets("data")
    df, _ = load_csv_dataset(DEFAULT_DATA_PATH)
    cleaned, _ = clean_student_dataset(df)
    return cleaned


def _init_session_state() -> None:
    """Initialize active dataset and metadata in Streamlit session state."""
    if "active_df" not in st.session_state:
        st.session_state["active_df"] = _load_default_dataset()
        st.session_state["dataset_name"] = "Default Sample Dataset (120 Students)"
        st.session_state["last_cleaning_report"] = None


def main() -> None:
    """Configure Streamlit app, sidebar navigation, dataset selector, and filters."""
    st.set_page_config(
        page_title="Academic Performance Analytics Dashboard",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_custom_css()
    _init_session_state()

    with st.sidebar:
        st.markdown("## 🎓 Academic Analytics")
        st.caption("Student Record & Academic Management System")
        page = st.radio("Navigation", PAGES, label_visibility="collapsed")

        st.divider()
        st.markdown("### Dataset Source")
        uploaded_csv = st.file_uploader(
            "Upload CSV (Standard or Legacy SMS)",
            type=["csv"],
            key="sidebar_csv_uploader",
        )
        if uploaded_csv is not None:
            sig = f"{uploaded_csv.name}:{uploaded_csv.size}"
            if st.session_state.get("last_uploaded_sig") != sig:
                raw_df, mapped = load_csv_dataset(uploaded_csv.getvalue())
                cleaned_df, report = clean_student_dataset(raw_df, columns_mapped=mapped)
                st.session_state["active_df"] = cleaned_df
                st.session_state["dataset_name"] = uploaded_csv.name
                st.session_state["last_cleaning_report"] = report
                st.session_state["last_uploaded_sig"] = sig
                st.success(f"Loaded & validated {uploaded_csv.name}")

        if st.button("Reset to Default Dataset", width="stretch"):
            st.session_state["active_df"] = _load_default_dataset()
            st.session_state["dataset_name"] = "Default Sample Dataset (120 Students)"
            st.session_state["last_cleaning_report"] = None
            st.session_state.pop("last_uploaded_sig", None)
            st.rerun()

        st.caption(f"Active: **{st.session_state['dataset_name']}**")

        active_df: pd.DataFrame = st.session_state["active_df"]
        st.divider()
        st.markdown("### Dynamic Filters")

        all_depts = sorted(active_df["Department"].dropna().astype(str).unique().tolist())
        all_sems = sorted(active_df["Semester"].dropna().astype(int).unique().tolist())
        all_subjects = sorted(active_df["Subject"].dropna().astype(str).unique().tolist())
        all_years = sorted(active_df["Academic Year"].dropna().astype(str).unique().tolist())

        sel_depts = st.multiselect("Department", all_depts, default=[])
        sel_sems = st.multiselect("Semester", all_sems, default=[])
        sel_subjects = st.multiselect("Subject", all_subjects, default=[])
        sel_years = st.multiselect("Academic Year", all_years, default=[])
        search_query = st.text_input("Search Student / Subject", placeholder="Name, ID, or Subject...")

    filtered_df = apply_filters(
        active_df,
        departments=sel_depts or None,
        semesters=sel_sems or None,
        subjects=sel_subjects or None,
        academic_years=sel_years or None,
        search_query=search_query,
    )

    if page == PAGES[0]:
        render_overview_page(filtered_df)
    elif page == PAGES[1]:
        render_student_records_page(filtered_df)
    elif page == PAGES[2]:
        render_performance_analytics_page(filtered_df)
    elif page == PAGES[3]:
        render_attendance_analytics_page(filtered_df)
    elif page == PAGES[4]:
        render_subject_analysis_page(filtered_df)
    elif page == PAGES[5]:
        render_semester_comparison_page(filtered_df)
    elif page == PAGES[6]:
        render_data_cleaning_page()
    elif page == PAGES[7]:
        render_reports_page(filtered_df)
    elif page == PAGES[8]:
        render_about_page()


if __name__ == "__main__":
    main()
