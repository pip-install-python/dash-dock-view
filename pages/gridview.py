"""
DashGridLayout Demo - Grid-based resizable panels
"""
import dash
from dash import html, dcc, callback, Input, Output, Patch
import dash_mantine_components as dmc
from dash_iconify import DashIconify
import plotly.express as px
import plotly.io as pio

from dash_dock_view import DashGridLayout

dash.register_page(__name__, path="/gridview", name="Gridview", icon="mdi:grid")

# Sample data
tips_df = px.data.tips()

# Create figures with mantine template (will be updated by callback)
def create_bar_figure(template="mantine_dark"):
    fig = px.bar(tips_df, x="day", y="total_bill", color="sex", barmode="group", title="Tips by Day")
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20), template=template)
    return fig

def create_pie_figure(template="mantine_dark"):
    fig = px.pie(tips_df, names="day", values="total_bill", title="Tips Distribution")
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20), template=template)
    return fig


# Panel contents - create function to generate fresh children
def create_panel_contents():
    return [
        html.Div(
            id="grid-panel-1",
            children=[dcc.Graph(id="grid-graph-1", figure=create_bar_figure(), style={"height": "100%"})],
            style={"height": "100%"}
        ),
        html.Div(
            id="grid-panel-2",
            children=[dcc.Graph(id="grid-graph-2", figure=create_pie_figure(), style={"height": "100%"})],
            style={"height": "100%"}
        ),
    ]

layout = dmc.Container(
    [
        dmc.Group([
            dmc.Title("DashGridLayout Demo", order=2),
            dmc.Badge("Resize panels by dragging borders", variant="light"),
        ], justify="space-between", mb="md"),

        dmc.Group([
            dmc.Text("Orientation:", size="sm", fw=500),
            dmc.SegmentedControl(
                id="grid-orientation",
                data=[
                    {"value": "horizontal", "label": "Horizontal"},
                    {"value": "vertical", "label": "Vertical"},
                ],
                value="horizontal",
            ),
        ], gap="sm", mb="md"),

        dmc.Paper(
            id="grid-container",
            children=[],
            withBorder=True,
            radius="md",
            p="xs",
        ),

        dmc.Text(
            "The GridLayout arranges panels in a grid pattern. Drag the dividers between panels to resize them. "
            "Use the orientation control to switch between horizontal and vertical layouts.",
            size="sm",
            c="dimmed",
            mt="md",
        ),
    ],
    size="xl",
    py="md",
)


# Callback to render DashGridLayout with selected orientation
@callback(
    Output("grid-container", "children"),
    Input("grid-orientation", "value"),
)
def update_grid_orientation(orientation):
    return DashGridLayout(
        id="grid-demo",
        panels=[
            {"id": "grid-panel-1", "size": 200},
            {"id": "grid-panel-2", "size": 200},
        ],
        children=create_panel_contents(),
        theme="dockview-theme-dark",
        height="500px",
        orientation=orientation,
        proportionalLayout=True,
    )


# Callback to update figure templates when theme changes
@callback(
    Output("grid-graph-1", "figure", allow_duplicate=True),
    Output("grid-graph-2", "figure", allow_duplicate=True),
    Input("color-scheme-switch", "checked"),
    prevent_initial_call=True,
)
def update_grid_figures_theme(is_dark):
    template = pio.templates["mantine_dark"] if is_dark else pio.templates["mantine_light"]

    patched_fig1 = Patch()
    patched_fig1["layout"]["template"] = template

    patched_fig2 = Patch()
    patched_fig2["layout"]["template"] = template

    return patched_fig1, patched_fig2
