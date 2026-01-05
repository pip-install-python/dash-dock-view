# AUTO GENERATED FILE - DO NOT EDIT

export dashgridlayout

"""
    dashgridlayout(;kwargs...)
    dashgridlayout(children::Any;kwargs...)
    dashgridlayout(children_maker::Function;kwargs...)


A DashGridLayout component.
DashGridLayout is a component that provides a grid-based resizable panel system.
Panels can be arranged in rows and columns with adjustable proportions.
Keyword arguments:
- `children` (a list of or a singular dash component, string or number; optional)
- `id` (String; required)
- `activePanel` (String; optional)
- `height` (String; optional)
- `hideBorders` (Bool; optional)
- `layout` (Dict; optional)
- `loading_state` (optional): . loading_state has the following type: lists containing elements 'is_loading', 'prop_name', 'component_name'.
Those elements have the following types:
  - `is_loading` (Bool; optional)
  - `prop_name` (String; optional)
  - `component_name` (String; optional)
- `orientation` (a value equal to: 'horizontal', 'vertical'; optional)
- `panelCount` (Real; optional)
- `panels` (optional): . panels has the following type: Array of lists containing elements 'id', 'size', 'minimumWidth', 'maximumWidth', 'minimumHeight', 'maximumHeight'.
Those elements have the following types:
  - `id` (String; required)
  - `size` (Real; optional)
  - `minimumWidth` (Real; optional)
  - `maximumWidth` (Real; optional)
  - `minimumHeight` (Real; optional)
  - `maximumHeight` (Real; optional)s
- `proportionalLayout` (Bool; optional)
- `savedLayout` (Dict; optional)
- `theme` (String; optional)
"""
function dashgridlayout(; kwargs...)
        available_props = Symbol[:children, :id, :activePanel, :height, :hideBorders, :layout, :loading_state, :orientation, :panelCount, :panels, :proportionalLayout, :savedLayout, :theme]
        wild_props = Symbol[]
        return Component("dashgridlayout", "DashGridLayout", "dash_dock_view", available_props, wild_props; kwargs...)
end

dashgridlayout(children::Any; kwargs...) = dashgridlayout(;kwargs..., children = children)
dashgridlayout(children_maker::Function; kwargs...) = dashgridlayout(children_maker(); kwargs...)

