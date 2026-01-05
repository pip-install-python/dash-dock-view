"""
Panel Positioning Demo - IDE-style layout with positioned panels
Demonstrates: panel positioning, collapsed bottom panel toggle, hideCloseButtons
"""
import dash
from dash import html, dcc, callback, Input, Output, State
import dash_mantine_components as dmc
from dash_iconify import DashIconify
import time
import json

from dash_dock_view import DashDockLayout

dash.register_page(__name__, path="/panel-positioning", name="Panel Positioning", icon="mdi:view-dashboard")


# Panel contents with unique IDs (prefixed with 'pos-' to avoid conflicts)
def create_panel_contents():
    return [
        # Left sidebar - Build panel
        html.Div(
            id="pos-build",
            children=[
                dmc.Stack([
                    dmc.Group([
                        DashIconify(icon="mdi:hammer-wrench", width=24, color="var(--mantine-color-blue-6)"),
                        dmc.Title("Build", order=4),
                    ], gap="xs"),
                    dmc.Divider(),
                    dmc.Text("Configure your build settings here.", size="sm", c="dimmed"),
                    dmc.Select(
                        label="Build Target",
                        data=["Development", "Production", "Testing"],
                        value="Development",
                    ),
                    dmc.Switch(label="Enable minification", checked=True),
                    dmc.Switch(label="Generate source maps", checked=False),
                    dmc.Button("Run Build", leftSection=DashIconify(icon="mdi:play"), fullWidth=True, mt="md"),
                ], p="md", gap="sm")
            ],
            style={"height": "100%", "overflow": "auto"}
        ),

        # Left sidebar - Batch AI panel (tab with Build)
        html.Div(
            id="pos-batch",
            children=[
                dmc.Stack([
                    dmc.Group([
                        DashIconify(icon="mdi:robot", width=24, color="var(--mantine-color-grape-6)"),
                        dmc.Title("Batch AI", order=4),
                    ], gap="xs"),
                    dmc.Divider(),
                    dmc.Text("AI-powered batch processing tools.", size="sm", c="dimmed"),
                    dmc.Textarea(
                        label="Prompt",
                        placeholder="Enter your AI prompt...",
                        minRows=3,
                    ),
                    dmc.NumberInput(label="Batch Size", value=10, min=1, max=100),
                    dmc.Button("Process Batch", leftSection=DashIconify(icon="mdi:send"), fullWidth=True, mt="md", color="grape"),
                ], p="md", gap="sm")
            ],
            style={"height": "100%", "overflow": "auto"}
        ),

        # Center - Whiteboard (main content, active on load)
        html.Div(
            id="pos-whiteboard",
            children=[
                dmc.Stack([
                    dmc.Group([
                        DashIconify(icon="mdi:draw", width=28, color="var(--mantine-color-teal-6)"),
                        dmc.Title("Whiteboard", order=3),
                        dmc.Badge("Active on Load", color="teal", variant="light"),
                    ], gap="sm"),
                    dmc.Divider(),
                    dmc.Alert(
                        "This panel is set as the initial active panel using the `active: True` property.",
                        title="Initial Active Panel",
                        color="teal",
                        icon=DashIconify(icon="mdi:information"),
                    ),
                    html.Div(
                        style={
                            "height": "300px",
                            "border": "2px dashed var(--mantine-color-gray-4)",
                            "borderRadius": "8px",
                            "display": "flex",
                            "alignItems": "center",
                            "justifyContent": "center",
                            "background": "var(--mantine-color-gray-1)",
                        },
                        children=[
                            dmc.Stack([
                                DashIconify(icon="mdi:gesture", width=48, color="var(--mantine-color-gray-5)"),
                                dmc.Text("Canvas Area", c="dimmed"),
                            ], align="center")
                        ]
                    ),
                ], p="md", gap="md")
            ],
            style={"height": "100%", "overflow": "auto"}
        ),

        # Bottom - Console panel (collapsed by default)
        html.Div(
            id="pos-console",
            children=[
                dmc.Stack([
                    dmc.Group([
                        DashIconify(icon="mdi:console", width=20, color="var(--mantine-color-orange-6)"),
                        dmc.Text("Console", fw=600),
                    ], gap="xs"),
                    dmc.Code(
                        block=True,
                        children="""[INFO] Application started...
[INFO] Loading components...
[SUCCESS] All panels positioned correctly
[INFO] Left sidebar: 300px (Build + Batch AI tabs)
[INFO] Center: Whiteboard (active)
[INFO] Bottom: Console + Export (collapsed by default)""",
                        style={"fontSize": "12px", "maxHeight": "150px", "overflow": "auto"}
                    ),
                ], p="sm", gap="xs")
            ],
            style={"height": "100%", "overflow": "auto"}
        ),

        # Bottom - Export panel (tab with Console)
        html.Div(
            id="pos-export",
            children=[
                dmc.Stack([
                    dmc.Group([
                        DashIconify(icon="mdi:export", width=20, color="var(--mantine-color-indigo-6)"),
                        dmc.Text("Export", fw=600),
                    ], gap="xs"),
                    dmc.SimpleGrid(cols=2, spacing="sm", children=[
                        dmc.Button("Export PDF", leftSection=DashIconify(icon="mdi:file-pdf-box"), variant="light"),
                        dmc.Button("Export PNG", leftSection=DashIconify(icon="mdi:file-image"), variant="light"),
                        dmc.Button("Export JSON", leftSection=DashIconify(icon="mdi:code-json"), variant="light"),
                        dmc.Button("Export CSV", leftSection=DashIconify(icon="mdi:file-delimited"), variant="light"),
                    ]),
                ], p="sm", gap="sm")
            ],
            style={"height": "100%", "overflow": "auto"}
        ),
    ]


layout = dmc.Container([
    dmc.Group([
        dmc.Title("Panel Positioning Demo", order=2),
        dmc.Badge("v0.0.7", color="green", variant="light"),
    ], justify="space-between", mb="md"),

    dmc.Alert(
        [
            "Panels can be positioned: ",
            dmc.Code("left"),
            ", ",
            dmc.Code("right"),
            ", ",
            dmc.Code("top"),
            ", ",
            dmc.Code("bottom"),
            ", ",
            dmc.Code("center"),
            ". Bottom panels use ",
            dmc.Code("collapsed: True"),
            " for toggle behavior. ",
            "Drag tabs to edges for snapping. All positions use standard horizontal tabs.",
        ],
        title="Panel Positioning + Drag Snapping",
        color="blue",
        icon=DashIconify(icon="mdi:information"),
        mb="md",
    ),

    # Control buttons for programmatic actions
    dmc.Paper([
        dmc.Group([
            dmc.Text("Switch to Panel:", fw=600, size="sm"),
            dmc.Button("Build", id="pos-btn-build", size="xs", variant="light", leftSection=DashIconify(icon="mdi:hammer-wrench")),
            dmc.Button("Batch AI", id="pos-btn-batch", size="xs", variant="light", color="grape", leftSection=DashIconify(icon="mdi:robot")),
            dmc.Button("Whiteboard", id="pos-btn-whiteboard", size="xs", variant="light", color="teal", leftSection=DashIconify(icon="mdi:draw")),
            dmc.Button("Console", id="pos-btn-console", size="xs", variant="light", color="orange", leftSection=DashIconify(icon="mdi:console")),
            dmc.Button("Export", id="pos-btn-export", size="xs", variant="light", color="indigo", leftSection=DashIconify(icon="mdi:export")),
        ], gap="sm"),
        dmc.Group([
            dmc.Text("Active Panel:", size="sm", c="dimmed"),
            dmc.Code(id="pos-active-display", children="pos-whiteboard"),
        ], gap="xs", mt="sm"),
    ], withBorder=True, radius="md", p="md", mb="md"),

    # The dock layout with positioned panels
    html.Div(
        id="pos-dock-container",
        children=[
            DashDockLayout(
                id="pos-dock",
                panels=[
                    # Left sidebar panels
                    {"id": "pos-build", "title": "Build", "position": "left", "size": 300},
                    {"id": "pos-batch", "title": "Batch AI", "position": "left"},

                    # Center main content (active on load)
                    {"id": "pos-whiteboard", "title": "Whiteboard", "position": "center", "active": True},

                    # Bottom panels (collapsed by default - click tab to expand)
                    {"id": "pos-console", "title": "Console", "position": "bottom", "size": 200, "collapsed": True},
                    {"id": "pos-export", "title": "Export", "position": "bottom"},
                ],
                children=create_panel_contents(),
                theme="dockview-theme-liquid-glass-dark",
                height="500px",
                gap=4,
                showAddButton=False,
                hideCloseButtons=True,  # Users cannot close tabs
            ),
        ],
        # Styles handled by CSS with theme-adaptive backgrounds
    ),

    # Code example
    dmc.Title("Usage Example", order=4, mt="xl", mb="md"),
    dmc.Code(
        block=True,
        children='''from dash_dock_view import DashDockLayout

DashDockLayout(
    id="my-dock",
    panels=[
        # Left sidebar
        {"id": "build", "title": "Build", "position": "left", "size": 300},
        {"id": "batch", "title": "Batch AI", "position": "left"},

        # Center main content (active on load)
        {"id": "whiteboard", "title": "Whiteboard", "position": "center", "active": True},

        # Bottom panels - collapsed by default, click tab to toggle expand/collapse
        {"id": "console", "title": "Console", "position": "bottom", "size": 200, "collapsed": True},
        {"id": "export", "title": "Export", "position": "bottom"},
    ],
    children=[...],
    hideCloseButtons=True,  # Disable close buttons on all tabs
    theme="dockview-theme-liquid-glass-dark",
    height="500px",
)''',
    ),

    # Panel options table
    dmc.Title("Panel Options", order=4, mt="xl", mb="md"),
    dmc.Table(
        striped=True,
        highlightOnHover=True,
        withTableBorder=True,
        withColumnBorders=True,
        data={
            "head": ["Property", "Type", "Default", "Description"],
            "body": [
                ["id", "string", "(required)", "Unique panel identifier, must match child component id"],
                ["title", "string", "id value", "Display title shown in the tab"],
                ["position", "string", "'center'", "Panel position: 'left', 'right', 'top', 'bottom', 'center'"],
                ["size", "number", "auto", "Initial size in pixels (width for left/right, height for top/bottom)"],
                ["visible", "boolean", "True", "Whether panel is visible on initial load"],
                ["active", "boolean", "False", "Whether this panel should be active/focused on load"],
                ["collapsed", "boolean", "False", "Start collapsed with toggle behavior (click tab to expand, click again to collapse)"],
            ],
        },
    ),

    dmc.Title("Component Props", order=4, mt="xl", mb="md"),
    dmc.Table(
        striped=True,
        highlightOnHover=True,
        withTableBorder=True,
        withColumnBorders=True,
        data={
            "head": ["Prop", "Type", "Default", "Description"],
            "body": [
                ["hideCloseButtons", "boolean", "False", "Hide close (X) buttons on all tabs - users cannot close panels"],
                ["showAddButton", "boolean", "True", "Show the 'Add Panel' button"],
                ["locked", "boolean", "False", "Lock entire layout (prevent modifications)"],
                ["disableDnd", "boolean", "False", "Disable drag-and-drop functionality"],
            ],
        },
    ),

    dmc.Title("Features in v0.0.7", order=4, mt="xl", mb="md"),
    dmc.List([
        dmc.ListItem([dmc.Text("Panel Positioning", fw=600), " - Use ", dmc.Code("position"), " to place panels at left, right, top, bottom, or center"]),
        dmc.ListItem([dmc.Text("Toggle Collapse", fw=600), " - Click collapsed tab to expand, click expanded tab to collapse"]),
        dmc.ListItem([dmc.Text("Native Drag-Drop", fw=600), " - Full dockview drag-drop support works correctly for all positions"]),
        dmc.ListItem([dmc.Text("Hide Close Buttons", fw=600), " - Users cannot close tabs when ", dmc.Code("hideCloseButtons=True")]),
    ]),

    # Layout JSON display
    dmc.Accordion([
        dmc.AccordionItem([
            dmc.AccordionControl("Current Layout JSON (for persistence)"),
            dmc.AccordionPanel(
                dmc.Code(
                    id="pos-layout-display",
                    block=True,
                    children="Layout will appear here after interaction...",
                    style={"maxHeight": "300px", "overflow": "auto", "fontSize": "11px"}
                )
            ),
        ], value="layout"),
    ], mt="xl"),

], size="xl", py="md")


# Callback for programmatic tab switching
@callback(
    Output("pos-dock", "activatePanelTrigger"),
    Input("pos-btn-build", "n_clicks"),
    Input("pos-btn-batch", "n_clicks"),
    Input("pos-btn-whiteboard", "n_clicks"),
    Input("pos-btn-console", "n_clicks"),
    Input("pos-btn-export", "n_clicks"),
    prevent_initial_call=True,
)
def switch_panel(build, batch, whiteboard, console, export):
    ctx = dash.callback_context
    if not ctx.triggered:
        return dash.no_update

    button_id = ctx.triggered[0]["prop_id"].split(".")[0]

    panel_map = {
        "pos-btn-build": "pos-build",
        "pos-btn-batch": "pos-batch",
        "pos-btn-whiteboard": "pos-whiteboard",
        "pos-btn-console": "pos-console",
        "pos-btn-export": "pos-export",
    }

    panel_id = panel_map.get(button_id)
    if panel_id:
        return {"panelId": panel_id, "timestamp": time.time()}

    return dash.no_update


# Update active panel display
@callback(
    Output("pos-active-display", "children"),
    Input("pos-dock", "activePanel"),
)
def update_active(active_panel):
    return active_panel or "None"


# Display current layout JSON
@callback(
    Output("pos-layout-display", "children"),
    Input("pos-dock", "layout"),
)
def display_layout(layout):
    if layout:
        return json.dumps(layout, indent=2)
    return "No layout data yet..."
