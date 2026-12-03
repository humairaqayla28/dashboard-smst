import json
import pandas as pd
import plotly.express as px
import streamlit as st


# =====================================
# PLOTLY COLOR THEME
# =====================================

def apply_chart_theme(fig):
    fig.update_layout(
        paper_bgcolor="#F7F3E8",
        plot_bgcolor="#F7F3E8",

        font=dict(
            family="Arial",
            size=12,
            color="#3E2723"
        ),

        title_font=dict(
            color="#5D0703",
            size=18
        ),

        legend=dict(
            font=dict(
                color="#3E2723",
                size=12
            )
        ),

        xaxis=dict(
            tickfont=dict(color="#3E2723"),
            title_font=dict(color="#3E2723"),
            gridcolor="#E5DDCA"
        ),

        yaxis=dict(
            tickfont=dict(color="#3E2723"),
            title_font=dict(color="#3E2723"),
            gridcolor="#E5DDCA"
        ),

        colorway=[
            "#5D0703",
            "#BAD797",
            "#F4C9D6",
            "#282B4A",
            "#3E2723",
            "#E6B85C"
        ]
    )

    # Mengubah warna tulisan di dalam grafik
    fig.update_traces(
        textfont=dict(color="#3E2723")
    )

    return fig

# =========================================================
# DATA
# Dataset 114 responden diambil dari file HTML dashboard asli.
# =========================================================
RAW_DATA = [
  {
    "participant_id": "P300105",
    "age": 14,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 2,
    "daily_screen_hours": 4.7,
    "daily_notifications": 97,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 15,
    "primary_purpose": "Content creation",
    "avg_sleep_hours": 5.4,
    "anxiety_score_0to27": 13,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 7,
    "fomo_1to10": 6,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P300149",
    "age": 15,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 4,
    "daily_screen_hours": 3.8,
    "daily_notifications": 105,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 17,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.4,
    "anxiety_score_0to27": 17,
    "low_mood_score_0to27": 2,
    "life_satisfaction_1to10": 4,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 10,
    "fomo_1to10": 9,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 6,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P300170",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "X/Twitter",
    "platforms_used_count": 5,
    "daily_screen_hours": 6.7,
    "daily_notifications": 65,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 22,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.5,
    "anxiety_score_0to27": 15,
    "low_mood_score_0to27": 3,
    "life_satisfaction_1to10": 9,
    "loneliness_1to10": 9,
    "self_esteem_1to10": 3,
    "fomo_1to10": 6,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P300304",
    "age": 17,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "LinkedIn",
    "platforms_used_count": 3,
    "daily_screen_hours": 1.8,
    "daily_notifications": 28,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 40,
    "primary_purpose": "Work/career",
    "avg_sleep_hours": 7.0,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 8,
    "fomo_1to10": 2,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P300327",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 4,
    "daily_screen_hours": 5.1,
    "daily_notifications": 26,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 47,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 8.0,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 6,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 4,
    "fomo_1to10": 3,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P300524",
    "age": 13,
    "gender": "Non-binary",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 1,
    "daily_screen_hours": 2.9,
    "daily_notifications": 54,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 10,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 8.1,
    "anxiety_score_0to27": 14,
    "low_mood_score_0to27": 8,
    "life_satisfaction_1to10": 10,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 7,
    "fomo_1to10": 4,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 1,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P300606",
    "age": 18,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 7,
    "daily_screen_hours": 2.9,
    "daily_notifications": 32,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 8,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 7.7,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 7,
    "life_satisfaction_1to10": 9,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 7,
    "fomo_1to10": 3,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P300637",
    "age": 17,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 2,
    "daily_screen_hours": 3.8,
    "daily_notifications": 19,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 19,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 5.7,
    "anxiety_score_0to27": 4,
    "low_mood_score_0to27": 4,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 6,
    "fomo_1to10": 8,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P300670",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 2,
    "daily_screen_hours": 7.8,
    "daily_notifications": 266,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 20,
    "primary_purpose": "Content creation",
    "avg_sleep_hours": 5.1,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 4,
    "fomo_1to10": 9,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P300845",
    "age": 16,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 2,
    "daily_screen_hours": 3.0,
    "daily_notifications": 34,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 27,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 7.4,
    "anxiety_score_0to27": 16,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 4,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 6,
    "fomo_1to10": 9,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P301002",
    "age": 16,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 8,
    "daily_screen_hours": 2.6,
    "daily_notifications": 110,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 37,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 7.5,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 2,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 5,
    "fomo_1to10": 6,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P301052",
    "age": 15,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 6,
    "daily_screen_hours": 0.8,
    "daily_notifications": 11,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 50,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 7.3,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 3,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 6,
    "fomo_1to10": 2,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P301159",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 10.9,
    "daily_notifications": 174,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 13,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.5,
    "anxiety_score_0to27": 21,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 9,
    "self_esteem_1to10": 2,
    "fomo_1to10": 10,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P301226",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 3,
    "daily_screen_hours": 2.0,
    "daily_notifications": 33,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 40,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.3,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 8,
    "self_esteem_1to10": 3,
    "fomo_1to10": 5,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 1,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P301301",
    "age": 17,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 4,
    "daily_screen_hours": 4.6,
    "daily_notifications": 38,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 3,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 6.6,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 7,
    "fomo_1to10": 5,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 1,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P301352",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Reddit",
    "platforms_used_count": 4,
    "daily_screen_hours": 4.9,
    "daily_notifications": 166,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 19,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 7.5,
    "anxiety_score_0to27": 20,
    "low_mood_score_0to27": 2,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 6,
    "fomo_1to10": 7,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 1,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P301385",
    "age": 15,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 5,
    "daily_screen_hours": 2.0,
    "daily_notifications": 73,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 20,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.0,
    "anxiety_score_0to27": 7,
    "low_mood_score_0to27": 2,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 8,
    "fomo_1to10": 4,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 0,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P301411",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Snapchat",
    "platforms_used_count": 3,
    "daily_screen_hours": 4.4,
    "daily_notifications": 117,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 8,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 7.1,
    "anxiety_score_0to27": 11,
    "low_mood_score_0to27": 7,
    "life_satisfaction_1to10": 9,
    "loneliness_1to10": 1,
    "self_esteem_1to10": 5,
    "fomo_1to10": 6,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P301440",
    "age": 18,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 8,
    "daily_screen_hours": 5.6,
    "daily_notifications": 397,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 24,
    "primary_purpose": "Work/career",
    "avg_sleep_hours": None,
    "anxiety_score_0to27": 11,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 7,
    "fomo_1to10": 6,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P301589",
    "age": 17,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Snapchat",
    "platforms_used_count": 5,
    "daily_screen_hours": 3.9,
    "daily_notifications": 93,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 26,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 7.1,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 8,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 5,
    "fomo_1to10": 3,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P301640",
    "age": 16,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 2,
    "daily_screen_hours": 3.5,
    "daily_notifications": 35,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 10,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 6.7,
    "anxiety_score_0to27": 14,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 8,
    "self_esteem_1to10": 7,
    "fomo_1to10": 4,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P301665",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 1,
    "daily_screen_hours": 3.5,
    "daily_notifications": 36,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 15,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.8,
    "anxiety_score_0to27": 1,
    "low_mood_score_0to27": 3,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 8,
    "self_esteem_1to10": 2,
    "fomo_1to10": 5,
    "social_comparison_1to10": 9,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P301725",
    "age": 15,
    "gender": "Non-binary",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Facebook",
    "platforms_used_count": 3,
    "daily_screen_hours": 6.4,
    "daily_notifications": 67,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 22,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 7.0,
    "anxiety_score_0to27": 25,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 4,
    "fomo_1to10": 1,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P301738",
    "age": 14,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 3,
    "daily_screen_hours": 2.5,
    "daily_notifications": 50,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 4,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 7.4,
    "anxiety_score_0to27": 1,
    "low_mood_score_0to27": 13,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 9,
    "fomo_1to10": 7,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P301760",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 1,
    "daily_screen_hours": 4.2,
    "daily_notifications": 51,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 8,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 8.1,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 8,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 8,
    "fomo_1to10": 6,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P301945",
    "age": 14,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 2,
    "daily_screen_hours": 1.9,
    "daily_notifications": 27,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 4,
    "primary_purpose": "Work/career",
    "avg_sleep_hours": 5.5,
    "anxiety_score_0to27": 5,
    "low_mood_score_0to27": 7,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 6,
    "fomo_1to10": 7,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P302021",
    "age": 14,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Facebook",
    "platforms_used_count": 1,
    "daily_screen_hours": 0.8,
    "daily_notifications": 19,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 57,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 7.5,
    "anxiety_score_0to27": 5,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 8,
    "self_esteem_1to10": 7,
    "fomo_1to10": 3,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P302089",
    "age": 16,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 3.8,
    "daily_notifications": 8,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 7,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 7.1,
    "anxiety_score_0to27": 16,
    "low_mood_score_0to27": 2,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 8,
    "fomo_1to10": 5,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P302090",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 4,
    "daily_screen_hours": 1.5,
    "daily_notifications": 31,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 13,
    "primary_purpose": "Work/career",
    "avg_sleep_hours": 7.4,
    "anxiety_score_0to27": 11,
    "low_mood_score_0to27": 6,
    "life_satisfaction_1to10": 9,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 3,
    "fomo_1to10": 1,
    "social_comparison_1to10": 2,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P302193",
    "age": 18,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 1,
    "daily_screen_hours": 6.4,
    "daily_notifications": 54,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 12,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 5.8,
    "anxiety_score_0to27": 23,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 8,
    "self_esteem_1to10": 5,
    "fomo_1to10": 9,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P302198",
    "age": 18,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "X/Twitter",
    "platforms_used_count": 2,
    "daily_screen_hours": 2.9,
    "daily_notifications": 23,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 26,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 8.0,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 4,
    "fomo_1to10": 5,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P302275",
    "age": 15,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 5,
    "daily_screen_hours": 3.5,
    "daily_notifications": 35,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 21,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 7.2,
    "anxiety_score_0to27": 6,
    "low_mood_score_0to27": 2,
    "life_satisfaction_1to10": 9,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 6,
    "fomo_1to10": 3,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 1,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P302308",
    "age": 15,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Snapchat",
    "platforms_used_count": 3,
    "daily_screen_hours": 2.2,
    "daily_notifications": 29,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 1,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 6.0,
    "anxiety_score_0to27": 5,
    "low_mood_score_0to27": 4,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 7,
    "fomo_1to10": 4,
    "social_comparison_1to10": 1,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P302382",
    "age": 18,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Reddit",
    "platforms_used_count": 6,
    "daily_screen_hours": 7.1,
    "daily_notifications": 77,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 5,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.3,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 2,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 10,
    "fomo_1to10": 9,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P302417",
    "age": 18,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 4,
    "daily_screen_hours": 1.7,
    "daily_notifications": 61,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 49,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 7.0,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 11,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 4,
    "fomo_1to10": 6,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P302461",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 1.8,
    "daily_notifications": 39,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 24,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 5.9,
    "anxiety_score_0to27": 11,
    "low_mood_score_0to27": 4,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 1,
    "self_esteem_1to10": 5,
    "fomo_1to10": 4,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P302563",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 4.2,
    "daily_notifications": 89,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 19,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 5.7,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 2,
    "life_satisfaction_1to10": 9,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 9,
    "fomo_1to10": 2,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P302607",
    "age": 17,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 3,
    "daily_screen_hours": 11.7,
    "daily_notifications": 33,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 7,
    "primary_purpose": "Work/career",
    "avg_sleep_hours": 6.9,
    "anxiety_score_0to27": 18,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 4,
    "fomo_1to10": 8,
    "social_comparison_1to10": 10,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P302626",
    "age": 17,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 2,
    "daily_screen_hours": 1.0,
    "daily_notifications": 41,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 37,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 6.8,
    "anxiety_score_0to27": 18,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 8,
    "fomo_1to10": 1,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P302694",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 2,
    "daily_screen_hours": 4.0,
    "daily_notifications": 83,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 32,
    "primary_purpose": "Content creation",
    "avg_sleep_hours": 5.9,
    "anxiety_score_0to27": 8,
    "low_mood_score_0to27": 3,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 6,
    "fomo_1to10": 5,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 1,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P302704",
    "age": 14,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 2,
    "daily_screen_hours": 4.8,
    "daily_notifications": 20,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 44,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 5.8,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 10,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 9,
    "self_esteem_1to10": 4,
    "fomo_1to10": 7,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P302787",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 8,
    "daily_screen_hours": 5.2,
    "daily_notifications": 63,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 27,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 8.3,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 4,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 7,
    "fomo_1to10": 4,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P302789",
    "age": 16,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "LinkedIn",
    "platforms_used_count": 1,
    "daily_screen_hours": 1.8,
    "daily_notifications": 41,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 10,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 8.7,
    "anxiety_score_0to27": 6,
    "low_mood_score_0to27": 7,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 6,
    "fomo_1to10": 4,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P302804",
    "age": 13,
    "gender": "Non-binary",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 5,
    "daily_screen_hours": 3.4,
    "daily_notifications": 30,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 20,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 7.7,
    "anxiety_score_0to27": 11,
    "low_mood_score_0to27": 4,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 4,
    "fomo_1to10": 6,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P302843",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 4.2,
    "daily_notifications": 122,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 14,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 8.5,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 1,
    "self_esteem_1to10": 7,
    "fomo_1to10": 5,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P302887",
    "age": 15,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 3,
    "daily_screen_hours": 3.9,
    "daily_notifications": 73,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 12,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 7.0,
    "anxiety_score_0to27": 15,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 8,
    "fomo_1to10": 7,
    "social_comparison_1to10": 2,
    "physical_activity_days_per_week": 5,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P303134",
    "age": 14,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Facebook",
    "platforms_used_count": 1,
    "daily_screen_hours": 2.9,
    "daily_notifications": 36,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 11,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 4.6,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 3,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 1,
    "self_esteem_1to10": 7,
    "fomo_1to10": 4,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P303236",
    "age": 18,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 7,
    "daily_screen_hours": 5.0,
    "daily_notifications": 95,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 10,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 5.1,
    "anxiety_score_0to27": 16,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 5,
    "fomo_1to10": 7,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 5,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P303291",
    "age": 16,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 1,
    "daily_screen_hours": 0.9,
    "daily_notifications": 25,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 3,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 8.0,
    "anxiety_score_0to27": 5,
    "low_mood_score_0to27": 8,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 6,
    "fomo_1to10": 4,
    "social_comparison_1to10": 1,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P303308",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "X/Twitter",
    "platforms_used_count": 3,
    "daily_screen_hours": 9.4,
    "daily_notifications": 154,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 7,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 5.5,
    "anxiety_score_0to27": 25,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 8,
    "self_esteem_1to10": 2,
    "fomo_1to10": 9,
    "social_comparison_1to10": 9,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P303318",
    "age": 18,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Facebook",
    "platforms_used_count": 5,
    "daily_screen_hours": 1.0,
    "daily_notifications": 15,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 38,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 7.1,
    "anxiety_score_0to27": 8,
    "low_mood_score_0to27": 7,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 7,
    "fomo_1to10": 4,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P303321",
    "age": 16,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 0.8,
    "daily_notifications": 21,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 20,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 7.8,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 4,
    "fomo_1to10": 4,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P303447",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "X/Twitter",
    "platforms_used_count": 6,
    "daily_screen_hours": 4.1,
    "daily_notifications": 18,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 42,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 7.4,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 1,
    "fomo_1to10": 3,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P303477",
    "age": 18,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Reddit",
    "platforms_used_count": 1,
    "daily_screen_hours": 2.9,
    "daily_notifications": 76,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 21,
    "primary_purpose": "Content creation",
    "avg_sleep_hours": 7.1,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 7,
    "fomo_1to10": 4,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P303579",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 5,
    "daily_screen_hours": 3.4,
    "daily_notifications": 87,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 19,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 4.2,
    "anxiety_score_0to27": 23,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 10,
    "fomo_1to10": 6,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P303606",
    "age": 14,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 2,
    "daily_screen_hours": 4.6,
    "daily_notifications": 60,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 17,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 6.0,
    "anxiety_score_0to27": 14,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 7,
    "fomo_1to10": 5,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P303610",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 7,
    "daily_screen_hours": 3.6,
    "daily_notifications": 57,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 6,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 6.4,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 9,
    "fomo_1to10": 5,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 1,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P303737",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Snapchat",
    "platforms_used_count": 3,
    "daily_screen_hours": 5.0,
    "daily_notifications": 85,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 9,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 8.4,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 5,
    "fomo_1to10": 4,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P303741",
    "age": 16,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 5,
    "daily_screen_hours": 5.8,
    "daily_notifications": 121,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 30,
    "primary_purpose": "Work/career",
    "avg_sleep_hours": 4.9,
    "anxiety_score_0to27": 16,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 8,
    "self_esteem_1to10": 5,
    "fomo_1to10": 6,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P303815",
    "age": 17,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 4,
    "daily_screen_hours": 1.0,
    "daily_notifications": 7,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 16,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 7.3,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 10,
    "life_satisfaction_1to10": 9,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 4,
    "fomo_1to10": 2,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P303825",
    "age": 15,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 3,
    "daily_screen_hours": 2.9,
    "daily_notifications": 93,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 11,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 7.0,
    "anxiety_score_0to27": 14,
    "low_mood_score_0to27": 4,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 4,
    "fomo_1to10": 2,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P303860",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 1,
    "daily_screen_hours": 2.8,
    "daily_notifications": 37,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 17,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 6.1,
    "anxiety_score_0to27": 8,
    "low_mood_score_0to27": 8,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 5,
    "fomo_1to10": 7,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 5,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P303988",
    "age": 17,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 7,
    "daily_screen_hours": 2.8,
    "daily_notifications": 83,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 41,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 8.2,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 7,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 10,
    "fomo_1to10": 2,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P303998",
    "age": 13,
    "gender": None,
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 1,
    "daily_screen_hours": 1.2,
    "daily_notifications": 13,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 7,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 6.7,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 9,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 8,
    "fomo_1to10": 7,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P304083",
    "age": 15,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Snapchat",
    "platforms_used_count": 2,
    "daily_screen_hours": 2.5,
    "daily_notifications": 5,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 12,
    "primary_purpose": "Content creation",
    "avg_sleep_hours": 7.1,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 6,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 7,
    "fomo_1to10": 1,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P304144",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 1,
    "daily_screen_hours": 0.6,
    "daily_notifications": 13,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 8,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 9.3,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 8,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 9,
    "fomo_1to10": 7,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P304408",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 4,
    "daily_screen_hours": 9.4,
    "daily_notifications": 94,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 21,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 6.2,
    "anxiety_score_0to27": 20,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 4,
    "loneliness_1to10": 8,
    "self_esteem_1to10": 3,
    "fomo_1to10": 8,
    "social_comparison_1to10": 10,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P304421",
    "age": 18,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Facebook",
    "platforms_used_count": 6,
    "daily_screen_hours": 4.3,
    "daily_notifications": 79,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 3,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 6.7,
    "anxiety_score_0to27": 14,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 3,
    "fomo_1to10": 7,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 1,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P304451",
    "age": 18,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 5,
    "daily_screen_hours": 6.3,
    "daily_notifications": 89,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 67,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": None,
    "anxiety_score_0to27": 15,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 8,
    "fomo_1to10": 7,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P304482",
    "age": 15,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 7,
    "daily_screen_hours": 3.2,
    "daily_notifications": 47,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 31,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 7.6,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 5,
    "fomo_1to10": 1,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P304584",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 2,
    "daily_screen_hours": 0.3,
    "daily_notifications": 5,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 34,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 6.9,
    "anxiety_score_0to27": 16,
    "low_mood_score_0to27": 7,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 8,
    "fomo_1to10": 4,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P304638",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 2,
    "daily_screen_hours": 6.5,
    "daily_notifications": 53,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 16,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 5.7,
    "anxiety_score_0to27": 13,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 4,
    "loneliness_1to10": 8,
    "self_esteem_1to10": 7,
    "fomo_1to10": 9,
    "social_comparison_1to10": 9,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P304654",
    "age": 13,
    "gender": "Non-binary",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 4,
    "daily_screen_hours": 2.9,
    "daily_notifications": 190,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 18,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.7,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 9,
    "loneliness_1to10": 1,
    "self_esteem_1to10": 5,
    "fomo_1to10": 3,
    "social_comparison_1to10": 2,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P304657",
    "age": 14,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Reddit",
    "platforms_used_count": 5,
    "daily_screen_hours": 1.6,
    "daily_notifications": 34,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 6,
    "primary_purpose": "Content creation",
    "avg_sleep_hours": 7.3,
    "anxiety_score_0to27": 6,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 8,
    "fomo_1to10": 8,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P304757",
    "age": 15,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Snapchat",
    "platforms_used_count": 3,
    "daily_screen_hours": 1.9,
    "daily_notifications": 24,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 40,
    "primary_purpose": "Work/career",
    "avg_sleep_hours": 7.5,
    "anxiety_score_0to27": 8,
    "low_mood_score_0to27": 6,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 10,
    "fomo_1to10": 6,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 1,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P304808",
    "age": 18,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 1,
    "daily_screen_hours": 2.4,
    "daily_notifications": 13,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 13,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.4,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 9,
    "loneliness_1to10": 8,
    "self_esteem_1to10": 8,
    "fomo_1to10": 8,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P304837",
    "age": 17,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Snapchat",
    "platforms_used_count": 2,
    "daily_screen_hours": 10.5,
    "daily_notifications": 235,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 21,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 5.6,
    "anxiety_score_0to27": 23,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 3,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 4,
    "fomo_1to10": 8,
    "social_comparison_1to10": 9,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P305009",
    "age": 18,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 4.4,
    "daily_notifications": 37,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 33,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 6.3,
    "anxiety_score_0to27": 16,
    "low_mood_score_0to27": 6,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 6,
    "fomo_1to10": 4,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P305088",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Facebook",
    "platforms_used_count": 4,
    "daily_screen_hours": 4.1,
    "daily_notifications": 92,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 14,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 6.8,
    "anxiety_score_0to27": 15,
    "low_mood_score_0to27": 9,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 8,
    "fomo_1to10": 5,
    "social_comparison_1to10": 1,
    "physical_activity_days_per_week": 5,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P305096",
    "age": 16,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Snapchat",
    "platforms_used_count": 2,
    "daily_screen_hours": 1.1,
    "daily_notifications": 44,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 9,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 8.5,
    "anxiety_score_0to27": 7,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 6,
    "fomo_1to10": 4,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P305184",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Snapchat",
    "platforms_used_count": 4,
    "daily_screen_hours": 3.5,
    "daily_notifications": 36,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 15,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.1,
    "anxiety_score_0to27": 13,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 7,
    "fomo_1to10": 8,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 1,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P305289",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 4.0,
    "daily_notifications": 63,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 23,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 7.9,
    "anxiety_score_0to27": 8,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 5,
    "fomo_1to10": 4,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P305380",
    "age": 17,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 4,
    "daily_screen_hours": 4.4,
    "daily_notifications": 59,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 10,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.1,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 2,
    "fomo_1to10": 3,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P305388",
    "age": 18,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 1,
    "daily_screen_hours": 3.4,
    "daily_notifications": 83,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 14,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.4,
    "anxiety_score_0to27": 11,
    "low_mood_score_0to27": 3,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 5,
    "fomo_1to10": 6,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P305428",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 3,
    "daily_screen_hours": 2.9,
    "daily_notifications": 86,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 26,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 7.0,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 8,
    "fomo_1to10": 3,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P305520",
    "age": 14,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Reddit",
    "platforms_used_count": 3,
    "daily_screen_hours": 1.2,
    "daily_notifications": 21,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 20,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 7.4,
    "anxiety_score_0to27": 11,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 10,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 7,
    "fomo_1to10": 3,
    "social_comparison_1to10": 2,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P305523",
    "age": 18,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 3,
    "daily_screen_hours": 1.3,
    "daily_notifications": 23,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 7,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 7.7,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 6,
    "fomo_1to10": 4,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 5,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P305642",
    "age": 17,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "X/Twitter",
    "platforms_used_count": 3,
    "daily_screen_hours": 7.1,
    "daily_notifications": 56,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 28,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 7.1,
    "anxiety_score_0to27": 19,
    "low_mood_score_0to27": 7,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 6,
    "fomo_1to10": 10,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P305762",
    "age": 13,
    "gender": "Non-binary",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 5,
    "daily_screen_hours": 4.3,
    "daily_notifications": 80,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 32,
    "primary_purpose": "Work/career",
    "avg_sleep_hours": 7.4,
    "anxiety_score_0to27": 16,
    "low_mood_score_0to27": 2,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 8,
    "fomo_1to10": 3,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P305792",
    "age": 17,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "LinkedIn",
    "platforms_used_count": 2,
    "daily_screen_hours": 5.4,
    "daily_notifications": 75,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 1,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 6.9,
    "anxiety_score_0to27": 19,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 6,
    "fomo_1to10": 7,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P305831",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 5,
    "daily_screen_hours": 1.8,
    "daily_notifications": 9,
    "night_time_use": "Never",
    "minutes_to_first_check_after_waking": 14,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 6.6,
    "anxiety_score_0to27": 6,
    "low_mood_score_0to27": 4,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 8,
    "fomo_1to10": 4,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P305847",
    "age": 18,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 4,
    "daily_screen_hours": 1.7,
    "daily_notifications": 20,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 7,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.3,
    "anxiety_score_0to27": 4,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 7,
    "fomo_1to10": 1,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P305880",
    "age": 18,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 6.9,
    "daily_notifications": 142,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 45,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 7.2,
    "anxiety_score_0to27": 22,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 5,
    "fomo_1to10": 4,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P305893",
    "age": 16,
    "gender": "Prefer not to say",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 2,
    "daily_screen_hours": 2.5,
    "daily_notifications": 21,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 22,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 6.7,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 4,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 4,
    "fomo_1to10": 4,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P305955",
    "age": 18,
    "gender": "Non-binary",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 3,
    "daily_screen_hours": 2.9,
    "daily_notifications": 23,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 17,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 7.2,
    "anxiety_score_0to27": 15,
    "low_mood_score_0to27": 9,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 7,
    "fomo_1to10": 5,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P306052",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Snapchat",
    "platforms_used_count": 2,
    "daily_screen_hours": 1.1,
    "daily_notifications": 15,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 12,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 4.7,
    "anxiety_score_0to27": 7,
    "low_mood_score_0to27": 2,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 6,
    "fomo_1to10": 4,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P306076",
    "age": 17,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Snapchat",
    "platforms_used_count": 5,
    "daily_screen_hours": 0.8,
    "daily_notifications": 17,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 45,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 7.0,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 9,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 9,
    "fomo_1to10": 4,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 4,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P306333",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 4,
    "daily_screen_hours": 0.8,
    "daily_notifications": 12,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 17,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 8.1,
    "anxiety_score_0to27": 6,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 7,
    "fomo_1to10": 7,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P306374",
    "age": 13,
    "gender": "Prefer not to say",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 1,
    "daily_screen_hours": 4.1,
    "daily_notifications": 18,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 1,
    "primary_purpose": "Work/career",
    "avg_sleep_hours": 6.0,
    "anxiety_score_0to27": 14,
    "low_mood_score_0to27": 2,
    "life_satisfaction_1to10": 5,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 3,
    "fomo_1to10": 7,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 6,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P306414",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 6,
    "daily_screen_hours": 5.3,
    "daily_notifications": 89,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 21,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.2,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 5,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 9,
    "self_esteem_1to10": 4,
    "fomo_1to10": 7,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 0,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P306430",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 5,
    "daily_screen_hours": 7.7,
    "daily_notifications": 86,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 5,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 6.4,
    "anxiety_score_0to27": 22,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 10,
    "self_esteem_1to10": 7,
    "fomo_1to10": 7,
    "social_comparison_1to10": 5,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P306493",
    "age": 16,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 7,
    "daily_screen_hours": 1.1,
    "daily_notifications": 19,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 7,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 6.9,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 8,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 1,
    "self_esteem_1to10": 7,
    "fomo_1to10": 6,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "Yes",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P306507",
    "age": 14,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Reddit",
    "platforms_used_count": 4,
    "daily_screen_hours": 1.3,
    "daily_notifications": 24,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 6,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.6,
    "anxiety_score_0to27": 5,
    "low_mood_score_0to27": 8,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 3,
    "fomo_1to10": 4,
    "social_comparison_1to10": 4,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  },
  {
    "participant_id": "P306521",
    "age": 14,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 4.1,
    "daily_notifications": 114,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 13,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 7.6,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 3,
    "self_esteem_1to10": 7,
    "fomo_1to10": 8,
    "social_comparison_1to10": 2,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P306554",
    "age": 17,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 4,
    "daily_screen_hours": 9.0,
    "daily_notifications": 245,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 12,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 5.9,
    "anxiety_score_0to27": 18,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 6,
    "fomo_1to10": 5,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P306556",
    "age": 16,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 2,
    "daily_screen_hours": 5.3,
    "daily_notifications": 56,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 22,
    "primary_purpose": "Work/career",
    "avg_sleep_hours": 5.0,
    "anxiety_score_0to27": 18,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 4,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 5,
    "fomo_1to10": 7,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P306700",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 2.0,
    "daily_notifications": 40,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 16,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 6.9,
    "anxiety_score_0to27": 10,
    "low_mood_score_0to27": 6,
    "life_satisfaction_1to10": 7,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 4,
    "fomo_1to10": 4,
    "social_comparison_1to10": 2,
    "physical_activity_days_per_week": 5,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P306706",
    "age": 14,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Instagram",
    "platforms_used_count": 3,
    "daily_screen_hours": 6.7,
    "daily_notifications": 400,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 4,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 5.9,
    "anxiety_score_0to27": 16,
    "low_mood_score_0to27": 0,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 8,
    "fomo_1to10": 6,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 1,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P306730",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "Reddit",
    "platforms_used_count": 7,
    "daily_screen_hours": 0.7,
    "daily_notifications": 12,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 37,
    "primary_purpose": "Connection with friends",
    "avg_sleep_hours": 7.4,
    "anxiety_score_0to27": 7,
    "low_mood_score_0to27": 10,
    "life_satisfaction_1to10": 10,
    "loneliness_1to10": 4,
    "self_esteem_1to10": 6,
    "fomo_1to10": 1,
    "social_comparison_1to10": 7,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "Yes, succeeded",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P306768",
    "age": 16,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 3,
    "daily_screen_hours": 1.4,
    "daily_notifications": 30,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 6,
    "primary_purpose": "News/information",
    "avg_sleep_hours": 8.2,
    "anxiety_score_0to27": 9,
    "low_mood_score_0to27": 13,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 6,
    "fomo_1to10": 1,
    "social_comparison_1to10": 1,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "No",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P306805",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "TikTok",
    "platforms_used_count": 2,
    "daily_screen_hours": 5.3,
    "daily_notifications": 20,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 9,
    "primary_purpose": "Passing time/boredom",
    "avg_sleep_hours": 5.9,
    "anxiety_score_0to27": 17,
    "low_mood_score_0to27": 1,
    "life_satisfaction_1to10": 4,
    "loneliness_1to10": 7,
    "self_esteem_1to10": 7,
    "fomo_1to10": 5,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 2,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "At-risk"
  },
  {
    "participant_id": "P306809",
    "age": 17,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 6,
    "daily_screen_hours": 3.0,
    "daily_notifications": 17,
    "night_time_use": "Every night",
    "minutes_to_first_check_after_waking": 32,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 6.5,
    "anxiety_score_0to27": 15,
    "low_mood_score_0to27": 4,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 6,
    "self_esteem_1to10": 8,
    "fomo_1to10": 6,
    "social_comparison_1to10": 3,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "Considering it",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P306824",
    "age": 13,
    "gender": "Female",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "LinkedIn",
    "platforms_used_count": 1,
    "daily_screen_hours": 2.6,
    "daily_notifications": 36,
    "night_time_use": "Often",
    "minutes_to_first_check_after_waking": 11,
    "primary_purpose": "Content creation",
    "avg_sleep_hours": 7.8,
    "anxiety_score_0to27": 12,
    "low_mood_score_0to27": 12,
    "life_satisfaction_1to10": 8,
    "loneliness_1to10": 5,
    "self_esteem_1to10": 6,
    "fomo_1to10": 2,
    "social_comparison_1to10": 8,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "No",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Moderate"
  },
  {
    "participant_id": "P306949",
    "age": 13,
    "gender": "Male",
    "occupation": "Student",
    "region": "Asia",
    "most_used_platform": "YouTube",
    "platforms_used_count": 3,
    "daily_screen_hours": 2.8,
    "daily_notifications": 43,
    "night_time_use": "Sometimes",
    "minutes_to_first_check_after_waking": 5,
    "primary_purpose": "Entertainment",
    "avg_sleep_hours": 7.6,
    "anxiety_score_0to27": 7,
    "low_mood_score_0to27": 3,
    "life_satisfaction_1to10": 6,
    "loneliness_1to10": 2,
    "self_esteem_1to10": 6,
    "fomo_1to10": 6,
    "social_comparison_1to10": 6,
    "physical_activity_days_per_week": 3,
    "uses_screen_time_limits": "Yes",
    "attempted_digital_detox": "Yes, failed",
    "seeks_mental_health_support": "No",
    "wellbeing_band": "Good"
  }
]

RAW_ROWS = 7000
RAW_COLS = 25
RAW_DUPLICATES = 0

st.set_page_config(
    page_title="Kelompok Icha Tekkim | Insight Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Palet warna mengikuti dashboard HTML asli
GREEN_DARK = "#173b37"
GREEN = "#1d5b52"
GREEN_MID = "#34796b"
GOLD = "#bd9a68"
BG = "#f4f6f3"
INK = "#203b35"
MUTED = "#75847c"
PALETTE = ["#28766c", "#c18d52", "#698ba3", "#bd786d",
           "#8b7da2", "#7c9b86", "#b5a06c", "#73857d"]


st.markdown("""
<style>

/* BACKGROUND UTAMA */
.stApp {
    background-color: #F7F3E8;
    color: #3E2723;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #5D0703;
}

[data-testid="stSidebar"] * {
    color: #FFEDAC;
}

/* SEMUA JUDUL */
h1, h2, h3, h4, h5 {
    color: #5D0703 !important;
}

/* JUDUL GLOBAL FILTERS */
h2, h3 {
    color: #3E2723 !important;
}

/* LABEL FILTER: GENDER, PLATFORM, SCREEN TIME */
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
.stSelectbox label,
.stMultiSelect label,
.stSlider label {
    color: #3E2723 !important;
    font-weight: 600 !important;
}

/* TEKS PILIHAN FILTER */
[data-baseweb="select"] *,
[data-baseweb="select"] input {
    color: #3E2723 !important;
}

/* KOTAK FILTER */
[data-baseweb="select"] > div {
    background-color: #FFFDF7 !important;
    border: 1px solid #BAD797 !important;
    border-radius: 10px;
}

/* KARTU KPI */
[data-testid="stMetric"] {
    background-color: #BAD797;
    padding: 18px;
    border-radius: 15px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: #3E2723 !important;
}

/* TOMBOL */
.stButton > button {
    background-color: #5D0703;
    color: #FFEDAC;
    border-radius: 10px;
}

/* BACKGROUND GRAFIK */
[data-testid="stPlotlyChart"] {
    background-color: #F7F3E8;
}

</style>
""", unsafe_allow_html=True)

# ------------------------- Data preparation -------------------------
df = pd.DataFrame(RAW_DATA)
df["_screen_time_category"] = pd.cut(
    df["daily_screen_hours"],
    bins=[float("-inf"), 3, 6, float("inf")],
    labels=["Low", "Medium", "High"],
    right=True,
)
df["_daily_screen_minutes"] = df["daily_screen_hours"] * 60
df["_is_tiktok"] = (df["most_used_platform"] == "TikTok").astype(int)
night_map = {"Never": 0, "Sometimes": 1, "Often": 2, "Every night": 3}
df["_night_time_ordinal"] = df["night_time_use"].map(night_map)

def fmt_num(value, decimals=2):
    if pd.isna(value):
        return "—"
    return f"{value:,.{decimals}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def count_frame(data, column, order=None):
    counts = data[column].fillna("Tidak diisi").value_counts()
    if order:
        labels = [x for x in order if x in counts.index]
        labels += [x for x in counts.index if x not in labels]
        counts = counts.reindex(labels)
    return counts.rename_axis("Kategori").reset_index(name="Responden")

def bar_chart(data, category, value="Responden", order=None, horizontal=True,
              title=None, color=GREEN_MID):
    plot = data.copy()
    if order:
        plot[category] = pd.Categorical(plot[category], categories=order, ordered=True)
        plot = plot.sort_values(category)
    if horizontal:
        fig = px.bar(plot, x=value, y=category, orientation="h", text=value,
                     color_discrete_sequence=[color])
    else:
        fig = px.bar(plot, x=category, y=value, text=value,
                     color_discrete_sequence=[color])
    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_layout(
        title=title, height=max(260, 42 * len(plot) + 90),
        margin=dict(l=8, r=25, t=25, b=8),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color=INK, size=11),
        showlegend=False,
    )
    fig.update_xaxes(showgrid=True, gridcolor="#edf2ee", zeroline=False, title=None)
    fig.update_yaxes(showgrid=False, title=None)
    return fig

def show_panel_title(title, caption=None):
    st.markdown(f'<div class="panel"><h3>{title}</h3>'
                + (f'<div class="panel-caption">{caption}</div>' if caption else ''),
                unsafe_allow_html=True)

def end_panel():
    st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------ Sidebar ------------------------------
with st.sidebar:
    st.markdown("""
    <div style="display:flex;gap:11px;align-items:center;padding:5px 2px 18px">
      <div style="background:#dce9df;color:#1c5148;border-radius:11px;width:42px;height:42px;
                  display:flex;align-items:center;justify-content:center;font-weight:850">IK</div>
      <div><div style="font-size:9px;letter-spacing:.15em;color:#9fbbb0;font-weight:750">STUDENT RESEARCH</div>
      <div style="font-size:16px;font-weight:750;color:white">Insight Dashboard</div>
      <div style="font-size:10px;color:#b5c9c0">Social Media &amp; Screen Time</div></div>
    </div>
    <div style="font-size:9px;letter-spacing:.15em;color:#8ba99d;padding:5px 0 8px">DASHBOARD MENU</div>
    """, unsafe_allow_html=True)
    page = st.radio(
        "Navigasi",
        ["Overview", "Platform & TikTok", "Usage & Wellbeing",
         "Preparation & Modeling", "Data Table"],
        label_visibility="collapsed",
    )
    st.markdown("""
    <div style="border-top:1px solid #42645c;margin-top:22px;padding-top:14px;
                color:#a4bbb1;font-size:10px;line-height:1.7">
      ● Analisis deskriptif<br/>Student · Asia · Usia 13–18 tahun
    </div>
    """, unsafe_allow_html=True)

# ------------------------------ Hero ------------------------------
st.markdown("""
<div class="hero">
  <div class="hero-kicker">DATA ANALYTICS PROJECT</div>
  <h1>KELOMPOK ICHA TEKKIM</h1>
  <p>Social Media &amp; Screen Time · Pola penggunaan media sosial pada pelajar di Asia</p>
</div>
""", unsafe_allow_html=True)

page_info = {
    "Overview": "Ringkasan pola penggunaan media sosial dan screen time pada pelajar di Asia.",
    "Platform & TikTok": "Perbandingan platform utama serta total screen time kelompok responden.",
    "Usage & Wellbeing": "Aktivitas harian, notifikasi, kebiasaan malam, tidur, dan indikator wellbeing.",
    "Preparation & Modeling": "Seleksi cohort, pemeriksaan kualitas data, fitur turunan, dan evaluasi model.",
    "Data Table": "Cari, telusuri, dan ekspor baris data yang sedang difilter.",
}
st.markdown(
    f'<div class="page-heading"><div class="small-muted">HALAMAN AKTIF</div>'
    f'<h2>{page}</h2><p>{page_info[page]}</p></div>',
    unsafe_allow_html=True,
)

# ------------------------------ Global filters ------------------------------
st.markdown("**Global filters**")
f1, f2, f3, f4, f5, f6 = st.columns([1, 1.25, 1, 1.1, 1.25, .85])
with f1:
    gender = st.selectbox("Gender", ["Semua gender"] + sorted(df["gender"].dropna().unique().tolist()))
with f2:
    platform = st.selectbox("Platform utama", ["Semua platform"] + sorted(df["most_used_platform"].dropna().unique().tolist()))
with f3:
    screen_cat = st.selectbox("Screen time", ["Semua kategori", "Low", "Medium", "High"])
with f4:
    night = st.selectbox("Penggunaan malam", ["Semua kategori"] + ["Never", "Sometimes", "Often", "Every night"])
with f5:
    purpose = st.selectbox("Tujuan penggunaan", ["Semua tujuan"] + sorted(df["primary_purpose"].dropna().unique().tolist()))
with f6:
    st.markdown("<div style='height:27px'></div>", unsafe_allow_html=True)
    reset = st.button("Reset filter ↺", use_container_width=True)

if reset:
    st.rerun()

filtered = df.copy()
if gender != "Semua gender":
    filtered = filtered[filtered["gender"] == gender]
if platform != "Semua platform":
    filtered = filtered[filtered["most_used_platform"] == platform]
if screen_cat != "Semua kategori":
    filtered = filtered[filtered["_screen_time_category"] == screen_cat]
if night != "Semua kategori":
    filtered = filtered[filtered["night_time_use"] == night]
if purpose != "Semua tujuan":
    filtered = filtered[filtered["primary_purpose"] == purpose]

active_filters = []
for label, value, default in [
    ("Gender", gender, "Semua gender"), ("Platform", platform, "Semua platform"),
    ("Screen time", screen_cat, "Semua kategori"), ("Malam", night, "Semua kategori"),
    ("Tujuan", purpose, "Semua tujuan"),
]:
    if value != default:
        active_filters.append(f"{label}: {value}")
filter_text = " · ".join(active_filters) if active_filters else "Seluruh responden dalam kelompok sasaran"
st.caption(f"Filter aktif — {filter_text} · {len(filtered)} responden ditampilkan.")

# ------------------------------ Common values ------------------------------
n = len(filtered)
avg_screen = filtered["daily_screen_hours"].mean()
avg_sleep = filtered["avg_sleep_hours"].mean()
platform_counts = filtered["most_used_platform"].value_counts()
night_counts = filtered["night_time_use"].value_counts()
top_platform = platform_counts.index[0] if len(platform_counts) else "—"
top_count = int(platform_counts.iloc[0]) if len(platform_counts) else 0
night_count = int(night_counts.get("Often", 0) + night_counts.get("Every night", 0))
night_share = 100 * night_count / n if n else 0

# ------------------------------ OVERVIEW ------------------------------
if page == "Overview":
    st.markdown("### Gambaran umum")
    st.caption("Ringkasan berdasarkan data yang sedang dipilih.")
    kpis = [
        ("TOTAL RESPONDEN", f"{n:,}".replace(",", "."), "Jumlah baris setelah filter"),
        ("RATA-RATA SCREEN TIME", f"{fmt_num(avg_screen)} jam" if n else "—", "Jam per hari"),
        ("PLATFORM TERBANYAK", top_platform, f"{top_count} responden" if n else "Platform utama"),
        ("RATA-RATA DURASI TIDUR", f"{fmt_num(avg_sleep)} jam" if n else "—", "Jam per malam · data tersedia"),
        ("PENGGUNAAN MALAM", f"{fmt_num(night_share,1)}%", "Often atau Every night"),
    ]
    cols = st.columns(5)
    for col, (label, value, foot) in zip(cols, kpis):
        with col:
            st.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div>'
                        f'<div class="kpi-value">{value}</div><div class="kpi-foot">{foot}</div></div>',
                        unsafe_allow_html=True)

    left, right = st.columns(2)
    with left:
        show_panel_title("Platform utama", "Jumlah responden berdasarkan platform yang paling sering dipilih.")
        c = count_frame(filtered, "most_used_platform",
                        ["Instagram", "YouTube", "TikTok", "Snapchat", "Reddit", "Facebook", "X/Twitter", "LinkedIn"])
        st.plotly_chart(bar_chart(c, "Kategori"), use_container_width=True)
        end_panel()
    with right:
        show_panel_title("Kategori screen time", "Kategori turunan dari total screen time harian.")
        c = count_frame(filtered, "_screen_time_category", ["Low", "Medium", "High"])
        st.plotly_chart(bar_chart(c, "Kategori"), use_container_width=True)
        end_panel()

    left, right = st.columns(2)
    with left:
        show_panel_title("Penggunaan media sosial pada malam hari", "Distribusi frekuensi night-time use.")
        c = count_frame(filtered, "night_time_use", ["Never", "Sometimes", "Often", "Every night"])
        st.plotly_chart(bar_chart(c, "Kategori"), use_container_width=True)
        end_panel()
    with right:
        show_panel_title("Tujuan utama penggunaan", "Primary purpose yang tercatat pada dataset.")
        c = count_frame(filtered, "primary_purpose")
        st.plotly_chart(bar_chart(c, "Kategori"), use_container_width=True)
        end_panel()

    st.markdown("### Insight dari data terpilih")
    a, b, c = st.columns(3)
    with a:
        st.markdown(f'<div class="panel"><b>Platform dominan</b><br>{top_platform} menjadi platform utama terbanyak, dipilih oleh {top_count} dari {n} responden ({(100*top_count/n if n else 0):.1f}%).</div>', unsafe_allow_html=True)
    with b:
        st.markdown(f'<div class="panel"><b>Penggunaan malam</b><br>{night_count} responden ({night_share:.1f}%) memilih Often atau Every night.</div>', unsafe_allow_html=True)
    with c:
        tk = int((filtered["most_used_platform"] == "TikTok").sum())
        st.markdown(f'<div class="panel"><b>Posisi TikTok</b><br>TikTok dipilih sebagai platform utama oleh {tk} responden ({(100*tk/n if n else 0):.1f}%). Ini bukan durasi khusus TikTok.</div>', unsafe_allow_html=True)

# ------------------------------ PLATFORM ------------------------------
elif page == "Platform & TikTok":
    st.markdown("### Platform & TikTok analysis")
    st.caption("Membandingkan platform utama dan karakteristik screen time harian responden.")
    counts = filtered["most_used_platform"].value_counts()
    ranking = counts.rename_axis("Platform").reset_index(name="Responden")
    left, right = st.columns([1.2, 1])
    with left:
        show_panel_title("Ranking platform utama", "Urutan berdasarkan jumlah responden.")
        st.plotly_chart(bar_chart(ranking, "Platform"), use_container_width=True)
        end_panel()
    with right:
        tk = filtered[filtered["most_used_platform"] == "TikTok"]
        others = filtered[filtered["most_used_platform"] != "TikTok"]
        rank = list(counts.index).index("TikTok") + 1 if "TikTok" in counts.index else None
        st.markdown("#### Fokus TikTok")
        m1, m2 = st.columns(2)
        m1.metric("Responden TikTok", len(tk), f"{(100*len(tk)/n if n else 0):.1f}% dari responden")
        m2.metric("Peringkat TikTok", f"#{rank}" if rank else "—")
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.write(f"Rata-rata total screen time (TikTok): **{fmt_num(tk.daily_screen_hours.mean())} jam**")
        st.write(f"Rata-rata total screen time (platform lain): **{fmt_num(others.daily_screen_hours.mean())} jam**")
        st.write(f"Median total screen time (TikTok): **{fmt_num(tk.daily_screen_hours.median())} jam**")
        end_panel()

    left, right = st.columns(2)
    with left:
        show_panel_title("Rata-rata total screen time per platform", "Jam per hari berdasarkan platform utama.")
        means = filtered.groupby("most_used_platform", observed=True)["daily_screen_hours"].mean().sort_values(ascending=False).rename_axis("Platform").reset_index(name="Jam")
        st.plotly_chart(bar_chart(means, "Platform", "Jam"), use_container_width=True)
        end_panel()
    with right:
        show_panel_title("Median total screen time per platform", "Median jam per hari.")
        medians = filtered.groupby("most_used_platform", observed=True)["daily_screen_hours"].median().sort_values(ascending=False).rename_axis("Platform").reset_index(name="Jam")
        st.plotly_chart(bar_chart(medians, "Platform", "Jam"), use_container_width=True)
        end_panel()

    summary = filtered.groupby("most_used_platform").agg(
        Responden=("participant_id", "count"),
        Mean=("daily_screen_hours", "mean"),
        Median=("daily_screen_hours", "median"),
    ).reset_index().rename(columns={"most_used_platform": "Platform"})
    summary["Proporsi"] = (summary["Responden"] / n * 100).round(1) if n else 0
    st.markdown("#### Ringkasan per platform")
    st.dataframe(summary, use_container_width=True, hide_index=True)
    st.markdown('<div class="note">Catatan interpretasi: <b>daily_screen_hours</b> adalah total screen time harian responden. Angka ini bukan durasi penggunaan TikTok secara spesifik. Perbandingan TikTok mengelompokkan responden berdasarkan platform utama yang mereka pilih.</div>', unsafe_allow_html=True)

# ------------------------------ USAGE & WELLBEING ------------------------------
elif page == "Usage & Wellbeing":
    st.markdown("### Usage patterns")
    st.caption("Kebiasaan penggunaan media sosial dan aktivitas digital.")
    a, b, c = st.columns(3)
    a.metric("Rata-rata notifikasi", fmt_num(filtered["daily_notifications"].mean(), 1), "Notifikasi per hari")
    b.metric("Cek pertama setelah bangun", f"{fmt_num(filtered['minutes_to_first_check_after_waking'].mean(),1)} menit")
    c.metric("Rata-rata platform", fmt_num(filtered["platforms_used_count"].mean()), "Jumlah platform digunakan")

    left, right = st.columns(2)
    with left:
        show_panel_title("Jumlah notifikasi harian", "Distribusi berdasarkan kelompok notifikasi.")
        bins = pd.cut(filtered["daily_notifications"], [-float("inf"),49,99,149,199,float("inf")],
                      labels=["0–49","50–99","100–149","150–199",">199"])
        cdf = bins.value_counts(sort=False).rename_axis("Kategori").reset_index(name="Responden")
        st.plotly_chart(bar_chart(cdf, "Kategori"), use_container_width=True)
        end_panel()
    with right:
        show_panel_title("Waktu cek pertama setelah bangun", "Kelompok menit setelah bangun tidur.")
        bins = pd.cut(filtered["minutes_to_first_check_after_waking"], [-float("inf"),15,30,60,float("inf")],
                      labels=["0–15 menit","16–30 menit","31–60 menit",">60 menit"])
        cdf = bins.value_counts(sort=False).rename_axis("Kategori").reset_index(name="Responden")
        st.plotly_chart(bar_chart(cdf, "Kategori"), use_container_width=True)
        end_panel()

    left, right = st.columns(2)
    with left:
        show_panel_title("Jumlah platform yang digunakan", "Distribusi platforms_used_count.")
        cdf = count_frame(filtered, "platforms_used_count")
        cdf["Kategori"] = cdf["Kategori"].astype(str) + " platform"
        st.plotly_chart(bar_chart(cdf, "Kategori"), use_container_width=True)
        end_panel()
    with right:
        show_panel_title("Pengaturan screen-time limit", "Apakah responden menggunakan batas waktu layar.")
        cdf = count_frame(filtered, "uses_screen_time_limits", ["Yes", "No"])
        st.plotly_chart(bar_chart(cdf, "Kategori"), use_container_width=True)
        end_panel()

    left, right = st.columns(2)
    with left:
        show_panel_title("Pengalaman digital detox", "Status percobaan digital detox.")
        cdf = count_frame(filtered, "attempted_digital_detox", ["Yes, succeeded", "Yes, failed", "No"])
        st.plotly_chart(bar_chart(cdf, "Kategori"), use_container_width=True)
        end_panel()
    with right:
        show_panel_title("Distribusi night-time use", "Frekuensi penggunaan pada malam hari.")
        cdf = count_frame(filtered, "night_time_use", ["Never", "Sometimes", "Often", "Every night"])
        st.plotly_chart(bar_chart(cdf, "Kategori"), use_container_width=True)
        end_panel()

    st.markdown("### Sleep & wellbeing")
    st.caption("Eksplorasi deskriptif hubungan screen time, tidur, dan indikator wellbeing.")
    left, right = st.columns(2)
    with left:
        show_panel_title("Rata-rata durasi tidur menurut screen time", "Jam tidur berdasarkan kategori screen time.")
        sleep = filtered.groupby("_screen_time_category", observed=True)["avg_sleep_hours"].mean().dropna().rename_axis("Kategori").reset_index(name="Jam")
        st.plotly_chart(bar_chart(sleep, "Kategori", "Jam"), use_container_width=True)
        end_panel()
    with right:
        show_panel_title("Wellbeing band", "Distribusi kategori wellbeing dari dataset.")
        cdf = count_frame(filtered, "wellbeing_band", ["Good", "Moderate", "At-risk"])
        st.plotly_chart(bar_chart(cdf, "Kategori"), use_container_width=True)
        end_panel()

    left, right = st.columns(2)
    with left:
        show_panel_title("Rata-rata skor psikologis", "Skala skor sesuai nama kolom pada dataset.")
        scores = pd.DataFrame({
            "Indikator": ["Anxiety", "Low mood"],
            "Skor rata-rata": [filtered["anxiety_score_0to27"].mean(), filtered["low_mood_score_0to27"].mean()]
        })
        st.plotly_chart(bar_chart(scores, "Indikator", "Skor rata-rata"), use_container_width=True)
        end_panel()
    with right:
        show_panel_title("Indikator sosial dan personal", "Skor rata-rata skala 1–10.")
        fields = {
            "Life satisfaction": "life_satisfaction_1to10",
            "Loneliness": "loneliness_1to10",
            "Self-esteem": "self_esteem_1to10",
            "FOMO": "fomo_1to10",
            "Social comparison": "social_comparison_1to10",
        }
        scores = pd.DataFrame({"Indikator": list(fields), "Skor rata-rata": [filtered[k].mean() for k in fields.values()]})
        st.plotly_chart(bar_chart(scores, "Indikator", "Skor rata-rata"), use_container_width=True)
        end_panel()

    st.markdown('<div class="note">Interpretasi perlu dibatasi: grafik ini bersifat <b>deskriptif dan eksploratif</b>. Pola yang terlihat tidak membuktikan hubungan sebab-akibat antara screen time, tidur, atau kondisi psikologis. Skor wellbeing merupakan data laporan diri dan bukan diagnosis klinis. Nilai tidur yang kosong tidak diisi dengan angka buatan; rata-rata dihitung dari jawaban yang tersedia.</div>', unsafe_allow_html=True)

# ------------------------------ PREPARATION & MODELING ------------------------------
elif page == "Preparation & Modeling":
    st.markdown("### Data preparation")
    st.caption("Ringkasan seleksi data, fitur turunan, dan evaluasi model.")
    audits = [
        ("BARIS DATA MENTAH", f"{RAW_ROWS:,}".replace(",", "."), "CSV sumber"),
        ("KOLOM DATA MENTAH", str(RAW_COLS), "Variabel awal"),
        ("DATA TERPILIH", str(len(df)), "Student · Asia · 13–18 tahun"),
        ("DUPLIKAT DATA MENTAH", str(RAW_DUPLICATES), "Pemeriksaan seluruh baris"),
    ]
    cols = st.columns(4)
    for col, (label, value, foot) in zip(cols, audits):
        with col:
            st.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div><div class="kpi-foot">{foot}</div></div>', unsafe_allow_html=True)

    st.markdown("#### Alur data preparation")
    steps = [
        ("01 · SOURCE", "Raw dataset", "7.000 baris dan 25 kolom dari CSV."),
        ("02 · SELECTION", "Filter kriteria", "Occupation = Student, Region = Asia, Age 13–18."),
        ("03 · INSPECTION", "Data quality", "Cek tipe data, missing values, dan duplikasi."),
        ("04 · TRANSFORM", "Feature derivation", "Turunkan kategori screen time dan fitur pendukung."),
        ("05 · OUTPUT", "Analysis dataset", "114 responden untuk eksplorasi dashboard."),
    ]
    cols = st.columns(5)
    for col, (step, title, desc) in zip(cols, steps):
        with col:
            st.markdown(f'<div class="panel"><div class="small-muted">{step}</div><b>{title}</b><p class="small-muted">{desc}</p></div>', unsafe_allow_html=True)

    left, right = st.columns(2)
    with left:
        show_panel_title("Missing values pada subset", "Kolom yang masih memiliki nilai kosong.")
        missing = df.isna().sum()
        missing = missing[missing > 0].sort_values(ascending=False).rename_axis("Kolom").reset_index(name="Missing")
        if len(missing):
            st.plotly_chart(bar_chart(missing, "Kolom", "Missing"), use_container_width=True)
        else:
            st.info("Tidak ditemukan missing values pada kolom yang diperiksa.")
        end_panel()
    with right:
        show_panel_title("Profil data setelah seleksi", "Informasi ringkas untuk tahap Data Understanding.")
        st.write(f"**Usia minimum–maksimum:** {df.age.min()}–{df.age.max()} tahun")
        st.write(f"**Jumlah kategori platform:** {df.most_used_platform.nunique()}")
        st.write(f"**Rata-rata screen time:** {fmt_num(df.daily_screen_hours.mean())} jam")
        st.write(f"**Rata-rata tidur (nilai tersedia):** {fmt_num(df.avg_sleep_hours.mean())} jam")
        st.write("**Kolom screen_time_category:** tidak ada di CSV; dibuat sebagai fitur turunan.")
        end_panel()

    st.markdown("### Feature creation & encoding")
    left, right = st.columns(2)
    with left:
        show_panel_title("Fitur turunan untuk analisis")
        st.write("**daily_screen_minutes** = daily_screen_hours × 60")
        st.write("**screen_time_category** = Low / Medium / High")
        st.write("**is_tiktok** = 1 jika platform utama TikTok")
        st.write("**night_time_ordinal** = Never 0 → Every night 3")
        st.caption("Batas kategori: Low ≤ 3 jam; Medium > 3 hingga 6 jam; High > 6 jam.")
        end_panel()
    with right:
        show_panel_title("Contoh encoding")
        st.code("""Ordinal encoding — night_time_use
Never       → 0
Sometimes   → 1
Often       → 2
Every night → 3

One-hot encoding — most_used_platform
platform_TikTok    → 0 / 1
platform_Instagram → 0 / 1
platform_YouTube   → 0 / 1
... kategori lain""")
        end_panel()

    cdf = count_frame(filtered, "_screen_time_category", ["Low", "Medium", "High"])
    show_panel_title("Distribusi fitur turunan screen time", "Jumlah responden setelah pembentukan kategori.")
    st.plotly_chart(bar_chart(cdf, "Kategori"), use_container_width=True)
    end_panel()

    st.markdown("### Modeling")
    st.caption("Baseline Linear Regression sebagaimana tercatat pada hasil proyek sebelumnya.")
    cols = st.columns(3)
    cols[0].metric("Mean Absolute Error", "1,78 jam", "Baseline result sebelumnya")
    cols[1].metric("R-squared", "−0,22", "Baseline result sebelumnya")
    cols[2].metric("Test data", "23", "80:20 split · subset 114")
    left, right = st.columns([1.2, 1])
    with left:
        show_panel_title("Ringkasan model")
        st.write("**Target:** daily_screen_hours")
        st.write("**Model:** Linear Regression")
        st.write("**Split:** Train 80% · Test 20%")
        st.write("**Random state:** 42")
        st.write("**Fitur numerik:** age, notifications, first check, sleep, platform count")
        st.write("**Fitur kategorikal:** platform, night-time use, primary purpose")
        end_panel()
    with right:
        show_panel_title("Interpretasi evaluasi")
        st.markdown('<div class="note"><b>MAE 1,78 jam</b> berarti prediksi model rata-rata meleset sekitar 1,78 jam pada data uji. <b>R² −0,22</b> menunjukkan performa model lebih buruk daripada baseline sederhana yang memprediksi rata-rata target pada data uji. Model ini belum memadai untuk digunakan sebagai prediktor.</div>', unsafe_allow_html=True)
        end_panel()
    st.markdown('<div class="note">Transparansi hasil: angka MAE, R², dan jumlah data uji di atas diambil dari hasil baseline yang telah dicantumkan pada brief proyek. Angka ini tidak dihitung ulang dalam dashboard karena notebook/pipeline modeling tidak disertakan bersama CSV terbaru. Verifikasi ulang diperlukan sebelum hasil tersebut dipakai sebagai hasil final laporan.</div>', unsafe_allow_html=True)

# ------------------------------ DATA TABLE ------------------------------
elif page == "Data Table":
    st.markdown("### Data explorer")
    st.caption("Telusuri data hasil filter dan ekspor baris yang sedang ditampilkan.")
    display_cols = [
        "participant_id", "age", "gender", "most_used_platform", "platforms_used_count",
        "daily_screen_hours", "_screen_time_category", "daily_notifications",
        "night_time_use", "minutes_to_first_check_after_waking", "primary_purpose",
        "avg_sleep_hours", "wellbeing_band",
    ]
    rename = {
        "participant_id":"ID", "age":"Age", "gender":"Gender",
        "most_used_platform":"Platform utama", "platforms_used_count":"Jumlah platform",
        "daily_screen_hours":"Screen time (jam)", "_screen_time_category":"Kategori screen time",
        "daily_notifications":"Notifikasi", "night_time_use":"Penggunaan malam",
        "minutes_to_first_check_after_waking":"Cek pertama (menit)",
        "primary_purpose":"Tujuan utama", "avg_sleep_hours":"Tidur (jam)",
        "wellbeing_band":"Wellbeing band",
    }
    search = st.text_input("Cari ID, platform, tujuan, atau nilai...", placeholder="Ketik kata kunci")
    page_size = st.selectbox("Jumlah baris per halaman", [10, 20, 50], index=1)
    table_df = filtered[display_cols].copy().rename(columns=rename)
    if search:
        mask = table_df.astype(str).apply(lambda col: col.str.contains(search, case=False, na=False)).any(axis=1)
        table_df = table_df[mask]
    total_pages = max(1, (len(table_df) + page_size - 1) // page_size)
    page_num = st.number_input("Halaman", min_value=1, max_value=total_pages, value=1, step=1)
    start = (page_num - 1) * page_size
    st.caption(f"{len(table_df)} dari {len(filtered)} baris · Halaman {page_num} dari {total_pages}")
    st.dataframe(table_df.iloc[start:start+page_size], use_container_width=True, hide_index=True)
    csv = table_df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        "Export CSV ↓", data=csv, file_name="kelompok_icha_tekim_filtered.csv",
        mime="text/csv", use_container_width=False,
    )

st.markdown("---")
st.caption("Sumber: social_media_screentime_mental_health_2026.csv · Dashboard Kelompok Icha Tekkim. Cohort analisis dibatasi pada Student, Asia, usia 13–18 tahun. Screen time category merupakan fitur turunan, bukan kolom asli pada CSV. Seluruh grafik deskriptif mengikuti filter global.")
