from dash import Dash, html, dcc, callback, Input, Output
import dash_dock_view
import json

app = Dash(
    __name__,
    assets_folder='assets'
)

app.layout = html.Div([
    html.H1('Dash Dock Layout Example'),

    # Main dock layout component
    html.Div([
        dash_dock_view.DashDockLayout(
            id='dock-layout',
            theme='dockview-theme-light',
            panels=[
                {
                    'id': 'panel1',
                    'title': 'Graph Panel',
                    'children': dcc.Graph(
                        id='example-graph',
                        figure={
                            'data': [
                                {'x': [1, 2, 3], 'y': [4, 1, 2], 'type': 'bar', 'name': 'SF'},
                                {'x': [1, 2, 3], 'y': [2, 4, 5], 'type': 'bar', 'name': 'Montréal'},
                            ]
                        }
                    )
                },
                {
                    'id': 'panel2',
                    'title': 'Controls Panel',
                    'children': html.Div([
                        html.H3('Controls'),
                        dcc.Dropdown(
                            id='dropdown',
                            options=[
                                {'label': 'Option 1', 'value': '1'},
                                {'label': 'Option 2', 'value': '2'},
                            ],
                            value='1'
                        )
                    ])
                },
                {
                    'id': 'panel3',
                    'title': 'Additional Panel',
                    'children': html.Div([
                        html.H3('No Limits!'),
                        html.P('Add as many panels as you need.')
                    ])
                }
            ]
        )
    ], style={'height': '600px', 'marginBottom': '2rem'}),

    # Display active panel and layout state
    html.Div(id='active-panel-output'),
    html.Pre(id='layout-output', style={'marginTop': '1rem', 'whiteSpace': 'pre-wrap'})
], style={'padding': '1rem'})


@callback(
    Output('active-panel-output', 'children'),
    Input('dock-layout', 'activePanel')
)
def display_active_panel(active_panel):
    return f'Active Panel: {active_panel}'


@callback(
    Output('layout-output', 'children'),
    Input('dock-layout', 'layout')
)
def display_layout(layout):
    return json.dumps(layout, indent=2) if layout else 'No layout data'


if __name__ == '__main__':
    app.run(debug=True, port='2346')