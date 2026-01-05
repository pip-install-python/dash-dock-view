# AUTO GENERATED FILE - DO NOT EDIT

export dashsplitlayout

"""
    dashsplitlayout(;kwargs...)
    dashsplitlayout(children::Any;kwargs...)
    dashsplitlayout(children_maker::Function;kwargs...)


A DashSplitLayout component.
DashSplitLayout is a component that provides a simple split panel system.
Panels are arranged either horizontally or vertically with resizable dividers.
Keyword arguments:
- `children` (a list of or a singular dash component, string or number; optional)
- `id` (String; required)
- `height` (String; optional)
- `layout` (Dict; optional)
- `loading_state` (optional): . loading_state has the following type: lists containing elements 'is_loading', 'prop_name', 'component_name'.
Those elements have the following types:
  - `is_loading` (Bool; optional)
  - `prop_name` (String; optional)
  - `component_name` (String; optional)
- `orientation` (a value equal to: 'horizontal', 'vertical'; optional)
- `panelCount` (Real; optional)
- `panels` (optional): . panels has the following type: Array of lists containing elements 'id', 'size', 'minimumSize', 'maximumSize'.
Those elements have the following types:
  - `id` (String; required)
  - `size` (Real; optional)
  - `minimumSize` (Real; optional)
  - `maximumSize` (Real; optional)s
- `proportionalLayout` (Bool; optional)
- `savedLayout` (Dict; optional)
- `theme` (String; optional)
"""
function dashsplitlayout(; kwargs...)
        available_props = Symbol[:children, :id, :height, :layout, :loading_state, :orientation, :panelCount, :panels, :proportionalLayout, :savedLayout, :theme]
        wild_props = Symbol[]
        return Component("dashsplitlayout", "DashSplitLayout", "dash_dock_view", available_props, wild_props; kwargs...)
end

dashsplitlayout(children::Any; kwargs...) = dashsplitlayout(;kwargs..., children = children)
dashsplitlayout(children_maker::Function; kwargs...) = dashsplitlayout(children_maker(); kwargs...)

