"""
Themes Demo - Light, dark, Liquid Glass theme switching, and Divider customization
"""
import dash
from dash import html, dcc, callback, Input, Output, State, Patch, clientside_callback, ClientsideFunction
import dash_mantine_components as dmc
from dash_iconify import DashIconify
import plotly.express as px
import plotly.io as pio

from dash_dock_view import DashDockLayout

dash.register_page(__name__, path="/themes", name="Themes", icon="mdi:palette")


# Theme-aware default sash colors
def get_sash_defaults(theme):
    """Return default sash colors based on theme."""
    if "dark" in theme:
        return {
            "color": "rgba(255, 255, 255, 0.08)",
            "hover": "rgba(255, 255, 255, 0.15)",
            "active": "rgba(34, 139, 230, 0.3)",
        }
    else:
        return {
            "color": "rgba(0, 0, 0, 0.06)",
            "hover": "rgba(0, 0, 0, 0.12)",
            "active": "rgba(34, 139, 230, 0.2)",
        }


# Initial defaults for dark theme
INITIAL_DEFAULTS = get_sash_defaults("dark")


# Sample figures with Mantine template support
def create_figure(template="mantine_dark"):
    fig = px.scatter(
        px.data.gapminder().query("year==2007"),
        x="gdpPercap",
        y="lifeExp",
        size="pop",
        color="continent",
        hover_name="country",
        log_x=True,
        size_max=40,
        title="Gapminder 2007",
    )
    fig.update_layout(margin=dict(l=20, r=20, t=40, b=20), template=template)
    return fig


# Panel contents
panel_contents = [
    html.Div(
        id="theme-panel-1",
        children=[dcc.Graph(id="theme-graph-1", figure=create_figure(), style={"height": "100%"})],
        style={"height": "100%"}
    ),
    html.Div(
        id="theme-panel-2",
        children=[
            dmc.Stack([
                dmc.Title("Theme Settings", order=4),
                dmc.Text("The dock layout theme syncs with the app theme.", size="sm", c="dimmed"),
                dmc.Divider(my="md"),
                dmc.Text("Theme Features:", fw=600, size="sm"),
                dmc.List([
                    dmc.ListItem("Light and dark modes"),
                    dmc.ListItem("Liquid Glass glassmorphism effect"),
                    dmc.ListItem("CSS variables for customization"),
                    dmc.ListItem("Backdrop blur & transparency"),
                ], size="sm"),
                dmc.Divider(my="md"),
                dmc.Text("Current Theme:", size="sm", c="dimmed"),
                dmc.Code(id="current-theme-display", children="dockview-theme-liquid-glass-dark"),
            ], p="md")
        ],
        style={"height": "100%"}
    ),
]

layout = dmc.Container(
    [
        dmc.Group([
            dmc.Title("Themes Demo", order=2),
            dmc.Badge("Apple Liquid Glass", variant="gradient", gradient={"from": "grape", "to": "pink"}),
        ], justify="space-between", mb="md"),

        dmc.Alert(
            [
                "Select a theme below to see it in action. ",
                "The Liquid Glass themes feature Apple's WWDC 2025 glassmorphism design with backdrop blur, transparency, and subtle gradients.",
            ],
            title="Theme Switching",
            color="grape",
            icon=DashIconify(icon="mdi:palette-outline"),
            mb="md",
        ),

        # Dynamic style injection for sash customization (stored in dcc.Store, injected via clientside callback)
        dcc.Store(id="dynamic-sash-styles-store", data=""),
        html.Div(id="dynamic-sash-styles-injector", style={"display": "none"}),

        # Theme selector
        dmc.Paper([
            dmc.Text("Select Theme", fw=600, size="sm", mb="xs"),
            dmc.SegmentedControl(
                id="theme-selector",
                data=[
                    {"value": "dockview-theme-light", "label": "Light"},
                    {"value": "dockview-theme-dark", "label": "Dark"},
                    {"value": "dockview-theme-liquid-glass-light", "label": "Glass Light"},
                    {"value": "dockview-theme-liquid-glass-dark", "label": "Glass Dark"},
                ],
                value="dockview-theme-liquid-glass-dark",
                fullWidth=True,
            ),
        ], withBorder=True, radius="md", p="md", mb="md"),

        # Divider Control Panel
        dmc.Accordion([
            dmc.AccordionItem([
                dmc.AccordionControl(
                    dmc.Group([
                        DashIconify(icon="mdi:drag-horizontal-variant", width=20),
                        dmc.Text("Divider Settings", size="sm", fw=500),
                        dmc.Badge("Customize Sash", variant="light", size="xs", color="grape"),
                    ], gap="xs"),
                ),
                dmc.AccordionPanel([
                    # Dimensions section
                    dmc.Text("Sash Width", fw=600, size="sm", mb="xs"),
                    dmc.Slider(
                        id="sash-width",
                        min=2,
                        max=12,
                        step=1,
                        value=4,
                        marks=[
                            {"value": 2, "label": "2px"},
                            {"value": 6, "label": "6px"},
                            {"value": 12, "label": "12px"},
                        ],
                        mb="md",
                    ),

                    # Colors section
                    dmc.Text("Colors", fw=600, size="sm", mb="xs"),
                    dmc.SimpleGrid(cols=3, spacing="sm", mb="md", children=[
                        dmc.ColorInput(
                            id="sash-color",
                            label="Default",
                            format="rgba",
                            value=INITIAL_DEFAULTS["color"],
                            size="xs",
                        ),
                        dmc.ColorInput(
                            id="sash-hover-color",
                            label="Hover",
                            format="rgba",
                            value=INITIAL_DEFAULTS["hover"],
                            size="xs",
                        ),
                        dmc.ColorInput(
                            id="sash-active-color",
                            label="Active",
                            format="rgba",
                            value=INITIAL_DEFAULTS["active"],
                            size="xs",
                        ),
                    ]),

                    # Reset button
                    dmc.Group([
                        dmc.Button(
                            "Reset to Theme Defaults",
                            id="sash-reset",
                            leftSection=DashIconify(icon="mdi:refresh"),
                            variant="subtle",
                            size="xs",
                            color="gray",
                        ),
                        dmc.Text("Tip: Drag the divider between panels to test!", size="xs", c="dimmed", fs="italic"),
                    ], justify="space-between"),
                ]),
            ], value="divider"),
        ], mb="md", variant="contained"),

        # Gradient background container for glass effect demo
        html.Div(
            id="theme-dock-container",
            children=[
                DashDockLayout(
                    id="theme-dock",
                    panels=[
                        {"id": "theme-panel-1", "title": "Chart"},
                        {"id": "theme-panel-2", "title": "Settings"},
                    ],
                    children=panel_contents,
                    theme="dockview-theme-liquid-glass-dark",
                    height="450px",
                    showAddButton=False,
                ),
            ],
            style={
                "background": "linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%)",
                "borderRadius": "16px",
                "padding": "4px",
            }
        ),

        # CSS Variables documentation
        dmc.Title("CSS Variables", order=3, mt="xl", mb="md"),
        dmc.Text(
            "Customize the dock layout appearance using CSS variables. The Liquid Glass themes use rgba() for transparency and backdrop-filter for the blur effect.",
            size="sm",
            c="dimmed",
            mb="md",
        ),

        dmc.SimpleGrid(cols={"base": 1, "md": 2}, spacing="md", children=[
            dmc.Paper([
                dmc.Group([
                    DashIconify(icon="mdi:weather-night", width=20),
                    dmc.Text("Liquid Glass Dark", fw=600, size="sm"),
                ], gap="xs", mb="sm"),
                dmc.Code(
                    block=True,
                    children=""".dockview-theme-liquid-glass-dark {
    --dv-background-color: rgba(30, 30, 30, 0.65);
    --dv-foreground-color: rgba(255, 255, 255, 0.95);
    --dv-separator-border: rgba(255, 255, 255, 0.12);
}

.dockview-theme-liquid-glass-dark .dv-dockview {
    backdrop-filter: blur(16px) saturate(180%);
    -webkit-backdrop-filter: blur(16px) saturate(180%);
    border-radius: 12px;
}""",
                    style={"fontSize": "11px"}
                ),
            ], withBorder=True, radius="md", p="md"),

            dmc.Paper([
                dmc.Group([
                    DashIconify(icon="mdi:white-balance-sunny", width=20),
                    dmc.Text("Liquid Glass Light", fw=600, size="sm"),
                ], gap="xs", mb="sm"),
                dmc.Code(
                    block=True,
                    children=""".dockview-theme-liquid-glass-light {
    --dv-background-color: rgba(255, 255, 255, 0.7);
    --dv-foreground-color: rgba(0, 0, 0, 0.85);
    --dv-separator-border: rgba(0, 0, 0, 0.1);
}

.dockview-theme-liquid-glass-light .dv-dockview {
    backdrop-filter: blur(12px) saturate(150%);
    -webkit-backdrop-filter: blur(12px) saturate(150%);
    border-radius: 12px;
}""",
                    style={"fontSize": "11px"}
                ),
            ], withBorder=True, radius="md", p="md"),
        ]),

        # Key properties table
        dmc.Title("Key Glass Properties", order=4, mt="xl", mb="md"),
        dmc.Table(
            striped=True,
            highlightOnHover=True,
            withTableBorder=True,
            withColumnBorders=True,
            data={
                "head": ["Property", "Purpose", "Example Value"],
                "body": [
                    ["backdrop-filter", "Frosted blur effect", "blur(16px) saturate(180%)"],
                    ["background", "Transparency", "rgba(30, 30, 30, 0.65)"],
                    ["border", "Edge definition", "1px solid rgba(255, 255, 255, 0.12)"],
                    ["border-radius", "Rounded corners", "12px"],
                    ["box-shadow", "Depth + inner glow", "0 8px 32px rgba(0,0,0,0.5)"],
                ],
            },
        ),
    ],
    size="xl",
    py="md",
)


# Callback to switch themes
@callback(
    Output("theme-dock", "theme"),
    Output("theme-dock-container", "style"),
    Output("current-theme-display", "children"),
    Input("theme-selector", "value"),
)
def update_theme(theme):
    # Show gradient background for glass themes to showcase transparency
    if "liquid-glass" in theme:
        bg_style = {
            "background": "linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%)",
            "borderRadius": "16px",
            "padding": "4px",
        }
    else:
        # Solid background for standard themes
        bg_style = {
            "background": "#1e1e1e" if "dark" in theme else "#f5f5f5",
            "borderRadius": "8px",
            "padding": "4px",
        }
    return theme, bg_style, theme


# Update graph template based on selected theme
@callback(
    Output("theme-graph-1", "figure", allow_duplicate=True),
    Input("theme-selector", "value"),
    prevent_initial_call=True,
)
def update_graph_theme(theme):
    # Use dark template for dark themes
    is_dark = "dark" in theme
    template = pio.templates["mantine_dark"] if is_dark else pio.templates["mantine_light"]
    patched_fig = Patch()
    patched_fig["layout"]["template"] = template
    return patched_fig


# ============================================================================
# SASH / DIVIDER CUSTOMIZATION CALLBACKS
# ============================================================================

@callback(
    Output("dynamic-sash-styles-store", "data"),
    Input("sash-width", "value"),
    Input("sash-color", "value"),
    Input("sash-hover-color", "value"),
    Input("sash-active-color", "value"),
)
def update_sash_styles(width, color, hover_color, active_color):
    """Generate dynamic CSS for sash customization."""
    width = width or 4

    css = f"""
    /* Dynamic Sash Styles - Generated by Divider Control Panel */
    #theme-dock .dv-sash {{
        min-width: {width}px !important;
        min-height: {width}px !important;
        {f'background-color: {color} !important;' if color else ''}
    }}

    #theme-dock .dv-sash:hover {{
        {f'background-color: {hover_color} !important;' if hover_color else ''}
    }}

    #theme-dock .dv-sash:active {{
        {f'background-color: {active_color} !important;' if active_color else ''}
    }}
    """
    return css


# Clientside callback to inject the dynamic CSS into the document
clientside_callback(
    """
    function(css) {
        // Find or create the dynamic style element
        let styleEl = document.getElementById('dynamic-sash-styles');
        if (!styleEl) {
            styleEl = document.createElement('style');
            styleEl.id = 'dynamic-sash-styles';
            document.head.appendChild(styleEl);
        }
        styleEl.textContent = css || '';
        return '';
    }
    """,
    Output("dynamic-sash-styles-injector", "children"),
    Input("dynamic-sash-styles-store", "data"),
)


@callback(
    Output("sash-color", "value"),
    Output("sash-hover-color", "value"),
    Output("sash-active-color", "value"),
    Output("sash-width", "value"),
    Input("sash-reset", "n_clicks"),
    State("theme-selector", "value"),
    prevent_initial_call=True,
)
def reset_sash_to_defaults(n_clicks, theme):
    """Reset all sash controls to theme-aware defaults."""
    if not n_clicks:
        return dash.no_update

    defaults = get_sash_defaults(theme)
    return (
        defaults["color"],
        defaults["hover"],
        defaults["active"],
        4,   # width
    )


@callback(
    Output("sash-color", "value", allow_duplicate=True),
    Output("sash-hover-color", "value", allow_duplicate=True),
    Output("sash-active-color", "value", allow_duplicate=True),
    Input("theme-selector", "value"),
    prevent_initial_call=True,
)
def update_sash_colors_on_theme_change(theme):
    """Update sash color defaults when theme changes."""
    defaults = get_sash_defaults(theme)
    return (
        defaults["color"],
        defaults["hover"],
        defaults["active"],
    )
