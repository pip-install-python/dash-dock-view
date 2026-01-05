"""
Home page - Overview of dash_dock_view
"""
import dash
from dash import html
import dash_mantine_components as dmc
from dash_iconify import DashIconify

dash.register_page(__name__, path="/", name="Home", icon="radix-icons:home")

# Feature cards
features = [
    {
        "icon": "mdi:dock-window",
        "title": "DashDockLayout",
        "description": "Full-featured docking system with tabs, floating panels, and popout windows.",
        "link": "/dockview"
    },
    {
        "icon": "mdi:grid",
        "title": "DashGridLayout",
        "description": "Grid-based resizable panel system for structured layouts.",
        "link": "/gridview"
    },
    {
        "icon": "mdi:arrow-split-vertical",
        "title": "DashSplitLayout",
        "description": "Simple split panel layout with horizontal or vertical orientation.",
        "link": "/splitview"
    },
    {
        "icon": "mdi:format-list-bulleted",
        "title": "DashPaneLayout",
        "description": "Collapsible accordion-style panes for organized content.",
        "link": "/paneview"
    },
]


def create_feature_card(feature):
    return dmc.Card(
        [
            dmc.Group([
                DashIconify(icon=feature["icon"], width=40, color="var(--mantine-color-blue-6)"),
                dmc.Text(feature["title"], fw=600, size="lg"),
            ], gap="sm"),
            dmc.Text(feature["description"], size="sm", c="dimmed", mt="sm"),
            dmc.Anchor(
                dmc.Button("View Demo", variant="light", mt="md"),
                href=feature["link"],
            ),
        ],
        withBorder=True,
        shadow="sm",
        radius="md",
        p="lg",
    )


layout = dmc.Container(
    [
        # Hero section
        dmc.Stack(
            [
                dmc.Group([
                    DashIconify(icon="mdi:dock-window", width=64, color="var(--mantine-color-blue-6)"),
                    dmc.Stack([
                        dmc.Title("dash_dock_view", order=1),
                        dmc.Text(
                            "A flexible docking layout system for Dash applications",
                            size="xl",
                            c="dimmed"
                        ),
                    ], gap=0),
                ], gap="lg"),
                dmc.Divider(my="lg"),
                dmc.Text(
                    "Build complex, resizable, and rearrangeable panel layouts with ease. "
                    "Powered by dockview-core, this library provides 4 different layout components "
                    "to suit your needs.",
                    size="md",
                ),
            ],
            gap="md",
            mb="xl",
        ),

        # Features grid
        dmc.Title("Layout Components", order=2, mb="md"),
        dmc.SimpleGrid(
            [create_feature_card(f) for f in features],
            cols={"base": 1, "sm": 2},
            spacing="lg",
            mb="xl",
        ),

        # Key features
        dmc.Title("Key Features", order=2, mb="md"),
        dmc.List(
            [
                dmc.ListItem("Drag & drop panels between groups"),
                dmc.ListItem("Floating and popout windows"),
                dmc.ListItem("Layout serialization and persistence"),
                dmc.ListItem("Light and dark theme support"),
                dmc.ListItem("Render any Dash component inside panels"),
                dmc.ListItem("Essential callbacks for panel events"),
            ],
            icon=DashIconify(icon="radix-icons:check", width=16, color="green"),
        ),
    ],
    size="lg",
    py="xl",
)
