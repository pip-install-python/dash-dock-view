# AUTO GENERATED FILE - DO NOT EDIT

#' @export
dashPaneLayout <- function(children=NULL, id=NULL, disableDnd=NULL, height=NULL, layout=NULL, loading_state=NULL, panelCount=NULL, panels=NULL, savedLayout=NULL, theme=NULL) {
    
    props <- list(children=children, id=id, disableDnd=disableDnd, height=height, layout=layout, loading_state=loading_state, panelCount=panelCount, panels=panels, savedLayout=savedLayout, theme=theme)
    if (length(props) > 0) {
        props <- props[!vapply(props, is.null, logical(1))]
    }
    component <- list(
        props = props,
        type = 'DashPaneLayout',
        namespace = 'dash_dock_view',
        propNames = c('children', 'id', 'disableDnd', 'height', 'layout', 'loading_state', 'panelCount', 'panels', 'savedLayout', 'theme'),
        package = 'dashDockView'
        )

    structure(component, class = c('dash_component', 'list'))
}
