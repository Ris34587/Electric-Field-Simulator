
import dash
from layouts.main_layout import create_layout
from callbacks.graph_callbacks import register_callbacks


def create_app() -> dash.Dash:
    app = dash.Dash(
        __name__,
        title="Electric Field 2D",
        update_title=None,
    )
    app.layout = create_layout()
    register_callbacks(app)
    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="127.0.0.1", port=8050)