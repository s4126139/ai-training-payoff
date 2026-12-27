// The same business case as src/model.py, so the dashboard can recalculate in the browser.
// Keep the two files in step: same formulas, same order.
// Every formula has a source in docs/evidence.md (items F1 to F9).

function businessCase(a) {
  // What a year of saved time is worth, if this many hours are saved each week
  const valuePerWeeklyHour = a.weeks_worked * a.hourly_cost * a.share_used;

  const benefit = (a.minutes_saved_per_week / 60) * valuePerWeeklyHour;
  const cost = a.course_hours * (a.hourly_cost + a.learning_cost_per_hour) + a.license_per_year;
  return {
    benefit,
    cost,
    net: benefit - cost,
    back_per_dollar: benefit / cost,
    roi_pct: ((benefit - cost) / cost) * 100,
    break_even_minutes: (cost / valuePerWeeklyHour) * 60,
  };
}

// The longest course that the yearly benefit would pay for.
function breakEvenCourseHours(benefit, a) {
  return (benefit - a.license_per_year) / (a.hourly_cost + a.learning_cost_per_hour);
}

if (typeof module !== "undefined") module.exports = { businessCase, breakEvenCourseHours };
