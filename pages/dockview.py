"""
DashDockLayout Demo - Main tabbed docking system with Props Control Panel
"""
import dash
from dash import html, dcc, callback, Input, Output, State
import dash_mantine_components as dmc
from dash_iconify import DashIconify

from dash_dock_view import DashDockLayout

dash.register_page(__name__, path="/dockview", name="Dockview", icon="mdi:dock-window")

# Sample data for CompositeChart
chart_data = [
    {"date": "Mar 22", "Apples": 2890, "Oranges": 2338, "Tomatoes": 2452},
    {"date": "Mar 23", "Apples": 2756, "Oranges": 2103, "Tomatoes": 2402},
    {"date": "Mar 24", "Apples": 3322, "Oranges": 986, "Tomatoes": 1821},
    {"date": "Mar 25", "Apples": 3470, "Oranges": 2108, "Tomatoes": 2809},
    {"date": "Mar 26", "Apples": 3129, "Oranges": 1726, "Tomatoes": 2290},
    {"date": "Mar 27", "Apples": 3490, "Oranges": 1982, "Tomatoes": 2651},
    {"date": "Mar 28", "Apples": 2910, "Oranges": 2401, "Tomatoes": 2122},
]


# Panel contents - defined statically since component is now static
panel_contents = [
    html.Div(
        id="graph-panel",
        children=[
            dmc.CompositeChart(
                h="100%",
                data=chart_data,
                dataKey="date",
                withLegend=True,
                maxBarWidth=30,
                tooltipAnimationDuration=200,
                series=[
                    {"name": "Tomatoes", "color": "rgba(18, 120, 255, 0.2)", "type": "bar"},
                    {"name": "Apples", "color": "red.8", "type": "line"},
                    {"name": "Oranges", "color": "yellow.8", "type": "area"},
                ],
                xAxisLabel="Date",
                yAxisLabel="Sales",
            )
        ],
        style={"height": "100%", "padding": "1rem"}
    ),
    html.Div(
        id="table-panel",
        children=[
            dmc.Table(
                striped=True,
                highlightOnHover=True,
                withTableBorder=True,
                withColumnBorders=True,
                data={
                    "head": ["Date", "Apples", "Oranges", "Tomatoes"],
                    "body": [[d["date"], d["Apples"], d["Oranges"], d["Tomatoes"]] for d in chart_data],
                },
            )
        ],
        style={"height": "100%", "padding": "1rem", "overflow": "auto"}
    ),
    html.Div(
        id="info-panel",
        children=[
            dmc.Stack([
                dmc.Title("Panel Info", order=4),
                dmc.Text("Active Panel:", size="sm", c="dimmed"),
                dmc.Code(id="active-panel-display", children="None"),
                dmc.Text("Panel Count:", size="sm", c="dimmed", mt="md"),
                dmc.Code(id="panel-count-display", children="0"),
                dmc.Divider(my="md"),
                dmc.Text("Try these:", size="sm", fw=600),
                dmc.List([
                    dmc.ListItem("Drag tabs to rearrange"),
                    dmc.ListItem("Drag to edges to split"),
                    dmc.ListItem("Click 'Add Panel' button"),
                    dmc.ListItem("Close panels via tab X"),
                ], size="sm"),
            ], gap="xs", p="md")
        ],
        style={"height": "100%"}
    ),
]


# Dynamic Props Control Panel - these update without recreating the component
dynamic_props_panel = dmc.Card([
    dmc.Stack([
        dmc.Group([
            DashIconify(icon="mdi:lightning-bolt", width=20, color="green"),
            dmc.Title("Dynamic Props", order=5),
            dmc.Badge("Live Update", color="green", variant="light", size="sm"),
        ], gap="xs"),
        dmc.Text("These props update instantly without resetting the layout", size="xs", c="dimmed"),

        dmc.SimpleGrid(cols=2, spacing="md", children=[
            dmc.Switch(
                id="prop-locked",
                label="locked",
                description="Prevents resizing panels",
                checked=False,
                persistence=True,
                persistence_type="session",
            ),
            dmc.Switch(
                id="prop-disable-dnd",
                label="disableDnd",
                description="Prevents dragging tabs",
                checked=False,
                persistence=True,
                persistence_type="session",
            ),
            dmc.Switch(
                id="prop-disable-floating",
                label="disableFloatingGroups",
                description="Prevents floating windows",
                checked=False,
                persistence=True,
                persistence_type="session",
            ),
            dmc.Switch(
                id="prop-show-add-btn",
                label="showAddButton",
                description="Show/hide Add Panel button",
                checked=True,
                persistence=True,
                persistence_type="session",
            ),
        ]),

        # Gap slider
        dmc.Text("gap (spacing between split panels)", size="sm", fw=500),
        dmc.Slider(
            id="prop-gap",
            min=0,
            max=20,
            step=1,
            value=0,
            marks=[
                {"value": 0, "label": "0"},
                {"value": 5, "label": "5"},
                {"value": 10, "label": "10"},
                {"value": 20, "label": "20"},
            ],
            mb="md",
            persistence=True,
            persistence_type="session",
        ),

        # Height input
        dmc.Text("height", size="sm", fw=500),
        dmc.TextInput(
            id="prop-height",
            value="500px",
            placeholder="e.g., 500px, 80vh",
            persistence=True,
            persistence_type="session",
        ),
    ], gap="sm")
], withBorder=True, shadow="sm", radius="md", p="md")


# Construction Props Control Panel - these require recreating the component
construction_props_panel = dmc.Card([
    dmc.Stack([
        dmc.Group([
            DashIconify(icon="mdi:cog", width=20, color="orange"),
            dmc.Title("Construction Props", order=5),
            dmc.Badge("Requires Apply", color="orange", variant="light", size="sm"),
        ], gap="xs"),
        dmc.Text("These props require layout reset when changed", size="xs", c="dimmed"),

        dmc.Switch(
            id="prop-hide-borders",
            label="hideBorders",
            description="Hide panel borders",
            checked=False,
            persistence=True,
            persistence_type="session",
        ),

        # Single tab mode
        dmc.Text("singleTabMode", size="sm", fw=500),
        dmc.SegmentedControl(
            id="prop-single-tab-mode",
            data=[
                {"value": "default", "label": "default"},
                {"value": "fullwidth", "label": "fullwidth"},
            ],
            value="default",
            fullWidth=True,
            persistence=True,
            persistence_type="session",
        ),

        dmc.Button(
            "Apply Construction Props",
            id="apply-construction-props",
            leftSection=DashIconify(icon="mdi:refresh"),
            color="orange",
            variant="light",
            fullWidth=True,
            mt="sm",
        ),

        dmc.Alert(
            "Clicking 'Apply' will reset the layout to apply these changes.",
            color="yellow",
            icon=DashIconify(icon="mdi:alert"),
            variant="light",
        ),
    ], gap="sm")
], withBorder=True, shadow="sm", radius="md", p="md")


layout = dmc.Container(
    [
        dmc.Group([
            dmc.Title("DashDockLayout Demo", order=2),
            dmc.Badge("Interactive Props Control", variant="light"),
        ], justify="space-between", mb="md"),

        # Props Control Panels in Accordion
        dmc.Accordion(
            [
                dmc.AccordionItem(
                    [
                        dmc.AccordionControl(
                            dmc.Group([
                                DashIconify(icon="mdi:tune-variant", width=20),
                                "Props Control Panel",
                            ], gap="xs"),
                        ),
                        dmc.AccordionPanel(
                            dmc.SimpleGrid(cols=2, spacing="md", children=[
                                dynamic_props_panel,
                                construction_props_panel,
                            ])
                        ),
                    ],
                    value="props",
                ),
            ],
            value="props",
            mb="md",
        ),

        # Container for DashDockLayout - component is recreated only when construction props change
        dmc.Paper(
            id="dock-container",
            children=[
                DashDockLayout(
                    id="dock-demo",
                    panels=[
                        {"id": "graph-panel", "title": "Chart"},
                        {"id": "table-panel", "title": "Data Table"},
                        {"id": "info-panel", "title": "Info"},
                    ],
                    children=panel_contents,
                    theme="dockview-theme-dark",
                    height="500px",
                    # Dynamic props (default values)
                    locked=False,
                    gap=0,
                    showAddButton=True,
                    # Construction-time props (default values)
                    disableDnd=False,
                    disableFloatingGroups=False,
                    hideBorders=False,
                    singleTabMode="default",
                ),
            ],
            withBorder=True,
            radius="md",
            p="xs",
        ),

        # Current props display
        dmc.Accordion(
            [
                dmc.AccordionItem(
                    [
                        dmc.AccordionControl("Current Props & Layout JSON"),
                        dmc.AccordionPanel([
                            dmc.SimpleGrid(cols=2, spacing="md", children=[
                                dmc.Stack([
                                    dmc.Text("Applied Props:", fw=600, size="sm"),
                                    dmc.Code(
                                        id="current-props-display",
                                        block=True,
                                        children="{}",
                                        style={"maxHeight": "200px", "overflow": "auto"}
                                    ),
                                ], gap="xs"),
                                dmc.Stack([
                                    dmc.Text("Layout JSON:", fw=600, size="sm"),
                                    dmc.Code(
                                        id="layout-json-display",
                                        block=True,
                                        children="{}",
                                        style={"maxHeight": "200px", "overflow": "auto"}
                                    ),
                                ], gap="xs"),
                            ]),
                        ]),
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


# Callback for DYNAMIC props - updates component props directly without recreating
@callback(
    Output("dock-demo", "locked"),
    Output("dock-demo", "gap"),
    Output("dock-demo", "disableDnd"),
    Output("dock-demo", "disableFloatingGroups"),
    Output("dock-demo", "showAddButton"),
    Output("dock-demo", "height"),
    Output("current-props-display", "children"),
    Input("prop-locked", "checked"),
    Input("prop-gap", "value"),
    Input("prop-disable-dnd", "checked"),
    Input("prop-disable-floating", "checked"),
    Input("prop-show-add-btn", "checked"),
    Input("prop-height", "value"),
    State("prop-hide-borders", "checked"),
    State("prop-single-tab-mode", "value"),
    prevent_initial_call=True,  # Prevent initial call to avoid race conditions
)
def update_dynamic_props(locked, gap, disable_dnd, disable_floating, show_add_btn, height,
                         hide_borders, single_tab_mode):
    import json

    # Build props dict for display
    props_dict = {
        "locked": locked or False,
        "gap": gap or 0,
        "disableDnd": disable_dnd or False,
        "disableFloatingGroups": disable_floating or False,
        "showAddButton": show_add_btn if show_add_btn is not None else True,
        "height": height or "500px",
        "hideBorders": hide_borders or False,
        "singleTabMode": single_tab_mode or "default",
    }

    return (
        locked or False,
        gap or 0,
        disable_dnd or False,
        disable_floating or False,
        show_add_btn if show_add_btn is not None else True,
        height or "500px",
        json.dumps(props_dict, indent=2)
    )


# Callback for CONSTRUCTION props - recreates component when Apply button is clicked
@callback(
    Output("dock-container", "children"),
    Input("apply-construction-props", "n_clicks"),
    State("prop-locked", "checked"),
    State("prop-gap", "value"),
    State("prop-show-add-btn", "checked"),
    State("prop-height", "value"),
    State("prop-disable-dnd", "checked"),
    State("prop-disable-floating", "checked"),
    State("prop-hide-borders", "checked"),
    State("prop-single-tab-mode", "value"),
    prevent_initial_call=True,
)
def apply_construction_props(n_clicks, locked, gap, show_add_btn, height,
                              disable_dnd, disable_floating, hide_borders, single_tab_mode):
    if not n_clicks:
        return dash.no_update

    # Recreate component with new construction props
    return DashDockLayout(
        id="dock-demo",
        panels=[
            {"id": "graph-panel", "title": "Chart"},
            {"id": "table-panel", "title": "Data Table"},
            {"id": "info-panel", "title": "Info"},
        ],
        children=panel_contents,
        theme="dockview-theme-dark",
        height=height or "500px",
        locked=locked or False,
        gap=gap or 0,
        showAddButton=show_add_btn if show_add_btn is not None else True,
        disableDnd=disable_dnd or False,
        disableFloatingGroups=disable_floating or False,
        hideBorders=hide_borders or False,
        singleTabMode=single_tab_mode or "default",
    )


@callback(
    Output("active-panel-display", "children"),
    Output("panel-count-display", "children"),
    Output("layout-json-display", "children"),
    Input("dock-demo", "activePanel"),
    Input("dock-demo", "panelCount"),
    Input("dock-demo", "layout"),
    prevent_initial_call=True,
)
def update_info(active_panel, panel_count, layout):
    import json
    json_str = json.dumps(layout, indent=2) if layout else "{}"
    return (
        active_panel or "None",
        str(panel_count or 0),
        json_str
    )
