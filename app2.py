"""Security Dashboard"""

import dash
from dash import dcc
from dash import html
import plotly.express as px
import pandas as pd

# Create the app
app = dash.Dash(__name__)

# Load dataset using Plotly
databreaches = pd.read_csv('CyberSecurityBreaches.csv')
fig = px.scatter(databreaches, x="year", y="Individuals_Affected") # Create a scatterplot
app.layout = html.Div(children=[
    html.H1(children='Healthcare Databreaches'), # Title
    html.Div(children='Data visualization dashboard of healthcare breaches.'), # Display subtitle
    dcc.Graph(id='data-breach-graph', figure=fig) # Display the Plotly figure
])

if __name__ == '__main__':
    app.run(debug=True) # Run the Dash app
