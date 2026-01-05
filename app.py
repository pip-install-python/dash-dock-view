"""
dash_dock_view - Example Application with Dash Pages

This application demonstrates all 4 dockview layout components:
- DashDockLayout: Tabbed docking with floating/popout
- DashGridLayout: Grid-based resizable panels
- DashSplitLayout: Simple split panels
- DashPaneLayout: Collapsible panes (accordion)
"""
import dash
from dash import Dash, html, dcc, clientside_callback, Input, Output, _dash_renderer
import dash_mantine_components as dmc
from dash_iconify import DashIconify

# Set React version for DMC compatibility
_dash_renderer._set_react_version("18.2.0")

# Register Mantine figure templates for Plotly
dmc.add_figure_templates(default="mantine_dark")

# Initialize the app with pages
app = Dash(
    __name__,
    use_pages=True,
    pages_folder='pages',
    suppress_callback_exceptions=True,
    external_stylesheets=[
        "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap"
    ]
)

# Theme toggle switch - default to True (dark mode)
theme_toggle = dmc.Switch(
    offLabel=DashIconify(icon="radix-icons:sun", width=15, color=dmc.DEFAULT_THEME["colors"]["yellow"][8]),
    onLabel=DashIconify(icon="radix-icons:moon", width=15, color=dmc.DEFAULT_THEME["colors"]["yellow"][6]),
    id="color-scheme-switch",
    persistence=True,
    persistence_type="local",
    checked=True,  # Default to dark mode
    color="grey",
    size="lg",
)

# Navigation links
def create_nav_link(page):
    return dmc.NavLink(
        label=page.get("name", page["path"]),
        href=page["path"],
        leftSection=DashIconify(
            icon=page.get("icon", "radix-icons:dashboard"),
            width=20
        ),
    )

# Header component
header = dmc.Group(
    [
        dmc.Group([
            DashIconify(icon="mdi:dock-window", width=32, color="var(--mantine-color-blue-6)"),
            dmc.Title("dash_dock_view", order=3),
        ], gap="xs"),
        dmc.Group([
            dmc.Text("Theme:", size="sm"),
            theme_toggle,
        ], gap="xs"),
    ],
    justify="space-between",
    style={"padding": "1rem", "borderBottom": "1px solid var(--mantine-color-gray-3)"}
)

# Sidebar with navigation
sidebar = dmc.Stack(
    [
        dmc.Text("Examples", fw=600, size="sm", c="dimmed", mb="xs"),
        dmc.Stack(
            id="nav-links",
            gap="xs",
        ),
    ],
    style={
        "width": "250px",
        "padding": "1rem",
        "borderRight": "1px solid var(--mantine-color-gray-3)",
        "height": "calc(100vh - 70px)",
        "overflowY": "auto",
    }
)

# Main layout
app.layout = dmc.MantineProvider(
    [
        dcc.Store(id="theme-store", storage_type="local", data="dark"),
        dcc.Location(id="url", refresh=False),
        header,
        dmc.Group(
            [
                sidebar,
                html.Div(
                    dash.page_container,
                    style={"flex": 1, "padding": "1rem", "overflowY": "auto", "height": "calc(100vh - 70px)"}
                ),
            ],
            align="stretch",
            gap=0,
            style={"height": "calc(100vh - 70px)"}
        ),
    ],
    id="mantine-provider",
    forceColorScheme="dark",  # Default to dark
)


# Clientside callback to toggle theme - fires on switch change AND url change for page navigation
clientside_callback(
    """
    (switchOn, url) => {
        const theme = switchOn ? 'dark' : 'light';
        const oppositeTheme = switchOn ? 'light' : 'dark';
        document.documentElement.setAttribute('data-mantine-color-scheme', theme);

        // Use setTimeout to ensure dockview components have rendered
        const syncDockviewTheme = () => {
            // Handle standard dockview themes
            document.querySelectorAll('.dockview-theme-light, .dockview-theme-dark').forEach(el => {
                el.classList.remove('dockview-theme-light', 'dockview-theme-dark');
                el.classList.add('dockview-theme-' + theme);
            });

            // Handle liquid-glass themes
            document.querySelectorAll('.dockview-theme-liquid-glass-light, .dockview-theme-liquid-glass-dark').forEach(el => {
                el.classList.remove('dockview-theme-liquid-glass-light', 'dockview-theme-liquid-glass-dark');
                el.classList.add('dockview-theme-liquid-glass-' + theme);
            });
        };

        // Sync immediately and after a short delay (for newly rendered components)
        syncDockviewTheme();
        setTimeout(syncDockviewTheme, 100);
        setTimeout(syncDockviewTheme, 300);

        return [theme, theme];
    }
    """,
    Output("theme-store", "data"),
    Output("mantine-provider", "forceColorScheme"),
    Input("color-scheme-switch", "checked"),
    Input("url", "pathname"),
)


# Generate navigation links from registered pages
@app.callback(
    Output("nav-links", "children"),
    Input("color-scheme-switch", "id"),  # Just to trigger on load
)
def update_nav_links(_):
    return [
        create_nav_link(page)
        for page in dash.page_registry.values()
    ]


if __name__ == "__main__":
    app.run(debug=True, port=8027)
