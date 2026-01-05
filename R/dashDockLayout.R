# AUTO GENERATED FILE - DO NOT EDIT

#' @export
dashDockLayout <- function(children=NULL, id=NULL, activatePanelTrigger=NULL, activePanel=NULL, addPanelTrigger=NULL, clearTrigger=NULL, disableDnd=NULL, disableFloatingGroups=NULL, gap=NULL, height=NULL, hideBorders=NULL, hideCloseButtons=NULL, initialLayout=NULL, layout=NULL, loadLayoutTrigger=NULL, loading_state=NULL, locked=NULL, panelAdded=NULL, panelCount=NULL, panelRemoved=NULL, panels=NULL, removePanelTrigger=NULL, savedLayout=NULL, showAddButton=NULL, singleTabMode=NULL, theme=NULL) {
    
    props <- list(children=children, id=id, activatePanelTrigger=activatePanelTrigger, activePanel=activePanel, addPanelTrigger=addPanelTrigger, clearTrigger=clearTrigger, disableDnd=disableDnd, disableFloatingGroups=disableFloatingGroups, gap=gap, height=height, hideBorders=hideBorders, hideCloseButtons=hideCloseButtons, initialLayout=initialLayout, layout=layout, loadLayoutTrigger=loadLayoutTrigger, loading_state=loading_state, locked=locked, panelAdded=panelAdded, panelCount=panelCount, panelRemoved=panelRemoved, panels=panels, removePanelTrigger=removePanelTrigger, savedLayout=savedLayout, showAddButton=showAddButton, singleTabMode=singleTabMode, theme=theme)
    if (length(props) > 0) {
        props <- props[!vapply(props, is.null, logical(1))]
    }
    component <- list(
        props = props,
        type = 'DashDockLayout',
        namespace = 'dash_dock_view',
        propNames = c('children', 'id', 'activatePanelTrigger', 'activePanel', 'addPanelTrigger', 'clearTrigger', 'disableDnd', 'disableFloatingGroups', 'gap', 'height', 'hideBorders', 'hideCloseButtons', 'initialLayout', 'layout', 'loadLayoutTrigger', 'loading_state', 'locked', 'panelAdded', 'panelCount', 'panelRemoved', 'panels', 'removePanelTrigger', 'savedLayout', 'showAddButton', 'singleTabMode', 'theme'),
        package = 'dashDockView'
        )

    structure(component, class = c('dash_component', 'list'))
}
