"""
Layout Persistence Demo - Save and load layouts
"""
import dash
from dash import html, dcc, callback, Input, Output, State, Patch
import dash_mantine_components as dmc
from dash_iconify import DashIconify
import plotly.express as px
import plotly.io as pio
import json

from dash_dock_view import DashDockLayout

dash.register_page(__name__, path="/persistence", name="Persistence", icon="mdi:content-save")

# Sample data
medals_df = px.data.medals_long()
tips_df = px.data.tips()


def create_bar_figure(template="mantine_dark"):
    fig = px.bar(medals_df, x="nation", y="count", color="medal", title="Olympic Medals")
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20), template=template)
    return fig


def create_sunburst_figure(template="mantine_dark"):
    fig = px.sunburst(tips_df, path=["day", "time", "sex"], values="total_bill", title="Tips Sunburst")
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20), template=template)
    return fig


# Panel contents
panel_contents = [
    html.Div(
        id="persist-panel-1",
        children=[dcc.Graph(id="persist-graph-1", figure=create_bar_figure(), style={"height": "100%"})],
        style={"height": "100%"}
    ),
    html.Div(
        id="persist-panel-2",
        children=[dcc.Graph(id="persist-graph-2", figure=create_sunburst_figure(), style={"height": "100%"})],
        style={"height": "100%"}
    ),
    html.Div(
        id="persist-panel-3",
        children=[
            dmc.Stack([
                dmc.Title("Notes", order=4),
                dmc.Textarea(
                    placeholder="Add your notes here...",
                    autosize=True,
                    minRows=4,
                ),
            ], p="md")
        ],
        style={"height": "100%"}
    ),
]

layout = dmc.Container(
    [
        dmc.Group([
            dmc.Title("Layout Persistence Demo", order=2),
            dmc.Badge("Save and restore layouts", variant="light"),
        ], justify="space-between", mb="md"),

        dmc.Text(
            "Rearrange the panels below, then save the layout. You can restore it later or reset to default.",
            size="sm",
            c="dimmed",
            mb="md",
        ),

        # Control buttons
        dmc.Group([
            dmc.Button(
                "Save Layout",
                id="save-layout-btn",
                leftSection=DashIconify(icon="mdi:content-save"),
                variant="filled",
            ),
            dmc.Button(
                "Load Layout",
                id="load-layout-btn",
                leftSection=DashIconify(icon="mdi:folder-open"),
                variant="outline",
            ),
            dmc.Button(
                "Reset",
                id="reset-layout-btn",
                leftSection=DashIconify(icon="mdi:refresh"),
                variant="subtle",
                color="red",
            ),
        ], mb="md"),

        # Status message
        dmc.Alert(
            id="persist-status",
            children="Rearrange panels and click Save to store the layout.",
            color="gray",
            mb="md",
        ),

        # Storage for saved layout
        dcc.Store(id="saved-layout-store", storage_type="local"),

        dmc.Paper(
            id="persist-dock-container",
            children=[
                DashDockLayout(
                    id="persist-dock",
                    panels=[
                        {"id": "persist-panel-1", "title": "Medals Chart"},
                        {"id": "persist-panel-2", "title": "Tips Chart"},
                        {"id": "persist-panel-3", "title": "Notes"},
                    ],
                    children=panel_contents,
                    theme="dockview-theme-dark",
                    height="450px",
                    showAddButton=False,
                ),
            ],
            withBorder=True,
            radius="md",
            p="xs",
        ),

        # Saved layout JSON display
        dmc.Accordion(
            [
                dmc.AccordionItem(
                    [
                        dmc.AccordionControl("Saved Layout JSON"),
                        dmc.AccordionPanel(
                            dmc.Code(
                                id="saved-layout-display",
                                block=True,
                                children="No layout saved yet",
                                style={"maxHeight": "200px", "overflow": "auto"}
                            )
                        ),
                    ],
                    value="json",
                ),
            ],
            mt="md",
        ),
    ],
    size="xl",
    py="md",
)


@callback(
    Output("saved-layout-store", "data"),
    Output("persist-status", "children"),
    Output("persist-status", "color"),
    Input("save-layout-btn", "n_clicks"),
    State("persist-dock", "layout"),
    prevent_initial_call=True,
)
def save_layout(n_clicks, layout):
    if layout:
        return layout, "Layout saved successfully!", "green"
    return dash.no_update, "No layout to save", "red"


@callback(
    Output("persist-dock", "loadLayoutTrigger"),
    Output("persist-status", "children", allow_duplicate=True),
    Output("persist-status", "color", allow_duplicate=True),
    Input("load-layout-btn", "n_clicks"),
    State("saved-layout-store", "data"),
    prevent_initial_call=True,
)
def load_layout(n_clicks, saved_layout):
    import time
    if saved_layout:
        # Wrap layout with timestamp to ensure React sees it as a new value each time
        return {"layout": saved_layout, "timestamp": time.time()}, "Layout loaded!", "blue"
    return dash.no_update, "No saved layout to load", "yellow"


@callback(
    Output("saved-layout-display", "children"),
    Input("saved-layout-store", "data"),
)
def display_saved_layout(saved_layout):
    if saved_layout:
        return json.dumps(saved_layout, indent=2)
    return "No layout saved yet"


# Callback to update figure templates when theme changes
@callback(
    Output("persist-graph-1", "figure", allow_duplicate=True),
    Output("persist-graph-2", "figure", allow_duplicate=True),
    Input("color-scheme-switch", "checked"),
    prevent_initial_call=True,
)
def update_persist_figures_theme(is_dark):
    template = pio.templates["mantine_dark"] if is_dark else pio.templates["mantine_light"]

    patched_fig1 = Patch()
    patched_fig1["layout"]["template"] = template

    patched_fig2 = Patch()
    patched_fig2["layout"]["template"] = template

    return patched_fig1, patched_fig2


@callback(
    Output("persist-dock-container", "children"),
    Output("persist-status", "children", allow_duplicate=True),
    Output("persist-status", "color", allow_duplicate=True),
    Input("reset-layout-btn", "n_clicks"),
    prevent_initial_call=True,
)
def reset_layout(n_clicks):
    """Reset to default layout by recreating the component."""
    return (
        DashDockLayout(
            id="persist-dock",
            panels=[
                {"id": "persist-panel-1", "title": "Medals Chart"},
                {"id": "persist-panel-2", "title": "Tips Chart"},
                {"id": "persist-panel-3", "title": "Notes"},
            ],
            children=panel_contents,
            theme="dockview-theme-dark",
            height="450px",
            showAddButton=False,
        ),
        "Layout reset to default!",
        "gray",
    )
