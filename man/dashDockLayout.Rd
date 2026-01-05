% Auto-generated: do not edit by hand
\name{dashDockLayout}

\alias{dashDockLayout}

\title{DashDockLayout component}

\description{
DashDockLayout is a component that provides a flexible docking system for Dash applications, allowing users to create, resize, and rearrange panels in a window manager style interface. Supports floating groups, layout persistence, and renders Dash components inside panels.  Panel positioning options: - position: 'left' | 'right' | 'top' | 'bottom' | 'center' (default: 'center') - size: number (pixels for positioned panels) - visible: boolean (default: true) - active: boolean (set as initially active panel)
}

\usage{
dashDockLayout(children=NULL, id=NULL, activatePanelTrigger=NULL,
activePanel=NULL, addPanelTrigger=NULL, clearTrigger=NULL,
disableDnd=NULL, disableFloatingGroups=NULL, gap=NULL,
height=NULL, hideBorders=NULL, hideCloseButtons=NULL,
initialLayout=NULL, layout=NULL, loadLayoutTrigger=NULL,
loading_state=NULL, locked=NULL, panelAdded=NULL,
panelCount=NULL, panelRemoved=NULL, panels=NULL,
removePanelTrigger=NULL, savedLayout=NULL,
showAddButton=NULL, singleTabMode=NULL, theme=NULL)
}

\arguments{
\item{children}{A list of or a singular dash component, string or number. Dash components to render in panels. Each child should have an id matching a panel id.}

\item{id}{Character. The ID used to identify this component in Dash callbacks.}

\item{activatePanelTrigger}{Character | lists containing elements 'panelid', 'timestamp'.
those elements have the following types:
  - panelid (character; required)
  - timestamp (numeric; optional). Trigger to activate/switch to a specific panel tab.
Set to {panelId: string, timestamp?: number} to activate that panel.
The timestamp ensures React sees repeated activations as new values.}

\item{activePanel}{Character. Currently active panel ID (read-only, updated by component)}

\item{addPanelTrigger}{Lists containing elements 'id', 'title', 'component', 'position', 'size'.
those elements have the following types:
  - id (character; required)
  - title (character; optional)
  - component (character; optional)
  - position (optional): . position has the following type: lists containing elements 'referencepanel', 'direction'.
those elements have the following types:
  - referencepanel (character; required)
  - direction (a value equal to: 'left', 'right', 'above', 'below', 'within'; optional)
  - size (numeric; optional). Trigger to add a panel. Set to {id, title} to add a new panel.
Supports position for placing relative to existing panels:
- position: {referencePanel: 'panel-id', direction: 'below'|'above'|'left'|'right'|'within'}
- size: Initial size in pixels (height for above/below, width for left/right)}

\item{clearTrigger}{Logical. Set to true to clear all panels}

\item{disableDnd}{Logical. Disable drag-and-drop functionality}

\item{disableFloatingGroups}{Logical. Disable floating groups}

\item{gap}{Numeric. Pixel gap between groups}

\item{height}{Character. Height of the component (CSS value)}

\item{hideBorders}{Logical. Hide borders between panels}

\item{hideCloseButtons}{Logical. Hide close buttons on all tabs. When true, users cannot close panels.}

\item{initialLayout}{Named list. Initial layout configuration. Use this to define complex layouts.
This is a Dockview JSON layout object with grid, panels, and activeGroup.
Use the `layout` output prop to capture a layout and reuse it here.}

\item{layout}{Named list. Current layout configuration (read-only, updated by component)}

\item{loadLayoutTrigger}{Lists containing elements 'layout', 'timestamp'.
those elements have the following types:
  - layout (named list; required)
  - timestamp (numeric; optional). Trigger to load a layout. Set to {layout, timestamp} to load a saved layout.
The timestamp ensures React sees each load as a new value.}

\item{loading_state}{Lists containing elements 'is_loading', 'prop_name', 'component_name'.
those elements have the following types:
  - is_loading (logical; optional)
  - prop_name (character; optional)
  - component_name (character; optional). Dash loading state}

\item{locked}{Logical. Lock the entire layout (prevents all modifications)}

\item{panelAdded}{Named list. Last added panel info (read-only, updated by component)}

\item{panelCount}{Numeric. Total number of panels (read-only, updated by component)}

\item{panelRemoved}{Named list. Last removed panel info (read-only, updated by component)}

\item{panels}{List of lists containing elements 'id', 'title', 'position', 'size', 'visible', 'active', 'collapsed'.
those elements have the following types:
  - id (character; required)
  - title (character; optional)
  - position (a value equal to: 'left', 'right', 'top', 'bottom', 'center'; optional)
  - size (numeric; optional)
  - visible (logical; optional)
  - active (logical; optional)
  - collapsed (logical; optional)s. Initial panels to display. Each panel can have positioning options.
- id: (required) Unique panel identifier
- title: Display title for the tab
- position: 'left' | 'right' | 'top' | 'bottom' | 'center' (default: 'center')
- size: Initial size in pixels for positioned panels
- visible: Whether panel is visible on load (default: true)
- active: Whether this panel should be active/focused on load
- collapsed: Whether panel group starts collapsed (shows only tab header)}

\item{removePanelTrigger}{Character. Panel ID to remove. Set this to remove a panel.}

\item{savedLayout}{Named list. Layout JSON to load. Set this to restore a previously saved layout.}

\item{showAddButton}{Logical. Show the Add Panel button}

\item{singleTabMode}{A value equal to: 'default', 'fullwidth'. Tab display mode ('default' or 'fullwidth')}

\item{theme}{Character. Theme class name ('dockview-theme-light' or 'dockview-theme-dark')}
}

\value{named list of JSON elements corresponding to React.js properties and their values}

