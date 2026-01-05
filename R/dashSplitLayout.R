# AUTO GENERATED FILE - DO NOT EDIT

#' @export
dashSplitLayout <- function(children=NULL, id=NULL, height=NULL, layout=NULL, loading_state=NULL, orientation=NULL, panelCount=NULL, panels=NULL, proportionalLayout=NULL, savedLayout=NULL, theme=NULL) {
    
    props <- list(children=children, id=id, height=height, layout=layout, loading_state=loading_state, orientation=orientation, panelCount=panelCount, panels=panels, proportionalLayout=proportionalLayout, savedLayout=savedLayout, theme=theme)
    if (length(props) > 0) {
        props <- props[!vapply(props, is.null, logical(1))]
    }
    component <- list(
        props = props,
        type = 'DashSplitLayout',
        namespace = 'dash_dock_view',
        propNames = c('children', 'id', 'height', 'layout', 'loading_state', 'orientation', 'panelCount', 'panels', 'proportionalLayout', 'savedLayout', 'theme'),
        package = 'dashDockView'
        )

    structure(component, class = c('dash_component', 'list'))
}
