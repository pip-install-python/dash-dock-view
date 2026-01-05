% Auto-generated: do not edit by hand
\name{dashGridLayout}

\alias{dashGridLayout}

\title{DashGridLayout component}

\description{
DashGridLayout is a component that provides a grid-based resizable panel system. Panels can be arranged in rows and columns with adjustable proportions.
}

\usage{
dashGridLayout(children=NULL, id=NULL, activePanel=NULL, height=NULL,
hideBorders=NULL, layout=NULL, loading_state=NULL,
orientation=NULL, panelCount=NULL, panels=NULL,
proportionalLayout=NULL, savedLayout=NULL, theme=NULL)
}

\arguments{
\item{children}{A list of or a singular dash component, string or number. }

\item{id}{Character. }

\item{activePanel}{Character. }

\item{height}{Character. }

\item{hideBorders}{Logical. }

\item{layout}{Named list. }

\item{loading_state}{Lists containing elements 'is_loading', 'prop_name', 'component_name'.
those elements have the following types:
  - is_loading (logical; optional)
  - prop_name (character; optional)
  - component_name (character; optional). }

\item{orientation}{A value equal to: 'horizontal', 'vertical'. }

\item{panelCount}{Numeric. }

\item{panels}{List of lists containing elements 'id', 'size', 'minimumwidth', 'maximumwidth', 'minimumheight', 'maximumheight'.
those elements have the following types:
  - id (character; required)
  - size (numeric; optional)
  - minimumwidth (numeric; optional)
  - maximumwidth (numeric; optional)
  - minimumheight (numeric; optional)
  - maximumheight (numeric; optional)s. }

\item{proportionalLayout}{Logical. }

\item{savedLayout}{Named list. }

\item{theme}{Character. }
}

\value{named list of JSON elements corresponding to React.js properties and their values}

