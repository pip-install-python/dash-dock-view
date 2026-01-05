"""
DashPaneLayout Demo - Collapsible panes (accordion) with interactive controls
"""
import dash
from dash import html, dcc, callback, Input, Output, State
import dash_mantine_components as dmc
from dash_iconify import DashIconify
import json

from dash_dock_view import DashPaneLayout

dash.register_page(__name__, path="/paneview", name="Paneview", icon="mdi:format-list-bulleted")

# Sample data for chart
chart_data = [
    {"month": "Jan", "Revenue": 4000, "Expenses": 2400, "Profit": 1600},
    {"month": "Feb", "Revenue": 3000, "Expenses": 1398, "Profit": 1602},
    {"month": "Mar", "Revenue": 2000, "Expenses": 9800, "Profit": -7800},
    {"month": "Apr", "Revenue": 2780, "Expenses": 3908, "Profit": -1128},
    {"month": "May", "Revenue": 1890, "Expenses": 4800, "Profit": -2910},
    {"month": "Jun", "Revenue": 2390, "Expenses": 3800, "Profit": -1410},
]

# Component Properties Data
properties_data = [
    {"property": "id", "type": "string", "default": "Required", "description": "Unique identifier for the component used in Dash callbacks."},
    {"property": "panels", "type": "array", "default": "[]", "description": "Array of panel configurations with id, title, isExpanded, minimumSize, maximumSize."},
    {"property": "children", "type": "node", "default": "None", "description": "Dash components to render in panels. Each child's id must match a panel id."},
    {"property": "theme", "type": "string", "default": "'dockview-theme-light'", "description": "Theme class name. Use 'dockview-theme-light' or 'dockview-theme-dark'."},
    {"property": "height", "type": "string", "default": "'600px'", "description": "Height of the paneview container."},
    {"property": "disableDnd", "type": "boolean", "default": "False", "description": "If True, disables drag-and-drop reordering of panes."},
    {"property": "layout", "type": "object", "default": "None", "description": "Read-only. Current layout configuration serialized as JSON."},
    {"property": "savedLayout", "type": "object", "default": "None", "description": "Layout JSON to restore. Set this prop to load a previously saved layout."},
    {"property": "panelCount", "type": "number", "default": "0", "description": "Read-only. Current number of panels in the layout."},
]

# Panel Properties Data
panel_properties_data = [
    {"property": "id", "type": "string", "default": "Required", "description": "Unique identifier that must match the child component's id."},
    {"property": "title", "type": "string", "default": "'Panel N'", "description": "Title displayed in the collapsible pane header."},
    {"property": "isExpanded", "type": "boolean", "default": "True", "description": "Initial expanded state of the pane."},
    {"property": "minimumSize", "type": "number", "default": "None", "description": "Minimum body height in pixels when expanded."},
    {"property": "maximumSize", "type": "number", "default": "None", "description": "Maximum body height in pixels when expanded."},
]


def create_properties_table(data, title):
    """Create a styled properties table."""
    return dmc.Stack([
        dmc.Title(title, order=5, mb="xs"),
        dmc.Table(
            striped=True,
            highlightOnHover=True,
            withTableBorder=True,
            withColumnBorders=True,
            children=[
                html.Thead(
                    html.Tr([
                        html.Th("Property", style={"width": "150px"}),
                        html.Th("Type", style={"width": "100px"}),
                        html.Th("Default", style={"width": "120px"}),
                        html.Th("Description"),
                    ])
                ),
                html.Tbody([
                    html.Tr([
                        html.Td(dmc.Code(row["property"]), style={"fontWeight": 500}),
                        html.Td(dmc.Badge(row["type"], variant="light", size="sm")),
                        html.Td(dmc.Code(row["default"], c="dimmed")),
                        html.Td(row["description"], style={"fontSize": "0.85rem"}),
                    ])
                    for row in data
                ])
            ]
        )
    ])


# Panel contents - simplified without controls (controls are outside)
panel_contents = [
    # Chart Panel
    html.Div(
        id="pane-chart",
        children=[
            dmc.CompositeChart(
                h="100%",
                data=chart_data,
                dataKey="month",
                withLegend=True,
                legendProps={"verticalAlign": "bottom", "height": 50},
                maxBarWidth=30,
                series=[
                    {"name": "Revenue", "color": "green.7", "type": "bar"},
                    {"name": "Expenses", "color": "red.7", "type": "bar"},
                    {"name": "Profit", "color": "blue.7", "type": "line"},
                ],
                xAxisLabel="Month",
                yAxisLabel="Amount ($)",
            )
        ],
        style={"height": "100%", "padding": "1rem", "minHeight": "200px"}
    ),

    # Layout JSON Panel
    html.Div(
        id="pane-json",
        children=[
            dmc.Stack([
                dmc.Group([
                    dmc.Title("Layout JSON", order=5),
                    dmc.CopyButton(
                        value="{}",
                        id="copy-json-btn",
                        children=dmc.ActionIcon(
                            DashIconify(icon="radix-icons:copy"),
                            variant="subtle",
                            color="gray",
                        ),
                    ),
                ], justify="space-between"),
                dmc.Text("This shows the current serialized layout state.", size="sm", c="dimmed"),
                dmc.CodeHighlightTabs(
                    id="pane-layout-json",
                    code=[{"fileName": "layout.json", "code": "{}", "language": "json"}],
                ),
            ], gap="xs", p="sm")
        ],
        style={"height": "100%", "overflow": "auto"}
    ),

    # Component Properties Panel
    html.Div(
        id="pane-properties",
        children=[
            dmc.Stack([
                create_properties_table(properties_data, "DashPaneLayout Props"),
                dmc.Space(h="md"),
                create_properties_table(panel_properties_data, "Panel Configuration Props"),
            ], gap="md", p="sm")
        ],
        style={"height": "100%", "overflow": "auto"}
    ),
]

layout = dmc.Container(
    [
        dmc.Group([
            dmc.Title("DashPaneLayout Demo", order=2),
            dmc.Badge("Collapsible accordion panes", variant="light"),
        ], justify="space-between", mb="md"),

        dmc.Text(
            "PaneLayout provides collapsible panes similar to an accordion. "
            "Click on pane headers to expand/collapse.",
            size="sm",
            c="dimmed",
            mb="md",
        ),

        # Status display
        dmc.Group([
            dmc.Badge(id="pane-count-badge", children="Panels: 3", variant="outline"),
            dmc.Badge(id="dnd-status-badge", children="DnD: Enabled", variant="outline", color="green"),
        ], gap="xs", mb="md"),

        dmc.Paper(
            DashPaneLayout(
                id="pane-demo",
                panels=[
                    {"id": "pane-chart", "title": "Visualization", "isExpanded": True},
                    {"id": "pane-json", "title": "Layout JSON", "isExpanded": False},
                    {"id": "pane-properties", "title": "Component Properties", "isExpanded": False},
                ],
                children=panel_contents,
                theme="dockview-theme-dark",
                height="500px",
                disableDnd=False,
            ),
            withBorder=True,
            radius="md",
            p="xs",
        ),

        dmc.Alert(
            [
                dmc.Text("Usage Tips:", fw=600),
                dmc.List([
                    dmc.ListItem("Click pane headers to expand/collapse"),
                    dmc.ListItem("Drag pane headers to reorder (when DnD enabled)"),
                    dmc.ListItem("Expand 'Layout JSON' to see the serialized state"),
                    dmc.ListItem("Expand 'Component Properties' to see available props"),
                ], size="sm"),
            ],
            title="",
            color="blue",
            mt="md",
            icon=DashIconify(icon="radix-icons:info-circled"),
        ),
    ],
    size="xl",
    py="md",
)


# Callback to update layout JSON display
@callback(
    Output("pane-layout-json", "code"),
    Output("copy-json-btn", "value"),
    Output("pane-count-badge", "children"),
    Input("pane-demo", "layout"),
    Input("pane-demo", "panelCount"),
)
def update_layout_json(layout, panel_count):
    json_str = json.dumps(layout, indent=2) if layout else "{}"
    return (
        [{"fileName": "layout.json", "code": json_str, "language": "json"}],
        json_str,
        f"Panels: {panel_count or 0}"
    )
