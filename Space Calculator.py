import streamlit as st
from math import pi, sqrt
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Ellipse
import random

# Translations dictionary (EN & NL) - fully defined as proper
translations = {
    'en': {
        'language': 'Language',
        'english': 'English',
        'dutch': 'Dutch',
        'app_title': 'SafeSpace Calculator',
        'room_shape': 'Room Shape',
        'rectangle': 'Rectangle',
        'circle': 'Circle',
        'oval': 'Oval',
        'l_shape': 'L-Shape',
        'length': 'Length (m)',
        'width': 'Width (m)',
        'diameter': 'Diameter (m)',
        'major_axis': 'Major Axis (m)',
        'minor_axis': 'Minor Axis (m)',
        'leg1_length': 'Leg 1 Length (m)',
        'leg1_width': 'Leg 1 Width (m)',
        'leg2_length': 'Leg 2 Length (m)',
        'leg2_width': 'Leg 2 Width (m)',
        'usable_space': 'Usable Space %',
        'social_distance': 'Social Distance (m)',
        'windows_doors': 'Windows/Doors',
        'vent_grates': 'Vent Grates',
        'air_recirc': 'Air Recirculation',
        'calculate': 'Calculate',
        'results': 'Results',
        'total_area': 'Total Area',
        'usable_area': 'Usable Area',
        'theoretical_max': 'Theoretical Max People',
        'risk_adjusted_max': 'Risk-Adjusted Max People',
        'risk_level': 'Risk Level',
        'low': 'Low',
        'medium': 'Medium',
        'high': 'High',
        'suggestions': 'Suggestions',
        'sugg_vent': 'Improve ventilation to reduce risk.',
        'sugg_space': 'Consider rearranging space for better distancing.',
        'sugg_recirc': 'Avoid air recirculation if possible.',
        'diagram_title': 'Spacing Diagram',
        'prompt_calculate': 'Adjust parameters and click Calculate to see results.',
        'no_people': 'No people fit'
    },
    'nl': {
        'language': 'Taal',
        'english': 'Engels',
        'dutch': 'Nederlands',
        'app_title': 'VeiligeRuimte Calculator',
        'room_shape': 'Kamer Vorm',
        'rectangle': 'Rechthoek',
        'circle': 'Cirkel',
        'oval': 'Ovaal',
        'l_shape': 'L-vorm',
        'length': 'Lengte (m)',
        'width': 'Breedte (m)',
        'diameter': 'Diameter (m)',
        'major_axis': 'Grote As (m)',
        'minor_axis': 'Kleine As (m)',
        'leg1_length': 'Been 1 Lengte (m)',
        'leg1_width': 'Been 1 Breedte (m)',
        'leg2_length': 'Been 2 Lengte (m)',
        'leg2_width': 'Been 2 Breedte (m)',
        'usable_space': 'Bruikbare Ruimte %',
        'social_distance': 'Sociale Afstand (m)',
        'windows_doors': 'Ramen/Deuren',
        'vent_grates': 'Ventilatieroosters',
        'air_recirc': 'Lucht Recirculatie',
        'calculate': 'Berekenen',
        'results': 'Resultaten',
        'total_area': 'Totale Oppervlakte',
        'usable_area': 'Bruikbare Oppervlakte',
        'theoretical_max': 'Theoretisch Max Personen',
        'risk_adjusted_max': 'Risico-Aangepast Max Personen',
        'risk_level': 'Risico Niveau',
        'low': 'Laag',
        'medium': 'Middel',
        'high': 'Hoog',
        'suggestions': 'Suggesties',
        'sugg_vent': 'Verbeter ventilatie om risico te verminderen.',
        'sugg_space': 'Overweeg ruimte herschikken voor betere afstand.',
        'sugg_recirc': 'Vermijd lucht recirculatie indien mogelijk.',
        'diagram_title': 'Afstands Diagram',
        'prompt_calculate': 'Pas parameters aan en klik Berekenen om resultaten te zien.',
        'no_people': 'Geen mensen passen'
    }
}

# --- App Initialization ---
st.set_page_config(page_title="SafeSpace Calculator", layout="wide")

# Language selection in sidebar
lang = st.sidebar.selectbox(
    label="🌐 " + translations['en']['language'],
    options=[translations['en']['english'], translations['en']['dutch']],
    index=0
)
lang_key = 'en' if lang == translations['en']['english'] else 'nl'
trans = translations[lang_key]
st.title(f"🔒 {trans['app_title']}")

# --- Input Panel ---
st.sidebar.markdown("## 🔧 " + trans['app_title'] + " Settings")
shape = st.sidebar.selectbox(
    label=trans['room_shape'],
    options=[trans['rectangle'], trans['circle'], trans['oval'], trans['l_shape']],
    help="Choose the geometric shape that best represents your room."
)

# Dimension inputs
with st.sidebar.expander(trans['room_shape'] + " ✏️", expanded=True):
    dims = {}
    if shape == trans['rectangle']:
        dims['length'] = st.number_input(trans['length'], min_value=0.1, value=10.0, format="%.2f", key="rect_length")
        dims['width'] = st.number_input(trans['width'], min_value=0.1, value=5.0, format="%.2f", key="rect_width")
    elif shape == trans['circle']:
        dims['diameter'] = st.number_input(trans['diameter'], min_value=0.1, value=10.0, format="%.2f", key="circ_diameter")
    elif shape == trans['oval']:
        dims['major_axis'] = st.number_input (trans['major_axis'], min_value=0.1, value=10.0, format="%.2f", key="oval_major")
        dims['minor_axis'] = st.number_input(trans['minor_axis'], min_value=0.1, value=5.0, format="%.2f", key="oval_minor")
    else:  # L-shape
        st.markdown("**Note:** Input dimensions for each leg without overlapping area.")
        cols = st.columns(2)
        with cols[0]:
            dims['l1_len'] = st.number_input(trans['leg1_length'], min_value=0.1, value=10.0, format="%.2f", key="l1_length")
            dims['l1_wid'] = st.number_input(trans['leg1_width'], min_value=0.1, value=3.0, format="%.2f", key="l1_width")
        with cols[1]:
            dims['l2_len'] = st.number_input(trans['leg2_length'], min_value=0.1, value=5.0, format="%.2f", key="l2_length")
            dims['l2_wid'] = st.number_input(trans['leg2_width'], min_value=0.1, value=4.0, format="%.2f", key="l2_width")

# Environmental factors
st.sidebar.markdown("---")
usable_percent = st.sidebar.slider(trans['usable_space'], min_value=0, max_value=100, value=75, help="Percentage of floor area that can be used for spacing.", key="usable_percent")
social_distance = st.sidebar.slider(trans['social_distance'], min_value=0.5, max_value=3.0, value=1.5, step=0.1, help="Required distance between people.", key="social_distance")
windows_doors = st.sidebar.slider(trans['windows_doors'], min_value=0, max_value=10, value=0, help="Count of operable windows/doors.", key="windows_doors")
vent_grates = st.sidebar.slider(trans['vent_grates'], min_value=0, max_value=10, value=0, help="Count of clean ventilation grates.", key="vent_grates")
air_recirc = st.sidebar.checkbox(trans['air_recirc'], value=False, help="Is air being recirculated internally?", key="air_recirc")
st.sidebar.markdown("---")

if st.sidebar.button("▶️ " + trans.get('calculate', 'Calculate'), key="calculate_btn"):
    # --- Calculations ---
    def calc_area(shape, d):
        if shape == trans['rectangle']:
            return d['length'] * d['width']
        if shape == trans['circle']:
            r = d['diameter'] / 2
            return pi * r ** 2
        if shape == trans['oval']:
            return pi * (d['major_axis']/2) * (d['minor_axis']/2)
        # L-shape: sum of two rectangles, assuming no overlap
        return d['l1_len'] * d['l1_wid'] + d['l2_len'] * d['l2_wid']

    def get_positions_and_full_theoretical(shape, d, social_d):
        positions = []
        spacing = social_d
        r_person = social_d / 2
        if shape == trans['rectangle']:
            l = d['length']
            w = d['width']
            nx = math.floor(l / spacing)
            ny = math.floor(w / spacing)
            for i in range(nx):
                for j in range(ny):
                    positions.append(((i + 0.5) * spacing, (j + 0.5) * spacing))
            return positions, len(positions)
        elif shape == trans['circle']:
            dia = d['diameter']
            radius = dia / 2
            center = (radius, radius)
            nx = math.floor(dia / spacing) + 1
            ny = math.floor(dia / spacing) + 1
            for i in range(nx):
                for j in range(ny):
                    pos = ((i + 0.5) * spacing, (j + 0.5) * spacing)
                    dist = math.hypot(pos[0] - center[0], pos[1] - center[1])
                    if dist <= radius - r_person:
                        positions.append(pos)
            return positions, len(positions)
        elif shape == trans['oval']:
            maj = d['major_axis']
            minn = d['minor_axis']
            h = maj / 2
            k = minn / 2
            center = (h, k)
            nx = math.floor(maj / spacing) + 1
            ny = math.floor(minn / spacing) + 1
            for i in range(nx):
                for j in range(ny):
                    pos = ((i + 0.5) * spacing, (j + 0.5) * spacing)
                    dx = pos[0] - center[0]
                    dy = pos[1] - center[1]
                    if (dx / h)**2 + (dy / k)**2 <= 1 - (r_person / min(h, k))**2:  # approximate margin
                        positions.append(pos)
            return positions, len(positions)
        else:  # L-shape
            l1_len = d['l1_len']
            l1_wid = d['l1_wid']
            l2_len = d['l2_len']
            l2_wid = d['l2_wid']
            # rect1: (0,0) to (l1_len, l1_wid)
            nx1 = math.floor(l1_len / spacing)
            ny1 = math.floor(l1_wid / spacing)
            for i in range(nx1):
                for j in range(ny1):
                    positions.append(((i + 0.5) * spacing, (j + 0.5) * spacing))
            # rect2: (0, l1_wid) to (l2_wid, l1_wid + l2_len)
            nx2 = math.floor(l2_wid / spacing)
            ny2 = math.floor(l2_len / spacing)
            for i in range(nx2):
                for j in range(ny2):
                    positions.append(((i + 0.5) * spacing, l1_wid + (j + 0.5) * spacing))
            return positions, len(positions)

    total_area = calc_area(shape, dims)
    positions, full_theoretical = get_positions_and_full_theoretical(shape, dims, social_distance)
    theoretical = math.floor(full_theoretical * usable_percent / 100)

    vent_score = min((windows_doors + vent_grates) / 20, 1)
    recirc_pen = 0.2 if air_recirc else 0
    risk_pct = (1 - vent_score) * 50 + recirc_pen * 50
    adjusted_max = math.floor(theoretical * (1 - risk_pct / 100 * 0.3))

    # Risk level label
    if risk_pct < 33:
        level = trans['low']
        color = 'green'
    elif risk_pct < 66:
        level = trans['medium']
        color = 'yellow'
    else:
        level = trans['high']
        color = 'red'

    # --- Results Display ---
    st.header(trans['app_title'] + " - " + trans['results'])
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(label=trans['total_area'], value=f"{total_area:.1f} m²")
        st.metric(label=trans['usable_area'], value=f"{ (total_area * usable_percent / 100):.1f} m² ({usable_percent}%)")
    with c2:
        st.metric(label=trans['theoretical_max'], value=theoretical)
        st.metric(label=trans['risk_adjusted_max'], value=adjusted_max)
    with c3:
        st.metric(label=trans['risk_level'], value=f"{risk_pct:.1f}% ({level})")

    # Suggestions
    with st.expander(trans['suggestions']):
        st.write(trans['sugg_vent'])
        st.write(trans['sugg_space'])
        if air_recirc:
            st.write(trans['sugg_recirc'])

    # Diagram
    st.subheader(trans['diagram_title'])
    fig, ax = plt.subplots()
    ax.set_aspect('equal')
    # Draw outline and dimensions
    if shape == trans['rectangle']:
        l = dims['length']
        w = dims['width']
        ax.add_patch(Rectangle((0, 0), l, w, fill=False, edgecolor='black'))
        ax.annotate(f"{l:.1f} m", xy=(0, -0.5), xytext=(l, -0.5), arrowprops=dict(arrowstyle='<->', shrinkA=0, shrinkB=0))
        ax.annotate(f"{w:.1f} m", xy=(-0.5, 0), xytext=(-0.5, w), arrowprops=dict(arrowstyle='<->', shrinkA=0, shrinkB=0), rotation=90)
        max_x = l
        max_y = w
    elif shape == trans['circle']:
        dia = dims['diameter']
        r = dia / 2
        center = (r, r)
        ax.add_patch(Circle(center, r, fill=False, edgecolor='black'))
        ax.annotate(f"{dia:.1f} m", xy=(0, r), xytext=(dia, r), arrowprops=dict(arrowstyle='<->', shrinkA=0, shrinkB=0))
        max_x = dia
        max_y = dia
    elif shape == trans['oval']:
        maj = dims['major_axis']
        minn = dims['minor_axis']
        center = (maj / 2, minn / 2)
        ax.add_patch(Ellipse(center, maj, minn, fill=False, edgecolor='black'))
        ax.annotate(f"{maj:.1f} m", xy=(0, minn / 2), xytext=(maj, minn / 2), arrowprops=dict(arrowstyle='<->', shrinkA=0, shrinkB=0))
        ax.annotate(f"{minn:.1f} m", xy=(maj / 2, 0), xytext=(maj / 2, minn), arrowprops=dict(arrowstyle='<->', shrinkA=0, shrinkB=0), rotation=90)
        max_x = maj
        max_y = minn
    else:  # L-shape
        l1_len = dims['l1_len']
        l1_wid = dims['l1_wid']
        l2_len = dims['l2_len']
        l2_wid = dims['l2_wid']
        ax.add_patch(Rectangle((0, 0), l1_len, l1_wid, fill=False, edgecolor='black'))
        ax.add_patch(Rectangle((0, l1_wid), l2_wid, l2_len, fill=False, edgecolor='black'))
        # Dimensions for leg1
        ax.annotate(f"{l1_len:.1f} m", xy=(0, -0.5), xytext=(l1_len, -0.5), arrowprops=dict(arrowstyle='<->', shrinkA=0, shrinkB=0))
        ax.annotate(f"{l1_wid:.1f} m", xy=(-0.5, 0), xytext=(-0.5, l1_wid), arrowprops=dict(arrowstyle='<->', shrinkA=0, shrinkB=0), rotation=90)
        # Dimensions for leg2
        ax.annotate(f"{l2_wid:.1f} m", xy=(0, l1_wid + l2_len + 0.5), xytext=(l2_wid, l1_wid + l2_len + 0.5), arrowprops=dict(arrowstyle='<->', shrinkA=0, shrinkB=0))
        ax.annotate(f"{l2_len:.1f} m", xy=(l2_wid + 0.5, l1_wid), xytext=(l2_wid + 0.5, l1_wid + l2_len), arrowprops=dict(arrowstyle='<->', shrinkA=0, shrinkB=0), rotation=90)
        max_x = max(l1_len, l2_wid)
        max_y = l1_wid + l2_len

    # Draw people
    n_people = min(adjusted_max, len(positions))
    if n_people > 0:
        random.shuffle(positions)
        for pos in positions[:n_people]:
            ax.add_patch(plt.Circle(pos, social_distance / 2, color=color, alpha=0.5))
    else:
        ax.text(max_x / 2, max_y / 2, trans.get('no_people', 'No people fit'), horizontalalignment='center', verticalalignment='center')
    ax.set_xlim(-1, max_x + 1)
    ax.set_ylim(-1, max_y + 1)
    ax.axis('off')
    st.pyplot(fig)
else:
    st.info("📝 " + trans.get('prompt_calculate', 'Adjust parameters and click Calculate to see results.'))