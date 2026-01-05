# Dash Dock View - Usage Guide

A comprehensive guide to building professional docking layouts in Dash applications.

---

## Table of Contents

1. [Quick Start](#quick-start)
2. [Component Overview](#component-overview)
3. [DashDockLayout](#dashdocklayout)
4. [DashGridLayout](#dashgridlayout)
5. [DashSplitLayout](#dashsplitlayout)
6. [DashPaneLayout](#dashpanelayout)
7. [Theming](#theming)
8. [Layout Persistence](#layout-persistence)
9. [Dynamic Panel Management](#dynamic-panel-management)
10. [Programmatic Tab Switching](#programmatic-tab-switching)
11. [Callbacks & Events](#callbacks--events)
12. [CSS Customization](#css-customization)
13. [Best Practices](#best-practices)
14. [Common Patterns](#common-patterns)
15. [Troubleshooting](#troubleshooting)

---

## Quick Start

### Installation

```bash
pip install dash-dock-view
```

### Minimal Example

```python
from dash import Dash, html
from dash_dock_view import DashDockLayout

app = Dash(__name__)

app.layout = DashDockLayout(
    id="my-dock",
    panels=[
        {"id": "panel-1", "title": "First Panel"},
        {"id": "panel-2", "title": "Second Panel"},
    ],
    children=[
        html.Div(id="panel-1", children="Content for Panel 1"),
        html.Div(id="panel-2", children="Content for Panel 2"),
    ],
    theme="dockview-theme-dark",
    height="600px",
)

if __name__ == "__main__":
    app.run_server(debug=True)
```

**Key Rule:** Each child's `id` must match a panel's `id` for proper rendering.

---

## Component Overview

| Component | Best For | Key Feature |
|-----------|----------|-------------|
| `DashDockLayout` | Complex dashboards | Tabs, floating panels, full drag-and-drop |
| `DashGridLayout` | Structured layouts | Proportional grid with constraints |
| `DashSplitLayout` | Simple splits | Lightweight horizontal/vertical splits |
| `DashPaneLayout` | Collapsible sections | Accordion-style expandable panes |

---

## DashDockLayout

The most feature-rich component for building IDE-like or dashboard interfaces.

### Basic Usage

```python
from dash import html, dcc
from dash_dock_view import DashDockLayout
import plotly.express as px

# Create content for each panel
panel_contents = [
    html.Div(
        id="chart-panel",
        children=[
            dcc.Graph(figure=px.scatter(px.data.iris(), x="sepal_width", y="sepal_length"))
        ],
        style={"height": "100%"}
    ),
    html.Div(
        id="data-panel",
        children=[html.H3("Data Panel"), html.P("Your data content here")],
        style={"padding": "1rem"}
    ),
    html.Div(
        id="controls-panel",
        children=[html.H3("Controls"), html.Button("Action", id="action-btn")],
        style={"padding": "1rem"}
    ),
]

layout = DashDockLayout(
    id="main-dock",
    panels=[
        {"id": "chart-panel", "title": "Visualization"},
        {"id": "data-panel", "title": "Data"},
        {"id": "controls-panel", "title": "Controls"},
    ],
    children=panel_contents,
    theme="dockview-theme-liquid-glass-dark",
    height="80vh",
    gap=4,
    showAddButton=False,
)
```

### Panel Options (v0.0.3+)

Each panel in the `panels` array supports these properties:

```python
panels=[
    {
        "id": "sidebar",           # Required: unique identifier
        "title": "Sidebar",        # Tab display title
        "position": "left",        # 'left', 'right', 'top', 'bottom', 'center'
        "size": 300,               # Initial size in pixels
        "visible": True,           # Whether visible on load
        "active": False,           # Whether active/focused on load
    },
]
```

**Position Behavior:**
- Panels with the same `position` become **tabs** in the same group
- Positions are created in order: left → top → center → bottom → right
- Default position is `'center'`

### All Props Reference

| Prop | Type | Default | Description |
|------|------|---------|-------------|
| `id` | string | **Required** | Unique component ID |
| `children` | node | None | Dash components (IDs must match panel IDs) |
| `panels` | list | `[]` | Panel definitions with positioning options |
| `initialLayout` | dict | None | Dockview JSON layout for complex layouts |
| `theme` | string | `"dockview-theme-light"` | Theme class name |
| `height` | string | `"600px"` | Container height (CSS value) |
| `locked` | bool | `False` | Prevent all layout modifications |
| `gap` | int | `0` | Pixel gap between groups |
| `showAddButton` | bool | `True` | Show "Add Panel" button |
| `disableDnd` | bool | `False` | Disable drag-and-drop |
| `disableFloatingGroups` | bool | `False` | Disable floating/popout panels |
| `hideBorders` | bool | `False` | Hide panel borders |
| `hideCloseButtons` | bool | `False` | Hide close buttons on all tabs (v0.0.4+) |
| `singleTabMode` | string | `"default"` | `"default"` or `"fullwidth"` |

### Output Props (Read-Only)

| Prop | Type | Description |
|------|------|-------------|
| `activePanel` | string | Currently focused panel ID |
| `layout` | dict | Serialized layout JSON |
| `panelCount` | int | Number of panels |
| `panelAdded` | dict | `{id, title, timestamp}` of last added panel |
| `panelRemoved` | dict | `{id, title, timestamp}` of last removed panel |

### Trigger Props (Actions)

| Prop | Type | Description |
|------|------|-------------|
| `loadLayoutTrigger` | dict | `{layout: dict, timestamp: float}` |
| `addPanelTrigger` | dict | `{id, title, position?, size?}` (v0.0.4+: positioning support) |
| `removePanelTrigger` | string | Panel ID to remove |
| `clearTrigger` | bool | Clear all panels when `True` |
| `activatePanelTrigger` | string/dict | `{panelId: str, timestamp: float}` - Switch to panel |

---

## DashGridLayout

Grid-based layout with proportional sizing and constraints.

```python
from dash_dock_view import DashGridLayout

layout = DashGridLayout(
    id="grid-layout",
    panels=[
        {"id": "left-panel", "size": 300, "minimumWidth": 200, "maximumWidth": 500},
        {"id": "center-panel", "size": 500},
        {"id": "right-panel", "size": 200, "minimumWidth": 150},
    ],
    children=[
        html.Div(id="left-panel", children="Left sidebar"),
        html.Div(id="center-panel", children="Main content"),
        html.Div(id="right-panel", children="Right sidebar"),
    ],
    orientation="horizontal",  # or "vertical"
    proportionalLayout=True,
    theme="dockview-theme-dark",
    height="600px",
)
```

### Panel Options

```python
{
    "id": "panel-id",           # Required: matches child id
    "size": 200,                # Initial size in pixels
    "minimumWidth": 100,        # Minimum width constraint
    "maximumWidth": 500,        # Maximum width constraint
    "minimumHeight": 100,       # Minimum height constraint
    "maximumHeight": 400,       # Maximum height constraint
}
```

---

## DashSplitLayout

Lightweight split panel system.

```python
from dash_dock_view import DashSplitLayout

layout = DashSplitLayout(
    id="split-layout",
    panels=[
        {"id": "top", "size": 200, "minimumSize": 100},
        {"id": "bottom", "size": 400},
    ],
    children=[
        html.Div(id="top", children="Top panel"),
        html.Div(id="bottom", children="Bottom panel"),
    ],
    orientation="vertical",
    proportionalLayout=True,
    height="600px",
)
```

---

## DashPaneLayout

Accordion-style collapsible panes.

```python
from dash_dock_view import DashPaneLayout

layout = DashPaneLayout(
    id="pane-layout",
    panels=[
        {"id": "section-1", "title": "Settings", "isExpanded": True},
        {"id": "section-2", "title": "Advanced", "isExpanded": False},
        {"id": "section-3", "title": "About", "isExpanded": False},
    ],
    children=[
        html.Div(id="section-1", children="Settings content..."),
        html.Div(id="section-2", children="Advanced options..."),
        html.Div(id="section-3", children="About this app..."),
    ],
    disableDnd=False,  # Allow reordering by drag
    height="500px",
)
```

---

## Theming

### Available Themes

```python
# Classic themes
theme="dockview-theme-light"
theme="dockview-theme-dark"

# Apple Liquid Glass themes (glassmorphism)
theme="dockview-theme-liquid-glass-light"
theme="dockview-theme-liquid-glass-dark"
```

### Liquid Glass Effect

For the glass effect to be visible, place the dock on a gradient or image background:

```python
html.Div(
    children=[
        DashDockLayout(
            id="dock",
            theme="dockview-theme-liquid-glass-dark",
            ...
        )
    ],
    style={
        "background": "linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%)",
        "borderRadius": "16px",
        "padding": "4px",
    }
)
```

### Theme Switching Callback

```python
@callback(
    Output("dock", "theme"),
    Input("theme-toggle", "checked"),
)
def switch_theme(is_dark):
    if is_dark:
        return "dockview-theme-liquid-glass-dark"
    return "dockview-theme-liquid-glass-light"
```

---

## Layout Persistence

### Save Layout

```python
from dash import dcc, callback, Input, Output, State

# Add a store component
dcc.Store(id="saved-layout", storage_type="local")

@callback(
    Output("saved-layout", "data"),
    Input("save-button", "n_clicks"),
    State("dock", "layout"),
    prevent_initial_call=True,
)
def save_layout(n_clicks, layout):
    return layout
```

### Load Layout

```python
import time

@callback(
    Output("dock", "loadLayoutTrigger"),
    Input("load-button", "n_clicks"),
    State("saved-layout", "data"),
    prevent_initial_call=True,
)
def load_layout(n_clicks, saved_layout):
    if saved_layout:
        # Timestamp ensures React sees it as a new value
        return {"layout": saved_layout, "timestamp": time.time()}
    return dash.no_update
```

### Auto-Load on Page Load

```python
@callback(
    Output("dock", "savedLayout"),
    Input("saved-layout", "data"),
)
def auto_load(saved_layout):
    if saved_layout:
        return saved_layout
    return dash.no_update
```

---

## Dynamic Panel Management

### Add Panel Dynamically

```python
@callback(
    Output("dock", "addPanelTrigger"),
    Input("add-panel-btn", "n_clicks"),
    prevent_initial_call=True,
)
def add_panel(n_clicks):
    return {
        "id": f"dynamic-panel-{n_clicks}",
        "title": f"Panel {n_clicks}",
    }
```

### Add Panel with Positioning (v0.0.4+)

Add panels relative to existing panels with precise positioning:

```python
@callback(
    Output("dock", "addPanelTrigger"),
    Input("show-console-btn", "n_clicks"),
    prevent_initial_call=True,
)
def show_console(n_clicks):
    return {
        "id": "console",
        "title": "Console",
        "position": {
            "referencePanel": "main-editor",  # Panel to position relative to
            "direction": "below"              # 'below', 'above', 'left', 'right', 'within'
        },
        "size": 200,       # Height for below/above, width for left/right
        "timestamp": time.time()  # Ensure repeated triggers work
    }
```

**Direction Options:**
- `"below"` - Add below the reference panel
- `"above"` - Add above the reference panel
- `"left"` - Add to the left of the reference panel
- `"right"` - Add to the right of the reference panel
- `"within"` - Add as a tab in the same group as the reference panel

### Remove Panel

```python
@callback(
    Output("dock", "removePanelTrigger"),
    Input("remove-btn", "n_clicks"),
    State("panel-id-input", "value"),
    prevent_initial_call=True,
)
def remove_panel(n_clicks, panel_id):
    return panel_id
```

### Clear All Panels

```python
@callback(
    Output("dock", "clearTrigger"),
    Input("clear-all-btn", "n_clicks"),
    prevent_initial_call=True,
)
def clear_all(n_clicks):
    return True
```

---

## Programmatic Tab Switching

Switch to a specific panel/tab programmatically using `activatePanelTrigger`.

### Basic Usage

```python
import time

@callback(
    Output("dock", "activatePanelTrigger"),
    Input("switch-btn", "n_clicks"),
    prevent_initial_call=True,
)
def switch_to_panel(n_clicks):
    return {"panelId": "target-panel-id", "timestamp": time.time()}
```

### Multiple Tab Buttons

```python
@callback(
    Output("dock", "activatePanelTrigger"),
    Input("btn-home", "n_clicks"),
    Input("btn-settings", "n_clicks"),
    Input("btn-data", "n_clicks"),
    prevent_initial_call=True,
)
def switch_tab(home_clicks, settings_clicks, data_clicks):
    ctx = dash.callback_context
    if not ctx.triggered:
        return dash.no_update

    button_id = ctx.triggered[0]["prop_id"].split(".")[0]

    panel_map = {
        "btn-home": "panel-home",
        "btn-settings": "panel-settings",
        "btn-data": "panel-data",
    }

    panel_id = panel_map.get(button_id)
    if panel_id:
        return {"panelId": panel_id, "timestamp": time.time()}

    return dash.no_update
```

### Why Use Timestamp?

The timestamp ensures React sees each activation as a new value, even when activating the same panel repeatedly:

```python
# Without timestamp - second click to same panel won't work
return "panel-id"

# With timestamp - always works
return {"panelId": "panel-id", "timestamp": time.time()}
```

### Track Active Panel

```python
@callback(
    Output("active-display", "children"),
    Input("dock", "activePanel"),
)
def show_active(panel_id):
    return f"Active: {panel_id or 'None'}"
```

---

## Callbacks & Events

### Track Active Panel

```python
@callback(
    Output("active-panel-display", "children"),
    Input("dock", "activePanel"),
)
def show_active(panel_id):
    return f"Active: {panel_id or 'None'}"
```

### Track Panel Count

```python
@callback(
    Output("panel-count-display", "children"),
    Input("dock", "panelCount"),
)
def show_count(count):
    return f"Panels: {count}"
```

### React to Panel Events

```python
@callback(
    Output("notification", "children"),
    Input("dock", "panelAdded"),
    Input("dock", "panelRemoved"),
)
def notify_changes(added, removed):
    ctx = dash.callback_context
    if not ctx.triggered:
        return ""

    trigger = ctx.triggered[0]["prop_id"]
    if "panelAdded" in trigger and added:
        return f"Added: {added['title']}"
    elif "panelRemoved" in trigger and removed:
        return f"Removed: {removed['title']}"
    return ""
```

---

## CSS Customization

### Override Theme Variables

```css
/* In your assets/custom.css */

.dockview-theme-dark {
    --dv-background-color: #1a1a2e;
    --dv-foreground-color: #eaeaea;
    --dv-separator-border: #16213e;
    --dv-activegroup-visiblepanel-tab-background-color: #0f3460;
}
```

### Customize Sash (Resize Handles)

```css
/* Make sashes more visible */
.dockview-theme-dark .dv-sash {
    background-color: rgba(255, 255, 255, 0.15);
}

.dockview-theme-dark .dv-sash:hover {
    background-color: rgba(100, 150, 255, 0.3);
}

/* Hide the handle indicator */
.dv-sash::after {
    display: none;
}
```

### Dynamic CSS via Callback

```python
from dash import clientside_callback

# Store CSS string
dcc.Store(id="custom-css-store")

# Inject CSS dynamically
clientside_callback(
    """
    function(css) {
        let el = document.getElementById('dynamic-styles');
        if (!el) {
            el = document.createElement('style');
            el.id = 'dynamic-styles';
            document.head.appendChild(el);
        }
        el.textContent = css || '';
        return '';
    }
    """,
    Output("css-injector", "children"),
    Input("custom-css-store", "data"),
)
```

---

## Best Practices

### 1. Always Match IDs

```python
# Correct - IDs match
panels=[{"id": "my-panel", "title": "Panel"}]
children=[html.Div(id="my-panel", children="Content")]

# Wrong - IDs don't match
panels=[{"id": "my-panel", "title": "Panel"}]
children=[html.Div(id="different-id", children="Content")]  # Won't render!
```

### 2. Use 100% Height for Panel Content

```python
html.Div(
    id="chart-panel",
    children=[dcc.Graph(figure=fig, style={"height": "100%"})],
    style={"height": "100%"}  # Important!
)
```

### 3. Separate Dynamic vs Construction Props

```python
# Dynamic props - update anytime
@callback(
    Output("dock", "locked"),
    Output("dock", "gap"),
    Input("controls", "value"),
)
def update_dynamic(values):
    return values["locked"], values["gap"]

# Construction props - recreate component
@callback(
    Output("dock-container", "children"),
    Input("apply-btn", "n_clicks"),
    State("hide-borders", "checked"),
)
def recreate_dock(n_clicks, hide_borders):
    return DashDockLayout(
        id="dock",
        hideBorders=hide_borders,  # Requires recreation
        ...
    )
```

### 4. Use Timestamps for Triggers

```python
# Always include timestamp to ensure React sees changes
return {"layout": saved_layout, "timestamp": time.time()}
```

### 5. Prevent Initial Call for Actions

```python
@callback(
    Output("dock", "clearTrigger"),
    Input("clear-btn", "n_clicks"),
    prevent_initial_call=True,  # Important!
)
def clear(n):
    return True
```

---

## Common Patterns

### Prevent Tab Closing (v0.0.4+)

Use `hideCloseButtons=True` to prevent users from closing tabs:

```python
DashDockLayout(
    id="dock",
    panels=[...],
    children=[...],
    hideCloseButtons=True,  # No close (X) buttons on tabs
    showAddButton=False,    # Also hide "Add Panel" button
)
```

Users can still:
- Drag tabs to rearrange
- Drop tabs to create splits
- Switch between tabs

Users cannot:
- Close tabs with the X button
- Remove panels (unless you provide a callback)

### IDE-Style Layout (v0.0.3+)

```python
DashDockLayout(
    id="ide-dock",
    panels=[
        # Left sidebar with two tabs
        {"id": "file-tree", "title": "Explorer", "position": "left", "size": 250},
        {"id": "search", "title": "Search", "position": "left"},

        # Main editor area (active on load)
        {"id": "editor", "title": "Editor", "position": "center", "active": True},

        # Bottom panel with tabs
        {"id": "terminal", "title": "Terminal", "position": "bottom", "size": 200},
        {"id": "output", "title": "Output", "position": "bottom"},
        {"id": "problems", "title": "Problems", "position": "bottom"},
    ],
    children=[...],  # Components with matching IDs
    theme="dockview-theme-liquid-glass-dark",
    gap=4,
    showAddButton=False,
)
```

This creates a VS Code-style layout:
- **Left (250px)**: Explorer + Search tabs
- **Center**: Editor (active on load)
- **Bottom (200px)**: Terminal + Output + Problems tabs

### Dashboard with Sidebar

```python
DashGridLayout(
    id="dashboard",
    panels=[
        {"id": "sidebar", "size": 250, "minimumWidth": 200, "maximumWidth": 350},
        {"id": "main", "size": 800},
    ],
    orientation="horizontal",
    children=[sidebar_content, main_content],
)
```

### Settings Panel

```python
DashPaneLayout(
    id="settings",
    panels=[
        {"id": "general", "title": "General", "isExpanded": True},
        {"id": "appearance", "title": "Appearance", "isExpanded": False},
        {"id": "advanced", "title": "Advanced", "isExpanded": False},
    ],
    children=[general_form, appearance_form, advanced_form],
    height="100%",
)
```

---

## Troubleshooting

### Panel Content Not Showing

**Cause:** Child ID doesn't match panel ID.

```python
# Check that IDs match exactly
panels=[{"id": "panel-1", ...}]
children=[html.Div(id="panel-1", ...)]  # Must be "panel-1"
```

### Layout Not Persisting

**Cause:** Missing timestamp in `loadLayoutTrigger`.

```python
# Always include timestamp
return {"layout": saved, "timestamp": time.time()}
```

### Glassmorphism Not Visible

**Cause:** No background behind the dock component.

```python
# Add a gradient or image background
html.Div(
    children=[DashDockLayout(theme="dockview-theme-liquid-glass-dark", ...)],
    style={"background": "linear-gradient(...)"}
)
```

### Props Not Updating

**Cause:** Using construction-time props expecting dynamic updates.

```python
# These require component recreation:
# - disableDnd, disableFloatingGroups, hideBorders, singleTabMode

# Recreate the component to change them
Output("container", "children") -> return DashDockLayout(...)
```

### Graphs Not Resizing

**Cause:** Missing `style={"height": "100%"}` on Graph component.

```python
dcc.Graph(
    figure=fig,
    style={"height": "100%"},  # Add this
    config={"responsive": True}  # Optional
)
```

---

## Resources

- [Dockview Documentation](https://dockview.dev/)
- [Dash Documentation](https://dash.plotly.com/)
- [Dash Mantine Components](https://dash-mantine-components.com/)

---

## Support

For issues and feature requests, please open an issue on GitHub.

**Author:** Pip Install Python
**License:** MIT
**Version:** 1.0.0
