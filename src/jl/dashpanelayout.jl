# AUTO GENERATED FILE - DO NOT EDIT

export dashpanelayout

"""
    dashpanelayout(;kwargs...)
    dashpanelayout(children::Any;kwargs...)
    dashpanelayout(children_maker::Function;kwargs...)


A DashPaneLayout component.
DashPaneLayout is a component that provides collapsible panes (accordion style).
Each pane has a header that can be clicked to expand/collapse the content.
Keyword arguments:
- `children` (a list of or a singular dash component, string or number; optional): Dash components to render in panels. Each child should have an id matching a panel id.
- `id` (String; required): The ID used to identify this component in Dash callbacks.
- `disableDnd` (Bool; optional): Disable drag-and-drop for reordering panes
- `height` (String; optional): Height of the component
- `layout` (Dict; optional): Current layout configuration (read-only)
- `loading_state` (optional): Dash loading state. loading_state has the following type: lists containing elements 'is_loading', 'prop_name', 'component_name'.
Those elements have the following types:
  - `is_loading` (Bool; optional)
  - `prop_name` (String; optional)
  - `component_name` (String; optional)
- `panelCount` (Real; optional): Total number of panels
- `panels` (optional): Initial panels to display.. panels has the following type: Array of lists containing elements 'id', 'title', 'isExpanded', 'minimumSize', 'maximumSize'.
Those elements have the following types:
  - `id` (String; required)
  - `title` (String; optional)
  - `isExpanded` (Bool; optional)
  - `minimumSize` (Real; optional)
  - `maximumSize` (Real; optional)s
- `savedLayout` (Dict; optional): Layout JSON to load
- `theme` (String; optional): Theme class name
"""
function dashpanelayout(; kwargs...)
        available_props = Symbol[:children, :id, :disableDnd, :height, :layout, :loading_state, :panelCount, :panels, :savedLayout, :theme]
        wild_props = Symbol[]
        return Component("dashpanelayout", "DashPaneLayout", "dash_dock_view", available_props, wild_props; kwargs...)
end

dashpanelayout(children::Any; kwargs...) = dashpanelayout(;kwargs..., children = children)
dashpanelayout(children_maker::Function; kwargs...) = dashpanelayout(children_maker(); kwargs...)

