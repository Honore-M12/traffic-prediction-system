
import plotly.io as pio
import pandas as pd
import streamlit as st
import base64
from pathlib import Path


# =========================================================
# THEME PLOTLY GLOBAL - SMART TRAFFIC
# =========================================================

pio.templates["smart_traffic"] = pio.templates["plotly_white"]

pio.templates["smart_traffic"].layout.update(
    font=dict(
        family="Arial",
        size=12,
        color="#263A50"
    ),
    title=dict(
        font=dict(
            family="Arial",
            size=15,
            color="#173B55"
        )
    ),
    xaxis=dict(
        tickfont=dict(
            family="Arial",
            size=11,
            color="#526579"
        ),
        title=dict(
            font=dict(
                family="Arial",
                size=12,
                color="#263A50"
            )
        ),
        linecolor="#CBD5DF",
        gridcolor="#E8EDF2"
    ),
    yaxis=dict(
        tickfont=dict(
            family="Arial",
            size=11,
            color="#526579"
        ),
        title=dict(
            font=dict(
                family="Arial",
                size=12,
                color="#263A50"
            )
        ),
        linecolor="#CBD5DF",
        gridcolor="#E8EDF2"
    ),
    legend=dict(
        font=dict(
            family="Arial",
            size=11,
            color="#263A50"
        )
    ),
    hoverlabel=dict(
        bgcolor="white",
        font=dict(
            family="Arial",
            size=12,
            color="#263A50"
        )
    )
)

pio.templates.default = "smart_traffic"


# =========================================================
# CONFIGURATION DU LOGO
# =========================================================

DOSSIER_STYLE = Path(__file__).resolve().parent
LOGO_PATH = DOSSIER_STYLE / "assets" / "feu-de-circulation.png"


def charger_logo():
    if LOGO_PATH.exists():
        with open(LOGO_PATH, "rb") as fichier:
            image_base64 = base64.b64encode(
                fichier.read()
            ).decode("utf-8")

        return f"data:image/png;base64,{image_base64}"

    return None


LOGO_BASE64 = charger_logo()


# =========================================================
# STYLE CSS COMMUN
# =========================================================

CSS = """
<style>

/* =====================================================
   GENERAL
===================================================== */

:root {
    --text-color: #24364B !important;
    --secondary-text-color: #526579 !important;
}

.stApp {
    background: #F4F7FA !important;
    color: #24364B !important;
    font-family: Arial, sans-serif;
    opacity: 1 !important;
}

.block-container {
    max-width: 1600px;
    padding: 1.1rem 2rem 2.5rem 2rem !important;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

[data-testid="stToolbar"],
[data-testid="stDecoration"] {
    display: none !important;
}

#MainMenu,
footer {
    visibility: hidden;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    color: #24364B !important;
    opacity: 1 !important;
}


/* =====================================================
   SIDEBAR
===================================================== */

[data-testid="stSidebar"] {
    background: #102A43 !important;
    border-right: 1px solid #25435D;
}

[data-testid="stSidebar"] > div:first-child {
    padding: 0.6rem 0.65rem 1rem 0.65rem !important;
}

[data-testid="stSidebar"] [data-testid="stSidebarHeader"] {
    height: 0 !important;
    min-height: 0 !important;
    padding: 0 !important;
}

[data-testid="stSidebarNav"] {
    display: none !important;
}


/* =====================================================
   IDENTITE VISUELLE
===================================================== */

.brand-container {
    padding: 15px 8px 20px 8px;
    border-bottom: 1px solid rgba(255,255,255,0.14);
    margin-bottom: 20px;
}

.brand-row {
    display: flex;
    align-items: center;
    gap: 11px;
}

.brand-logo-img {
    width: 38px;
    height: 38px;
    object-fit: contain;
    display: block;
    flex-shrink: 0;
}

.brand-fallback {
    width: 38px;
    height: 38px;
    border-radius: 9px;
    background: linear-gradient(135deg, #35B9B0, #287A9E);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 19px;
    font-weight: 800;
    flex-shrink: 0;
}

.brand-name {
    color: white;
    font-size: 18px;
    font-weight: 700;
    letter-spacing: 0.1px;
}

.brand-subtitle {
    color: #C2D3E0;
    font-size: 10px;
    margin-left: 49px;
    margin-top: -3px;
}


/* =====================================================
   NAVIGATION
===================================================== */

.nav-heading {
    color: #B2C5D6;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 1.2px;
    margin: 18px 8px 12px 8px;
}

.sidebar-active {
    background: #254765;
    border-left: 3px solid #36B9B0;
    border-radius: 7px;
    padding: 11px 10px;
    margin: 4px 0;
    color: white !important;
    font-size: 12px;
    font-weight: 650;
    opacity: 1 !important;
}

[data-testid="stSidebar"] [data-testid="stPageLink"] {
    border-radius: 7px;
    margin: 4px 0;
    padding: 3px 9px;
    transition: background 0.2s ease;
}

[data-testid="stSidebar"] [data-testid="stPageLink"]:hover {
    background: rgba(255,255,255,0.10);
}

[data-testid="stSidebar"] [data-testid="stPageLink"] p {
    color: #E4EDF5 !important;
    font-size: 12px;
    opacity: 1 !important;
}

[data-testid="stSidebar"] [data-testid="stPageLink"] svg {
    color: #80BFC8 !important;
    opacity: 1 !important;
}


/* =====================================================
   PIED DE SIDEBAR
===================================================== */

.sidebar-footer {
    border-top: 1px solid rgba(255,255,255,0.14);
    padding: 15px 8px;
    margin-top: 28px;
    color: #C2D3E0;
    font-size: 10px;
    line-height: 1.8;
}


/* =====================================================
   BANNIERE PRINCIPALE
===================================================== */

.hero {
    position: relative;
    overflow: hidden;
    min-height: 135px;
    border-radius: 11px;
    margin: 0 0 24px 0;
    padding: 25px 30px;
    background: linear-gradient(
        110deg,
        #102A43 0%,
        #174A68 65%,
        #246B80 100%
    );
    box-shadow: 0 4px 14px rgba(16,42,67,0.10);
}

.hero:before {
    content: "";
    position: absolute;
    right: -30px;
    top: -90px;
    width: 450px;
    height: 300px;
    background: radial-gradient(
        ellipse,
        rgba(115,190,207,0.22),
        transparent 70%
    );
}

.hero:after {
    content: "";
    position: absolute;
    right: 0;
    bottom: 0;
    width: 45%;
    height: 65px;
    opacity: 0.22;
    background:
        linear-gradient(
            155deg,
            transparent 48%,
            #9CCAD5 49%,
            #9CCAD5 50%,
            transparent 51%
        ),
        linear-gradient(
            165deg,
            transparent 58%,
            #9CCAD5 59%,
            #9CCAD5 60%,
            transparent 61%
        );
}

.hero-content {
    position: relative;
    z-index: 2;
}

.hero-eyebrow {
    color: #80D3D1;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 10px;
}

.hero-title {
    color: white;
    font-size: 27px;
    font-weight: 700;
    margin: 0 0 8px 0;
}

.hero-description {
    color: #E5F0F6;
    font-size: 12px;
    margin: 0;
}


/* =====================================================
   TITRES DE SECTION
===================================================== */

.section-title {
    color: #20364D;
    font-size: 16px;
    font-weight: 700;
    margin-top: 23px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #526579;
    font-size: 11px;
    margin-bottom: 14px;
}


/* =====================================================
   FILTRES
===================================================== */

.stMultiSelect label,
.stSelectbox label,
.stDateInput label,
.stTimeInput label,
.stNumberInput label,
.stSlider label,
.stRadio label,
.stCheckbox label,
.stTextInput label,
.stTextArea label {
    color: #344B63 !important;
    font-size: 11px;
    font-weight: 600;
    opacity: 1 !important;
}

[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] *,
[data-testid="stWidgetLabel"] p {
    color: #344B63 !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

[data-testid="stMultiSelect"] [data-baseweb="tag"] {
    background-color: #DCEDEA !important;
    color: #176F6B !important;
}

[data-baseweb="input"],
[data-baseweb="select"] > div {
    border-radius: 7px !important;
}

[data-baseweb="input"] input,
[data-baseweb="select"] *,
[data-baseweb="textarea"] textarea {
    opacity: 1 !important;
}


/* =====================================================
   CARTES KPI
===================================================== */

.kpi-card {
    background: #FFFFFF;
    border: 1px solid #E3EAF0;
    border-radius: 10px;
    padding: 15px 16px;
    min-height: 110px;
    box-shadow: 0 3px 10px rgba(29,55,80,0.035);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(29,55,80,0.08);
}

.kpi-header {
    display: flex;
    align-items: center;
    gap: 9px;
    margin-bottom: 11px;
}

.kpi-icon {
    width: 25px;
    height: 25px;
    border-radius: 7px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 11px;
    font-weight: 700;
}

.teal {
    background: #DDF3F1;
    color: #168E88;
}

.blue {
    background: #E3EDFC;
    color: #3978C7;
}

.purple {
    background: #F0E8FA;
    color: #9465C2;
}

.vert {
    background: #DFF3E8;
    color: #2E9E6B;
}

.orange {
    background: #FCEFD9;
    color: #D98A1F;
}

.rouge {
    background: #FBE3E2;
    color: #D9534F;
}


/* Bouton de téléchargement */

[data-testid="stDownloadButton"] button {
    background: #20A99F !important;
    color: white !important;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    opacity: 1 !important;
}

[data-testid="stDownloadButton"] button:hover {
    background: #168E88 !important;
    color: white !important;
}

.kpi-label {
    color: #526579;
    font-size: 10px;
    font-weight: 600;
    opacity: 1;
}

.kpi-value {
    color: #172D46;
    font-size: 24px;
    font-weight: 750;
    line-height: 1.3;
    opacity: 1;
}

.kpi-foot {
    color: #66788A;
    font-size: 9px;
    margin-top: 6px;
    opacity: 1;
}


/* =====================================================
   GRAPHIQUES
===================================================== */

[data-testid="stPlotlyChart"] {
    background: white;
    border: 1px solid #E5EAF0;
    border-radius: 10px;
    padding: 5px;
    box-shadow: 0 3px 10px rgba(29,55,80,0.035);
}

/* Texte internes des graphiques Plotly */
[data-testid="stPlotlyChart"] .xtick text,
[data-testid="stPlotlyChart"] .ytick text,
[data-testid="stPlotlyChart"] .g-xtitle text,
[data-testid="stPlotlyChart"] .g-ytitle text,
[data-testid="stPlotlyChart"] .legend text,
[data-testid="stPlotlyChart"] .gtitle {
    fill: #263A50 !important;
    color: #263A50 !important;
    opacity: 1 !important;
}


/* =====================================================
   TABLEAUX
===================================================== */

[data-testid="stDataFrame"] {
    background: white;
    border: 1px solid #E4EAF0;
    border-radius: 9px;
    overflow: hidden;
}


/* =====================================================
   MESSAGES ET INDICATEURS
===================================================== */

[data-testid="stAlert"] {
    border-radius: 9px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] *,
[data-testid="stMetricDelta"] {
    color: #20364D !important;
    opacity: 1 !important;
}


/* =====================================================
   FOOTER
===================================================== */

.dashboard-footer {
    border-top: 1px solid #E0E7EE;
    padding-top: 14px;
    margin-top: 30px;
    text-align: center;
    color: #66788A;
    font-size: 9px;
    letter-spacing: 0.4px;
    opacity: 1;
}


/* =====================================================
   CORRECTION GLOBALE DE LA LISIBILITE
===================================================== */

/* Texte général */
[data-testid="stMain"] p,
[data-testid="stMain"] li,
[data-testid="stMain"] label,
[data-testid="stMain"] small,
[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4,
[data-testid="stMain"] h5,
[data-testid="stMain"] h6,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #263A50 !important;
    opacity: 1 !important;
}

/* Conserver les couleurs de la bannière */
.hero .hero-eyebrow {
    color: #80D3D1 !important;
}

.hero .hero-title {
    color: #FFFFFF !important;
}

.hero .hero-description {
    color: #E5F0F6 !important;
}

/* Conserver les couleurs des cartes KPI */
.kpi-label {
    color: #526579 !important;
}

.kpi-value {
    color: #172D46 !important;
}

.kpi-foot {
    color: #66788A !important;
}

/* Libellés des champs */
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] *,
[data-testid="stWidgetLabel"] p,
.stSelectbox label,
.stMultiSelect label,
.stDateInput label,
.stTimeInput label,
.stNumberInput label,
.stSlider label,
.stRadio label,
.stCheckbox label,
.stTextInput label,
.stTextArea label {
    color: #344B63 !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

/* Texte secondaire et légendes */
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] *,
.stCaption,
.stCaption * {
    color: #526579 !important;
    opacity: 1 !important;
}

/* Expandeurs */
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary *,
[data-testid="stExpander"] [data-testid="stMarkdownContainer"] * {
    color: #263A50 !important;
    opacity: 1 !important;
}

/* Boutons */
[data-testid="stMain"] button,
[data-testid="stMain"] button * {
    opacity: 1 !important;
}

/* Boutons de formulaire */
[data-testid="stFormSubmitButton"] button {
    background: #173B55 !important;
    border: 1px solid #173B55 !important;
    opacity: 1 !important;
}

[data-testid="stFormSubmitButton"] button,
[data-testid="stFormSubmitButton"] button * {
    color: #FFFFFF !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

[data-testid="stFormSubmitButton"] button:hover {
    background: #168E88 !important;
    border-color: #168E88 !important;
}

/* Alertes */
[data-testid="stAlert"],
[data-testid="stAlert"] * {
    opacity: 1 !important;
}

/* Conservation du contraste de la sidebar */
[data-testid="stSidebar"] [data-testid="stPageLink"] p {
    color: #E4EDF5 !important;
    opacity: 1 !important;
}

[data-testid="stSidebar"] .brand-name,
[data-testid="stSidebar"] .sidebar-active {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

[data-testid="stSidebar"] .brand-subtitle,
[data-testid="stSidebar"] .nav-heading,
[data-testid="stSidebar"] .sidebar-footer {
    opacity: 1 !important;
}

</style>
"""


# =========================================================
# APPLICATION DU STYLE
# =========================================================

def appliquer_style():
    """Injecte le CSS commun dans la page."""
    st.markdown(CSS, unsafe_allow_html=True)


# =========================================================
# MENU LATÉRAL COMMUN
# =========================================================

PAGES = [
    ("app.py", "Tableau de bord", ":material/dashboard:"),
    ("pages/2_Exploration.py", "Exploration", ":material/query_stats:"),
    ("pages/3_Comparaison_modeles.py", "Comparaison des modèles", ":material/leaderboard:"),
    ("pages/4_Meilleur_modele.py", "Meilleur modèle", ":material/analytics:"),
    ("pages/5_Regulation_feux.py", "Régulation des feux", ":material/traffic:"),
    ("pages/6_Prediction.py", "Prédiction", ":material/online_prediction:"),
]


def afficher_menu(page_active):
    """Affiche le menu latéral commun."""

    with st.sidebar:

        if LOGO_BASE64:
            logo_html = (
                '<img class="brand-logo-img" '
                f'src="{LOGO_BASE64}" '
                'alt="Smart Traffic">'
            )
        else:
            logo_html = '<div class="brand-fallback">S</div>'

        brand_html = (
            '<div class="brand-container">'
            '<div class="brand-row">'
            f'{logo_html}'
            '<div class="brand-name">Smart Traffic</div>'
            '</div>'
            '<div class="brand-subtitle">'
            'Supervision du trafic routier'
            '</div>'
            '</div>'
        )

        st.markdown(
            brand_html,
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="nav-heading">NAVIGATION</div>',
            unsafe_allow_html=True
        )

        for fichier, nom, icone in PAGES:

            if nom == page_active:
                st.markdown(
                    f'<div class="sidebar-active">▦ &nbsp; {nom}</div>',
                    unsafe_allow_html=True
                )
            else:
                st.page_link(
                    fichier,
                    label=nom,
                    icon=icone
                )


# =========================================================
# BANNIERE
# =========================================================

def afficher_banniere(
    titre,
    description,
    surtitre="SUPERVISION ROUTIÈRE"
):
    """Affiche la bannière principale."""

    html = (
        '<div class="hero">'
        '<div class="hero-content">'
        f'<div class="hero-eyebrow">{surtitre}</div>'
        f'<div class="hero-title">{titre}</div>'
        f'<div class="hero-description">{description}</div>'
        '</div>'
        '</div>'
    )

    st.markdown(
        html,
        unsafe_allow_html=True
    )


# =========================================================
# TITRES DE SECTION
# =========================================================

def titre_section(titre, sous_titre=None):
    """Affiche un titre de section."""

    st.markdown(
        f'<div class="section-title">{titre}</div>',
        unsafe_allow_html=True
    )

    if sous_titre:
        st.markdown(
            f'<div class="section-subtitle">{sous_titre}</div>',
            unsafe_allow_html=True
        )


# =========================================================
# CARTES KPI
# =========================================================

def carte_kpi(
    label,
    valeur,
    pied,
    icone="▦",
    couleur="teal"
):
    """Affiche une carte KPI."""

    html = (
        '<div class="kpi-card">'
        '<div class="kpi-header">'
        f'<div class="kpi-icon {couleur}">{icone}</div>'
        f'<div class="kpi-label">{label}</div>'
        '</div>'
        f'<div class="kpi-value">{valeur}</div>'
        f'<div class="kpi-foot">{pied}</div>'
        '</div>'
    )

    st.markdown(
        html,
        unsafe_allow_html=True
    )


# =========================================================
# STYLISATION DES GRAPHIQUES PLOTLY
# =========================================================

def styliser_graphique(
    fig,
    titre,
    titre_y,
    hauteur=320
):
    """
    Applique le style commun aux graphiques Plotly.
    """

    fig.update_layout(
        template="smart_traffic",
        title=dict(
            text=titre,
            font=dict(
                size=13,
                color="#263A50"
            ),
            x=0.02
        ),
        height=hauteur,
        margin=dict(
            l=30,
            r=20,
            t=50,
            b=40
        ),
        font=dict(
            family="Arial",
            size=12,
            color="#263A50"
        ),
        xaxis_title="",
        yaxis_title=titre_y,
        showlegend=False,
        plot_bgcolor="white",
        paper_bgcolor="white",
        hoverlabel=dict(
            bgcolor="white",
            font_size=12,
            font_family="Arial"
        )
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor="#CBD5DF",
        tickfont=dict(
            family="Arial",
            size=11,
            color="#526579"
        ),
        title_font=dict(
            family="Arial",
            size=12,
            color="#263A50"
        )
    )

    fig.update_yaxes(
        gridcolor="#E8EDF2",
        linecolor="#CBD5DF",
        zeroline=False,
        tickfont=dict(
            family="Arial",
            size=11,
            color="#526579"
        ),
        title_font=dict(
            family="Arial",
            size=12,
            color="#263A50"
        )
    )

    fig.update_annotations(
        font=dict(
            family="Arial",
            size=11,
            color="#263A50"
        )
    )

    return fig


# =========================================================
# TABLEAUX CENTRÉS
# =========================================================

def afficher_tableau_centre(data, **kwargs):
    """
    Affiche un tableau Streamlit avec les colonnes centrées.
    """

    configuration = {}

    for colonne in data.columns:

        if pd.api.types.is_bool_dtype(data[colonne]):
            configuration[colonne] = (
                st.column_config.CheckboxColumn(
                    str(colonne),
                    alignment="center"
                )
            )

        elif pd.api.types.is_numeric_dtype(data[colonne]):
            configuration[colonne] = (
                st.column_config.NumberColumn(
                    str(colonne),
                    alignment="center"
                )
            )

        elif pd.api.types.is_datetime64_any_dtype(data[colonne]):
            configuration[colonne] = (
                st.column_config.DatetimeColumn(
                    str(colonne),
                    alignment="center"
                )
            )

        else:
            configuration[colonne] = (
                st.column_config.TextColumn(
                    str(colonne),
                    alignment="center"
                )
            )

    # Récupérer une configuration personnalisée si elle existe
    configuration_personnalisee = kwargs.pop(
        "column_config",
        {}
    )

    configuration.update(
        configuration_personnalisee
    )

    st.dataframe(
        data,
        column_config=configuration,
        **kwargs
    )


# =========================================================
# CORRECTION DES COULEURS DES GRAPHIQUES PLOTLY
# =========================================================

def appliquer_style_plotly(fig):
    """Force des couleurs lisibles sur tous les textes Plotly."""

    fig.update_layout(
        template="plotly_white",
        font=dict(
            family="Arial",
            size=12,
            color="#263A50"
        ),
        title_font=dict(
            family="Arial",
            size=15,
            color="#173B55"
        ),
        legend=dict(
            font=dict(
                family="Arial",
                size=11,
                color="#263A50"
            )
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font=dict(
                family="Arial",
                size=12,
                color="#263A50"
            )
        ),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF"
    )

    fig.update_xaxes(
        tickfont=dict(
            family="Arial",
            size=11,
            color="#526579"
        ),
        title_font=dict(
            family="Arial",
            size=12,
            color="#263A50"
        ),
        linecolor="#CBD5DF",
        gridcolor="#E8EDF2"
    )

    fig.update_yaxes(
        tickfont=dict(
            family="Arial",
            size=11,
            color="#526579"
        ),
        title_font=dict(
            family="Arial",
            size=12,
            color="#263A50"
        ),
        linecolor="#CBD5DF",
        gridcolor="#E8EDF2"
    )

    fig.update_annotations(
        font=dict(
            family="Arial",
            size=11,
            color="#263A50"
        )
    )

    return fig
