"""The live contributions ribbon under the hero banner (banner/hero.html, rendered by make banner)."""
import calendar

from vt.contributions import load_contributions
from vt.svg import Svg, text_width
from vt.theme import AMBER, CREAM, DEEP, EMBER, INK, WARM

W = 1200
RIBBON_H, RIBBON_DY = 214, 470
LEFT = 64
LOCK = ('<rect x="0" y="5" width="11" height="8" rx="2"/>'
        '<path d="M2.5 5V3.5a3 3 0 0 1 6 0V5" fill="none" stroke-width="1.6"/>')


def background(svg, height):
    svg.defs.append(
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{INK}"/>'
        f'<stop offset=".5" stop-color="{DEEP}"/><stop offset="1" stop-color="{WARM}"/></linearGradient>'
        '<radialGradient id="glowA" cx="0" cy="0" r="1" gradientTransform="translate(60 0) scale(620 420)" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#FF6A28" stop-opacity=".26"/><stop offset="1" stop-color="#FF6A28" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="glowB" cx="0" cy="0" r="1" gradientTransform="translate(980 520) scale(560 300)" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#FF4D2E" stop-opacity=".16"/><stop offset="1" stop-color="#FF4D2E" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="peak" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{EMBER}"/><stop offset="1" stop-color="{AMBER}"/></linearGradient>'
        f'<clipPath id="card"><rect width="{W}" height="{height}" rx="28"/></clipPath>')
    svg.add(f'<g clip-path="url(#card)"><rect width="{W}" height="{height}" fill="url(#bg)"/>'
            f'<rect width="{W}" height="{height}" fill="url(#glowA)"/><rect width="{W}" height="{height}" fill="url(#glowB)"/>')


def private_badge(svg, x_right, y):
    """An amber pill with a lock: most contributions live in private client repositories."""
    label = "Most in private client repositories"
    width = text_width(label, "body", 13) + 52
    x = x_right - width
    svg.add(f'<rect x="{x:.1f}" y="{y}" width="{width:.1f}" height="28" rx="14" fill="{AMBER}" fill-opacity=".12" '
            f'stroke="{AMBER}" stroke-opacity=".32"/>')
    svg.add(f'<g transform="translate({x + 15:.1f} {y + 7})" fill="{AMBER}" stroke="{AMBER}">{LOCK}</g>')
    svg.text(x + 36, y + 18.5, label, "body", 600, 13, CREAM, opacity=.88)


def chart(svg, data):
    months = list(data["months"].items())[-13:]
    svg.text(LEFT, 512, f"{data['total']:,} contributions in the last 12 months", "mono", 500, 14, CREAM, opacity=.9)
    private_badge(svg, 1136, 494)
    base, top, x0, x1, gap = 626, 548, 64, 1136, 10
    bar = (x1 - x0 - gap * (len(months) - 1)) / len(months)
    peak = max(v for _, v in months)
    for i, (month, value) in enumerate(months):
        h = max(4, (base - top) * value / peak)
        x = x0 + i * (bar + gap)
        is_peak = value == peak
        fill = 'fill="url(#peak)"' if is_peak else f'fill="{CREAM}" fill-opacity=".16"'
        svg.add(f'<rect x="{x:.1f}" y="{base - h:.1f}" width="{bar:.1f}" height="{h:.1f}" rx="3" {fill}/>')
        svg.text(x + bar / 2, base - h - 8, str(value), "mono", 500, 13,
                 AMBER if is_peak else CREAM, "middle", opacity=1 if is_peak else .62)
        label = calendar.month_abbr[int(month[5:])]
        if i in (0, len(months) - 1):
            label = f"{label} ’{month[2:4]}"
        svg.text(x + bar / 2, base + 24, label, "mono", 500, 12, CREAM, "middle", opacity=.5)


def ribbon():
    data = load_contributions()
    svg = Svg(W, RIBBON_H, f"{data['total']:,} contributions in the last 12 months, most in private client repositories.")
    background(svg, RIBBON_H)
    svg.add(f'<g transform="translate(0 {-RIBBON_DY})">')
    chart(svg, data)
    svg.add('</g></g>')
    return svg
