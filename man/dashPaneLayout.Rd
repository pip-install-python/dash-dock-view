% Auto-generated: do not edit by hand
\name{dashPaneLayout}

\alias{dashPaneLayout}

\title{DashPaneLayout component}

\description{
DashPaneLayout is a component that provides collapsible panes (accordion style). Each pane has a header that can be clicked to expand/collapse the content.
}

\usage{
dashPaneLayout(children=NULL, id=NULL, disableDnd=NULL, height=NULL,
layout=NULL, loading_state=NULL, panelCount=NULL,
panels=NULL, savedLayout=NULL, theme=NULL)
}

\arguments{
\item{children}{A list of or a singular dash component, string or number. Dash components to render in panels. Each child should have an id matching a panel id.}

\item{id}{Character. The ID used to identify this component in Dash callbacks.}

\item{disableDnd}{Logical. Disable drag-and-drop for reordering panes}

\item{height}{Character. Height of the component}

\item{layout}{Named list. Current layout configuration (read-only)}

\item{loading_state}{Lists containing elements 'is_loading', 'prop_name', 'component_name'.
those elements have the following types:
  - is_loading (logical; optional)
  - prop_name (character; optional)
  - component_name (character; optional). Dash loading state}

\item{panelCount}{Numeric. Total number of panels}

\item{panels}{List of lists containing elements 'id', 'title', 'isexpanded', 'minimumsize', 'maximumsize'.
those elements have the following types:
  - id (character; required)
  - title (character; optional)
  - isexpanded (logical; optional)
  - minimumsize (numeric; optional)
  - maximumsize (numeric; optional)s. Initial panels to display.}

\item{savedLayout}{Named list. Layout JSON to load}

\item{theme}{Character. Theme class name}
}

\value{named list of JSON elements corresponding to React.js properties and their values}

