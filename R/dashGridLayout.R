# AUTO GENERATED FILE - DO NOT EDIT

#' @export
dashGridLayout <- function(children=NULL, id=NULL, activePanel=NULL, height=NULL, hideBorders=NULL, layout=NULL, loading_state=NULL, orientation=NULL, panelCount=NULL, panels=NULL, proportionalLayout=NULL, savedLayout=NULL, theme=NULL) {
    
    props <- list(children=children, id=id, activePanel=activePanel, height=height, hideBorders=hideBorders, layout=layout, loading_state=loading_state, orientation=orientation, panelCount=panelCount, panels=panels, proportionalLayout=proportionalLayout, savedLayout=savedLayout, theme=theme)
    if (length(props) > 0) {
        props <- props[!vapply(props, is.null, logical(1))]
    }
    component <- list(
        props = props,
        type = 'DashGridLayout',
        namespace = 'dash_dock_view',
        propNames = c('children', 'id', 'activePanel', 'height', 'hideBorders', 'layout', 'loading_state', 'orientation', 'panelCount', 'panels', 'proportionalLayout', 'savedLayout', 'theme'),
        package = 'dashDockView'
        )

    structure(component, class = c('dash_component', 'list'))
}
