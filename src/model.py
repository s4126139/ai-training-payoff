"""The business case: what one trained person returns in the first year.

Every formula has a source in docs/evidence.md (items F1 to F12 and T5).
Every number comes from data/clean/model_inputs.csv.
"""
import math


def business_case(minutes_saved_per_week, weeks_worked, hourly_cost, share_used,
                  course_hours, learning_cost_per_hour, license_per_year):
    # What a year of saved time is worth, if this many hours are saved each week
    value_per_weekly_hour = weeks_worked * hourly_cost * share_used

    benefit = minutes_saved_per_week / 60 * value_per_weekly_hour
    cost = course_hours * (hourly_cost + learning_cost_per_hour) + license_per_year
    return {
        "benefit": benefit,
        "cost": cost,
        "net": benefit - cost,
        "back_per_dollar": benefit / cost,
        "roi_pct": (benefit - cost) / cost * 100,
        "break_even_minutes": cost / value_per_weekly_hour * 60,
    }


def break_even_course_hours(benefit, hourly_cost, learning_cost_per_hour, license_per_year):
    """The longest course that the yearly benefit would pay for."""
    return (benefit - license_per_year) / (hourly_cost + learning_cost_per_hour)


def people_per_group(effect_sd, z_significance, z_power):
    """Pilot size: people needed in each of two groups to detect an effect, in standard deviations."""
    return math.ceil(2 * (z_significance + z_power) ** 2 / effect_sd ** 2)
