"""Pure display logic for GDP dashboard metrics.

Missing and zero-valued historical figures should not cause runtime errors.
"""
import math

def format_gdp_metric(first, last):
    """Return (value, delta, delta_color) for Streamlit st.metric.

    Values are GDP in US dollars, or None/NaN for missing observations.
    """
    try:
        first, last = float(first), float(last)
    except (ValueError, TypeError):
        return ("n/a", "n/a", "off")
    if not math.isfinite(last):
        return ("n/a", "n/a", "off")
    value = f"{last / 1_000_000_000:,.0f}B"
    if not math.isfinite(first) or first <= 0 or last < 0:
        return (value, "n/a", "off")
    return (value, f"{last / first:,.2f}x", "normal")
