% Auto-generated: do not edit by hand
\name{dashSplitLayout}

\alias{dashSplitLayout}

\title{DashSplitLayout component}

\description{
DashSplitLayout is a component that provides a simple split panel system. Panels are arranged either horizontally or vertically with resizable dividers.
}

\usage{
dashSplitLayout(children=NULL, id=NULL, height=NULL, layout=NULL,
loading_state=NULL, orientation=NULL, panelCount=NULL,
panels=NULL, proportionalLayout=NULL, savedLayout=NULL,
theme=NULL)
}

\arguments{
\item{children}{A list of or a singular dash component, string or number. }

\item{id}{Character. }

\item{height}{Character. }

\item{layout}{Named list. }

\item{loading_state}{Lists containing elements 'is_loading', 'prop_name', 'component_name'.
those elements have the following types:
  - is_loading (logical; optional)
  - prop_name (character; optional)
  - component_name (character; optional). }

\item{orientation}{A value equal to: 'horizontal', 'vertical'. }

\item{panelCount}{Numeric. }

\item{panels}{List of lists containing elements 'id', 'size', 'minimumsize', 'maximumsize'.
those elements have the following types:
  - id (character; required)
  - size (numeric; optional)
  - minimumsize (numeric; optional)
  - maximumsize (numeric; optional)s. }

\item{proportionalLayout}{Logical. }

\item{savedLayout}{Named list. }

\item{theme}{Character. }
}

\value{named list of JSON elements corresponding to React.js properties and their values}

