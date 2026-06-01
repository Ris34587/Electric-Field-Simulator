from dash import Input, Output, State, ctx, no_update

from models.charge import Charge
from physics.grid import create_grid
from physics.electric_field import total_field
from visualization.field_plot import create_field_figure, empty_figure

_HALF = 2.5 


def register_callbacks(app) -> None:


    @app.callback(
        Output("store-charges", "data"),
        Output("status-msg", "children"),
        Input("btn-add", "n_clicks"),
        Input("btn-reset", "n_clicks"),
        State("store-charges", "data"),
        State("input-x", "value"),
        State("input-y", "value"),
        State("input-q", "value"),
        prevent_initial_call=True,
    )
    def manage_charges(n_add, n_reset, charges, x_val, y_val, q_val):
        trigger = ctx.triggered_id

        if trigger == "btn-reset":
            return [], ""

        try:
            x = float(x_val)
            y = float(y_val)
            q = float(q_val) * 1e-6  # µC → C
        except (TypeError, ValueError):
            return no_update, "Please enter valid numeric values."

        if q == 0:
            return no_update, "The charge cannot be zero."

        if not (-_HALF <= x <= _HALF and -_HALF <= y <= _HALF):
            return no_update, f"Position out of range [{-_HALF}, {_HALF}] m."

        updated = (charges or []) + [{"x": x, "y": y, "q": q}]
        return updated, ""


    @app.callback(
        Output("field-graph", "figure"),
        Output("charge-list", "children"),
        Input("store-charges", "data"),
        Input("slider-resolution", "value"),
    )
    def update_graph(charges_data, resolution):
        charges_data = charges_data or []


        if not charges_data:
            charge_text = "No charges"
        else:
            lines = []
            for i, c in enumerate(charges_data, 1):
                sign = "+" if c["q"] > 0 else ""
                lines.append(
                    f"[{i}] ({c['x']:.2f}, {c['y']:.2f})  "
                    f"{sign}{c['q']*1e6:.2f} µC"
                )
            charge_text = "\n".join(lines)

        if not charges_data:
            return empty_figure(), charge_text

        X, Y = create_grid(
            x_min=-_HALF, x_max=_HALF,
            y_min=-_HALF, y_max=_HALF,
            resolution=int(resolution or 22),
        )
        charge_objs = [Charge(**c) for c in charges_data]
        Ex, Ey = total_field(charge_objs, X, Y)

        fig = create_field_figure(X, Y, Ex, Ey, charge_objs)
        return fig, charge_text