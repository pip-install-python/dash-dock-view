# AUTO GENERATED FILE - DO NOT EDIT

export dashdocklayout

"""
    dashdocklayout(;kwargs...)
    dashdocklayout(children::Any;kwargs...)
    dashdocklayout(children_maker::Function;kwargs...)


A DashDockLayout component.
DashDockLayout is a component that provides a flexible docking system for Dash applications,
allowing users to create, resize, and rearrange panels in a window manager style interface.
Supports floating groups, layout persistence, and renders Dash components inside panels.

Panel positioning options:
- position: 'left' | 'right' | 'top' | 'bottom' | 'center' (default: 'center')
- size: number (pixels for positioned panels)
- visible: boolean (default: true)
- active: boolean (set as initially active panel)
Keyword arguments:
- `children` (a list of or a singular dash component, string or number; optional): Dash components to render in panels. Each child should have an id matching a panel id.
- `id` (String; required): The ID used to identify this component in Dash callbacks.
- `activatePanelTrigger` (optional): Trigger to activate/switch to a specific panel tab.
Set to {panelId: string, timestamp?: number} to activate that panel.
The timestamp ensures React sees repeated activations as new values.. activatePanelTrigger has the following type: String | lists containing elements 'panelId', 'timestamp'.
Those elements have the following types:
  - `panelId` (String; required)
  - `timestamp` (Real; optional)
- `activePanel` (String; optional): Currently active panel ID (read-only, updated by component)
- `addPanelTrigger` (optional): Trigger to add a panel. Set to {id, title} to add a new panel.
Supports position for placing relative to existing panels:
- position: {referencePanel: 'panel-id', direction: 'below'|'above'|'left'|'right'|'within'}
- size: Initial size in pixels (height for above/below, width for left/right). addPanelTrigger has the following type: lists containing elements 'id', 'title', 'component', 'position', 'size'.
Those elements have the following types:
  - `id` (String; required)
  - `title` (String; optional)
  - `component` (String; optional)
  - `position` (optional): . position has the following type: lists containing elements 'referencePanel', 'direction'.
Those elements have the following types:
  - `referencePanel` (String; required)
  - `direction` (a value equal to: 'left', 'right', 'above', 'below', 'within'; optional)
  - `size` (Real; optional)
- `clearTrigger` (Bool; optional): Set to true to clear all panels
- `disableDnd` (Bool; optional): Disable drag-and-drop functionality
- `disableFloatingGroups` (Bool; optional): Disable floating groups
- `gap` (Real; optional): Pixel gap between groups
- `height` (String; optional): Height of the component (CSS value)
- `hideBorders` (Bool; optional): Hide borders between panels
- `hideCloseButtons` (Bool; optional): Hide close buttons on all tabs. When true, users cannot close panels.
- `initialLayout` (Dict; optional): Initial layout configuration. Use this to define complex layouts.
This is a Dockview JSON layout object with grid, panels, and activeGroup.
Use the `layout` output prop to capture a layout and reuse it here.
- `layout` (Dict; optional): Current layout configuration (read-only, updated by component)
- `loadLayoutTrigger` (optional): Trigger to load a layout. Set to {layout, timestamp} to load a saved layout.
The timestamp ensures React sees each load as a new value.. loadLayoutTrigger has the following type: lists containing elements 'layout', 'timestamp'.
Those elements have the following types:
  - `layout` (Dict; required)
  - `timestamp` (Real; optional)
- `loading_state` (optional): Dash loading state. loading_state has the following type: lists containing elements 'is_loading', 'prop_name', 'component_name'.
Those elements have the following types:
  - `is_loading` (Bool; optional)
  - `prop_name` (String; optional)
  - `component_name` (String; optional)
- `locked` (Bool; optional): Lock the entire layout (prevents all modifications)
- `panelAdded` (Dict; optional): Last added panel info (read-only, updated by component)
- `panelCount` (Real; optional): Total number of panels (read-only, updated by component)
- `panelRemoved` (Dict; optional): Last removed panel info (read-only, updated by component)
- `panels` (optional): Initial panels to display. Each panel can have positioning options.
- id: (required) Unique panel identifier
- title: Display title for the tab
- position: 'left' | 'right' | 'top' | 'bottom' | 'center' (default: 'center')
- size: Initial size in pixels for positioned panels
- visible: Whether panel is visible on load (default: true)
- active: Whether this panel should be active/focused on load
- collapsed: Whether panel group starts collapsed (shows only tab header). panels has the following type: Array of lists containing elements 'id', 'title', 'position', 'size', 'visible', 'active', 'collapsed'.
Those elements have the following types:
  - `id` (String; required)
  - `title` (String; optional)
  - `position` (a value equal to: 'left', 'right', 'top', 'bottom', 'center'; optional)
  - `size` (Real; optional)
  - `visible` (Bool; optional)
  - `active` (Bool; optional)
  - `collapsed` (Bool; optional)s
- `removePanelTrigger` (String; optional): Panel ID to remove. Set this to remove a panel.
- `savedLayout` (Dict; optional): Layout JSON to load. Set this to restore a previously saved layout.
- `showAddButton` (Bool; optional): Show the Add Panel button
- `singleTabMode` (a value equal to: 'default', 'fullwidth'; optional): Tab display mode ('default' or 'fullwidth')
- `theme` (String; optional): Theme class name ('dockview-theme-light' or 'dockview-theme-dark')
"""
function dashdocklayout(; kwargs...)
        available_props = Symbol[:children, :id, :activatePanelTrigger, :activePanel, :addPanelTrigger, :clearTrigger, :disableDnd, :disableFloatingGroups, :gap, :height, :hideBorders, :hideCloseButtons, :initialLayout, :layout, :loadLayoutTrigger, :loading_state, :locked, :panelAdded, :panelCount, :panelRemoved, :panels, :removePanelTrigger, :savedLayout, :showAddButton, :singleTabMode, :theme]
        wild_props = Symbol[]
        return Component("dashdocklayout", "DashDockLayout", "dash_dock_view", available_props, wild_props; kwargs...)
end

dashdocklayout(children::Any; kwargs...) = dashdocklayout(;kwargs..., children = children)
dashdocklayout(children_maker::Function; kwargs...) = dashdocklayout(children_maker(); kwargs...)

