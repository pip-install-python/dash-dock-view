"""
Tab Switching Demo - Programmatic panel activation via callbacks
"""
import dash
from dash import html, dcc, callback, Input, Output
import dash_mantine_components as dmc
from dash_iconify import DashIconify
import time

from dash_dock_view import DashDockLayout

dash.register_page(__name__, path="/tab-switching", name="Tab Switching", icon="mdi:tab")

# Panel contents
panel_contents = [
    html.Div(id="ts-panel-home", children=[
        dmc.Stack([
            dmc.Title("Home Panel", order=3),
            dmc.Text("Welcome! Use the buttons below to switch between tabs programmatically."),
            dmc.Alert("This panel was activated via callback", color="blue", icon=DashIconify(icon="mdi:home")),
        ], p="md")
    ], style={"height": "100%"}),

    html.Div(id="ts-panel-settings", children=[
        dmc.Stack([
            dmc.Title("Settings Panel", order=3),
            dmc.Text("Configure your application settings here."),
            dmc.Switch(label="Enable notifications", checked=True),
            dmc.Switch(label="Dark mode", checked=False),
        ], p="md")
    ], style={"height": "100%"}),

    html.Div(id="ts-panel-data", children=[
        dmc.Stack([
            dmc.Title("Data Panel", order=3),
            dmc.Text("View and manage your data."),
            dmc.Table(
                data={
                    "head": ["ID", "Name", "Status"],
                    "body": [["1", "Item A", "Active"], ["2", "Item B", "Pending"]],
                }
            ),
        ], p="md")
    ], style={"height": "100%"}),
]

layout = dmc.Container([
    dmc.Group([
        dmc.Title("Programmatic Tab Switching", order=2),
        dmc.Badge("New Feature", color="green", variant="light"),
    ], justify="space-between", mb="md"),

    dmc.Alert(
        "Click the buttons below to programmatically switch to different tabs. "
        "This demonstrates the new `activatePanelTrigger` prop.",
        title="Tab Switching Demo",
        color="blue",
        icon=DashIconify(icon="mdi:information"),
        mb="md",
    ),

    # Tab switching buttons
    dmc.Paper([
        dmc.Text("Switch to Tab:", fw=600, size="sm", mb="xs"),
        dmc.Group([
            dmc.Button("Home", id="ts-btn-home", leftSection=DashIconify(icon="mdi:home"), variant="light"),
            dmc.Button("Settings", id="ts-btn-settings", leftSection=DashIconify(icon="mdi:cog"), variant="light"),
            dmc.Button("Data", id="ts-btn-data", leftSection=DashIconify(icon="mdi:database"), variant="light"),
        ], gap="sm"),
    ], withBorder=True, radius="md", p="md", mb="md"),

    # Current active panel display
    dmc.Paper([
        dmc.Group([
            dmc.Text("Active Panel:", size="sm", c="dimmed"),
            dmc.Code(id="ts-active-panel-display", children="None"),
        ], gap="xs"),
    ], withBorder=True, radius="md", p="sm", mb="md"),

    # The dock layout
    dmc.Paper([
        DashDockLayout(
            id="tab-switch-dock",
            panels=[
                {"id": "ts-panel-home", "title": "Home"},
                {"id": "ts-panel-settings", "title": "Settings"},
                {"id": "ts-panel-data", "title": "Data"},
            ],
            children=panel_contents,
            theme="dockview-theme-dark",
            height="400px",
            showAddButton=False,
        ),
    ], withBorder=True, radius="md", p="xs"),

    # Usage code example
    dmc.Title("Usage Example", order=4, mt="xl", mb="md"),
    dmc.Code(
        block=True,
        children='''@callback(
    Output("dock", "activatePanelTrigger"),
    Input("my-button", "n_clicks"),
    prevent_initial_call=True,
)
def switch_to_panel(n_clicks):
    import time
    return {"panelId": "target-panel-id", "timestamp": time.time()}''',
    ),
], size="xl", py="md")


# Callbacks for tab switching
@callback(
    Output("tab-switch-dock", "activatePanelTrigger"),
    Input("ts-btn-home", "n_clicks"),
    Input("ts-btn-settings", "n_clicks"),
    Input("ts-btn-data", "n_clicks"),
    prevent_initial_call=True,
)
def switch_tab(home_clicks, settings_clicks, data_clicks):
    ctx = dash.callback_context
    if not ctx.triggered:
        return dash.no_update

    button_id = ctx.triggered[0]["prop_id"].split(".")[0]

    panel_map = {
        "ts-btn-home": "ts-panel-home",
        "ts-btn-settings": "ts-panel-settings",
        "ts-btn-data": "ts-panel-data",
    }

    panel_id = panel_map.get(button_id)
    if panel_id:
        return {"panelId": panel_id, "timestamp": time.time()}

    return dash.no_update


@callback(
    Output("ts-active-panel-display", "children"),
    Input("tab-switch-dock", "activePanel"),
)
def update_ts_active_display(active_panel):
    return active_panel or "None"
