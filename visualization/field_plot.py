import numpy as np
import plotly.graph_objects as go
import plotly.figure_factory as ff
from numpy.typing import NDArray

from models.charge import Charge

_BG      = "#0f0f1a"
_GRID_COLOR  = "rgba(128, 128, 128,0.25)"
_ARROW_COLOR = "rgba(106,13,173,0.75)"
_SCALE   = 0.06


def _normalize(Ex: NDArray, Ey: NDArray) -> tuple[NDArray, NDArray]:
    mag = np.sqrt(Ex**2 + Ey**2)
    mag = np.where(mag < 1e-30, 1e-30, mag)
    return Ex / mag, Ey / mag


def create_field_figure(
    X: NDArray,
    Y: NDArray,
    Ex: NDArray,
    Ey: NDArray,
    charges: list[Charge],
) -> go.Figure:
    Ex_n, Ey_n = _normalize(Ex, Ey)

    fig = ff.create_quiver(
        X, Y, Ex_n, Ey_n,
        scale=_SCALE,
        arrow_scale=0.35,
        line=dict(color=_ARROW_COLOR, width=1.2),
        name="Campo E",
    )

    pos = [c for c in charges if c.q > 0]
    if pos:
        fig.add_trace(go.Scatter(
            x=[c.x for c in pos],
            y=[c.y for c in pos],
            mode="markers+text",
            marker=dict(color="#ff4d4d", size=18, symbol="circle",
                        line=dict(color="white", width=1.5)),
            text=[f"+{c.q*1e6:.1f} µC" for c in pos],
            textposition="top center",
            textfont=dict(color="#ff9999", size=11),
            name="Charge +",
            hovertemplate="(%{x:.2f}, %{y:.2f})<br>%{text}<extra></extra>",
        ))

    neg = [c for c in charges if c.q < 0]
    if neg:
        fig.add_trace(go.Scatter(
            x=[c.x for c in neg],
            y=[c.y for c in neg],
            mode="markers+text",
            marker=dict(color="#4d9fff", size=18, symbol="circle",
                        line=dict(color="white", width=1.5)),
            text=[f"{c.q*1e6:.1f} µC" for c in neg],
            textposition="top center",
            textfont=dict(color="#99ccff", size=11),
            name="Charge -",
            hovertemplate="(%{x:.2f}, %{y:.2f})<br>%{text}<extra></extra>",
        ))

    x_range = [float(X.min()), float(X.max())]
    y_range = [float(Y.min()), float(Y.max())]

    fig.update_layout(
        paper_bgcolor=_BG, plot_bgcolor=_BG,
        title=dict(
            text="2D Electric Fields Simulator",
            font=dict(size=16, color="#aaddff"), x=0.5,
        ),
        xaxis=dict(
            title="x [m]", range=x_range, gridcolor=_ARROW_COLOR,
            zeroline=True, zerolinecolor="rgba(180,180,220,0.35)",
            tickfont=dict(size=11),
        ),
        yaxis=dict(
            title="y [m]", range=y_range, gridcolor=_GRID_COLOR,
            zeroline=True, zerolinecolor="rgba(180,180,220,0.35)",
            tickfont=dict(size=11),
            scaleanchor="x",  # proporzioni uguali su x e y
        ),
        legend=dict(
            bgcolor="rgba(20,20,40,0.7)",
            bordercolor="rgba(100,100,180,0.4)", borderwidth=1,
            font=dict(size=11),
        ),
        margin=dict(l=50, r=20, t=55, b=45),
        uirevision="stable",  
    )
    return fig


def empty_figure() -> go.Figure:

    fig = go.Figure()
    fig.update_layout(
        paper_bgcolor=_BG, plot_bgcolor=_BG,
        font=dict(color="#ccccdd"),
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        annotations=[dict(
            text="To see the electric field you must add a charge",
            showarrow=False, xref="paper", yref="paper",
            x=0.5, y=0.5, font=dict(size=15, color="#6677aa"),
        )],
        margin=dict(l=20, r=20, t=20, b=20),
    )
    return fig