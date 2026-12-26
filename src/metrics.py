"""Pure display logic for GDP dashboard metrics.

Missing and zero-valued historical figures should not cause runtime errors.
"""
import math

def format_gdp_metric(first, last):
    """Return (value, delta, delta_color) for Streamlit st.metric.

    Values are GDP in US dollars, or None/NaN for missing observations.
    """
    try:
        last = float(last)
    except (ValueError, TypeError, OverflowError):
        return ("n/a", "n/a", "off")
    if not math.isfinite(last):
        return ("n/a", "n/a", "off")
    value = f"{last / 1_000_000_000:,.0f}B"
    try:
        first = float(first)
    except (ValueError, TypeError, OverflowError):
        return (value, "n/a", "off")
    if not math.isfinite(first) or first <= 0 or last < 0:
        return (value, "n/a", "off")
    growth = last / first
    if not math.isfinite(growth):
        return (value, "n/a", "off")
    return (value, f"{growth:,.2f}x", "normal")
