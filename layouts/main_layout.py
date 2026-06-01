from dash import dcc, html

_BG_PAGE   = "#0f0f1a"
_BG_PANEL  = "#161625"
_BORDER    = "1px solid rgba(100,100,180,0.3)"
_TEXT_MAIN = "#ccccdd"
_TEXT_DIM  = "#7788aa"
_ACCENT    = "#4d9fff"

_BTN_ADD = {
    "background": "#1a4a7a", "color": "#aaddff",
    "border": "1px solid #2266aa", "borderRadius": "6px",
    "padding": "8px 14px", "cursor": "pointer",
    "fontSize": "13px", "width": "100%", "marginTop": "6px",
}
_BTN_RESET = {
    "background": "#3a1a1a", "color": "#ff9999",
    "border": "1px solid #662222", "borderRadius": "6px",
    "padding": "8px 14px", "cursor": "pointer",
    "fontSize": "13px", "width": "100%", "marginTop": "4px",
}
_INPUT = {
    "background": "#1c1c2e", "color": _TEXT_MAIN,
    "border": _BORDER, "borderRadius": "6px",
    "padding": "7px 10px", "width": "100%",
    "fontSize": "13px", "boxSizing": "border-box",
}


def _input_group(label: str, id_: str, value, placeholder: str = "") -> html.Div:
    return html.Div([
        html.Label(label, style={
            "color": _TEXT_DIM, "fontSize": "12px",
            "fontWeight": "500", "marginBottom": "4px", "display": "block",
        }),
        dcc.Input(id=id_, type="number", value=value,
                  placeholder=placeholder, style=_INPUT, debounce=False),
    ])


def create_layout() -> html.Div:
    sidebar = html.Div(style={
        "width": "260px", "minWidth": "260px",
        "background": _BG_PANEL, "border": _BORDER,
        "borderRadius": "10px", "padding": "20px 16px",
        "display": "flex", "flexDirection": "column", "gap": "14px",
    }, children=[

        html.Div([
            html.Span("⚡", style={"fontSize": "20px"}),
            html.H2("Controls", style={
                "color": _ACCENT, "fontSize": "15px",
                "fontWeight": "600", "margin": "0",
            }),
        ], style={"display": "flex", "alignItems": "center", "gap": "8px"}),

        html.Hr(style={"border": "none", "borderTop": _BORDER, "margin": "0"}),

        _input_group("Posizione X (m)", "input-x", 0.0, "es. 1.0"),
        _input_group("Posizione Y (m)", "input-y", 0.0, "es. 0.5"),
        _input_group("Carica q (µC)",   "input-q", 1.0, "pos.=rossa  neg.=blu"),

        html.Button("+ Add a charge",
                    id="btn-add", n_clicks=0, style=_BTN_ADD),

        html.Hr(style={"border": "none", "borderTop": _BORDER, "margin": "0"}),

        html.Div([
            html.Label("Grid resolution", style={
                "color": _TEXT_DIM, "fontSize": "12px",
                "fontWeight": "500", "marginBottom": "4px", "display": "block",
            }),
            dcc.Slider(
                id="slider-resolution",
                min=10, max=40, step=5, value=22,
                marks={10: "10", 20: "20", 30: "30", 40: "40"},
                tooltip={"placement": "bottom", "always_visible": True},
            ),
        ]),

        html.Hr(style={"border": "none", "borderTop": _BORDER, "margin": "0"}),

        html.Div([
            html.Label("Charges in the system", style={
                "color": _TEXT_DIM, "fontSize": "12px",
                "fontWeight": "500", "marginBottom": "6px", "display": "block",
            }),
            html.Pre(id="charge-list", style={
                "fontSize": "12px", "color": _TEXT_MAIN,
                "lineHeight": "1.8", "margin": "0", "whiteSpace": "pre-wrap",
            }),
        ]),

        html.Button("Clear",
                    id="btn-reset", n_clicks=0, style=_BTN_RESET),

        html.Div(id="status-msg", style={
            "fontSize": "12px", "color": "#ff9999",
            "minHeight": "16px", "textAlign": "center",
        }),
    ])

    graph_panel = html.Div(style={"flex": "1", "minWidth": "0"}, children=[
        dcc.Graph(
            id="field-graph",
            style={"height": "100%"},
            config={
                "scrollZoom": True,
                "displayModeBar": True,
                "modeBarButtonsToRemove": ["select2d", "lasso2d"],
            },
        ),
    ])

    return html.Div(style={
        "fontFamily": "Inter, 'Segoe UI', sans-serif",
        "background": _BG_PAGE, "minHeight": "100vh",
        "display": "flex", "flexDirection": "column",
        "padding": "16px", "boxSizing": "border-box", "gap": "14px",
    }, children=[

        html.Div([
            html.H1("2D Electric Field", style={
                "color": "#aaddff", "fontSize": "20px",
                "fontWeight": "700", "margin": "0",
            }),
            html.Span("Interactive point charge simulator",
                      style={"color": _TEXT_DIM, "fontSize": "13px"}),
        ], style={"display": "flex", "flexDirection": "column", "gap": "2px"}),

        html.Div(style={
            "display": "flex", "gap": "16px", "flex": "1",
            "height": "calc(100vh - 100px)",
        }, children=[sidebar, graph_panel]),

        dcc.Store(id="store-charges", data=[]),
    ])