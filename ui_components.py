"""
UI Components and Theme System for Complaint Analytics Dashboard
Provides reusable components with consistent styling and theming
"""
from __future__ import annotations

import streamlit as st
from typing import Optional, Literal, Any


class ThemeConfig:
    """Color theme configuration."""
    
    # Dark theme colors
    DARK_BG = "#030303"
    DARK_SIDEBAR = "rgba(12, 12, 20, 0.75)"
    DARK_CARD = "rgba(255,255,255,0.04)"
    DARK_TEXT = "#e2e8f0"
    DARK_TEXT_SECONDARY = "#94a3b8"
    DARK_ACCENT = "#6366f1"
    DARK_ACCENT_2 = "#8b5cf6"
    
    # Light theme colors
    LIGHT_BG = "#ffffff"
    LIGHT_SIDEBAR = "#f9fafb"
    LIGHT_CARD = "#f3f4f6"
    LIGHT_TEXT = "#111827"
    LIGHT_TEXT_SECONDARY = "#6b7280"
    LIGHT_ACCENT = "#4f46e5"
    LIGHT_ACCENT_2 = "#7c3aed"
    
    # Status colors
    SUCCESS = "#10b981"
    WARNING = "#f59e0b"
    ERROR = "#ef4444"
    INFO = "#3b82f6"
    
    # Semantic colors
    HIGH_PRIORITY = "#ef4444"
    MEDIUM_PRIORITY = "#f59e0b"
    LOW_PRIORITY = "#10b981"


def init_session_state():
    """Initialize session state variables."""
    if "theme" not in st.session_state:
        st.session_state.theme = "dark"
    if "page" not in st.session_state:
        st.session_state.page = "dashboard"
    if "refresh_count" not in st.session_state:
        st.session_state.refresh_count = 0


def get_theme_colors() -> dict[str, str]:
    """Get current theme colors."""
    is_dark = st.session_state.get("theme", "dark") == "dark"
    return {
        "bg": ThemeConfig.DARK_BG if is_dark else ThemeConfig.LIGHT_BG,
        "sidebar": ThemeConfig.DARK_SIDEBAR if is_dark else ThemeConfig.LIGHT_SIDEBAR,
        "card": ThemeConfig.DARK_CARD if is_dark else ThemeConfig.LIGHT_CARD,
        "text": ThemeConfig.DARK_TEXT if is_dark else ThemeConfig.LIGHT_TEXT,
        "text_secondary": ThemeConfig.DARK_TEXT_SECONDARY if is_dark else ThemeConfig.LIGHT_TEXT_SECONDARY,
        "accent": ThemeConfig.DARK_ACCENT if is_dark else ThemeConfig.LIGHT_ACCENT,
        "accent_2": ThemeConfig.DARK_ACCENT_2 if is_dark else ThemeConfig.LIGHT_ACCENT_2,
    }


def render_metric_card(
    title: str,
    value: str | int | float,
    icon: str,
    subtitle: Optional[str] = None,
    trend: Optional[tuple[float, Literal["up", "down"]]] = None,
    color: str = "primary"
) -> None:
    """Render a modern metric card."""
    color_map = {
        "primary": (ThemeConfig.DARK_ACCENT, ThemeConfig.SUCCESS),
        "success": (ThemeConfig.SUCCESS, ThemeConfig.SUCCESS),
        "warning": (ThemeConfig.WARNING, ThemeConfig.WARNING),
        "error": (ThemeConfig.ERROR, ThemeConfig.ERROR),
        "info": (ThemeConfig.INFO, ThemeConfig.INFO),
    }
    
    accent_color, status_color = color_map.get(color, color_map["primary"])
    
    with st.container():
        col1, col2 = st.columns([3, 1])
        with col1:
            st.metric(title, value, subtitle)
        with col2:
            if trend:
                trend_value, trend_dir = trend
                trend_symbol = "📈" if trend_dir == "up" else "📉"
                st.write(f"{trend_symbol} {trend_value}%")


def render_stat_grid(stats: dict[str, dict[str, Any]]) -> None:
    """
    Render a grid of statistics.
    
    Args:
        stats: Dict of stat_name -> {value, icon, color}
    """
    cols = st.columns(len(stats))
    for col, (name, data) in zip(cols, stats.items()):
        with col:
            render_metric_card(
                name,
                data.get("value", "N/A"),
                data.get("icon", "📊"),
                data.get("subtitle"),
                color=data.get("color", "primary")
            )


def render_alert(
    message: str,
    alert_type: Literal["info", "success", "warning", "error"] = "info",
    icon: Optional[str] = None
) -> None:
    """Render a styled alert message."""
    icons = {
        "info": "ℹ️",
        "success": "✓",
        "warning": "⚠️",
        "error": "❌",
    }
    
    icon_text = icon or icons.get(alert_type, "📌")
    
    if alert_type == "success":
        st.success(f"{icon_text} {message}")
    elif alert_type == "warning":
        st.warning(f"{icon_text} {message}")
    elif alert_type == "error":
        st.error(f"{icon_text} {message}")
    else:
        st.info(f"{icon_text} {message}")


def render_empty_state(
    title: str,
    message: str,
    icon: str = "📭",
    action_label: Optional[str] = None,
    action_callback: Optional[callable] = None
) -> None:
    """Render an empty state view."""
    st.markdown(f"""
    <div style="text-align: center; padding: 40px 20px;">
        <div style="font-size: 3rem; margin-bottom: 16px;">{icon}</div>
        <h3 style="margin: 0 0 8px 0;">{title}</h3>
        <p style="color: #94a3b8; margin: 0;">{message}</p>
    </div>
    """, unsafe_allow_html=True)
    
    if action_label and action_callback:
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button(action_label, use_container_width=True):
                action_callback()


def render_loading_spinner(message: str = "Loading...") -> None:
    """Render a loading spinner with message."""
    st.markdown(f"""
    <div style="text-align: center; padding: 20px;">
        <div style="display: inline-block;">⟳</div>
        <p>{message}</p>
    </div>
    """, unsafe_allow_html=True)


def render_code_block(code: str, language: str = "python", copyable: bool = True) -> None:
    """Render a code block with syntax highlighting."""
    st.code(code, language=language)
    if copyable:
        st.caption("💡 Tip: You can copy this code by clicking the copy button above")


def render_badge(label: str, color: str = "blue", size: Literal["sm", "md", "lg"] = "md") -> None:
    """Render an inline badge."""
    size_map = {"sm": "10px", "md": "12px", "lg": "14px"}
    color_map = {
        "blue": "#3b82f6",
        "green": "#10b981",
        "red": "#ef4444",
        "yellow": "#f59e0b",
        "purple": "#8b5cf6",
    }
    
    bg_color = color_map.get(color, color_map["blue"])
    font_size = size_map.get(size, size_map["md"])
    
    st.markdown(
        f'<span style="background-color: {bg_color}; color: white; padding: 4px 8px; border-radius: 4px; font-size: {font_size};"><strong>{label}</strong></span>',
        unsafe_allow_html=True
    )


def render_section_header(title: str, subtitle: Optional[str] = None, icon: Optional[str] = None) -> None:
    """Render a styled section header."""
    icon_text = f"{icon} " if icon else ""
    st.markdown(f"### {icon_text}{title}")
    if subtitle:
        st.markdown(f"<small>{subtitle}</small>", unsafe_allow_html=True)


def render_footer() -> None:
    """Render application footer."""
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**About**")
        st.caption("Complaint Analytics Dashboard v2.0")
        st.caption("© 2026. All rights reserved.")
    
    with col2:
        st.markdown("**Features**")
        st.caption("• Real-time Analytics")
        st.caption("• Complaint Management")
        st.caption("• Advanced Reporting")
    
    with col3:
        st.markdown("**Support**")
        st.caption("📧 Email: support@dashboard.local")
        st.caption("🔗 GitHub: github.com/adithyanks2005")


def render_toast(message: str, message_type: Literal["info", "success", "warning", "error"] = "info", duration: int = 3) -> None:
    """Render a toast notification (uses Streamlit's native methods)."""
    if message_type == "success":
        st.success(message)
    elif message_type == "warning":
        st.warning(message)
    elif message_type == "error":
        st.error(message)
    else:
        st.info(message)


# Initialize theme
init_session_state()
