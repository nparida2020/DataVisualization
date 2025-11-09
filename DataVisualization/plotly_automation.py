import plotly.express as px
import pandas as pd

def create_plotly_charts(dataframe, chart_configs):
    """
    Generates multiple Plotly Express charts based on a list of configurations.

    Args:
        dataframe (pd.DataFrame): The input DataFrame.
        chart_configs (list): A list of dictionaries, each containing
                              parameters for a Plotly Express chart.
    """
    for config in chart_configs:
        chart_type = config.pop('type')  # Extract chart type
        if chart_type == 'scatter':
            fig = px.scatter(dataframe, **config)
        elif chart_type == 'line':
            fig = px.line(dataframe, **config)
        elif chart_type == 'bar':
            fig = px.bar(dataframe, **config)
        # Add more chart types as needed
        fig.show()

# Example Usage:
chart_configurations = [
    {'type': 'scatter', 'x': 'sepal_length', 'y': 'sepal_width', 'color': 'species', 'title': 'Iris Sepal Dimensions'},
    {'type': 'line', 'x': 'year', 'y': 'lifeExp', 'color': 'country', 'title': 'Life Expectancy Over Time'},
    {'type': 'bar', 'x': 'continent', 'y': 'pop', 'title': 'Population by Continent', 'template': 'plotly_dark'}
]

# Using a built-in dataset for demonstration
iris_df = px.data.iris()
gapminder_df = px.data.gapminder()

create_plotly_charts(iris_df, [chart_configurations[0]]) # Example with Iris data
create_plotly_charts(gapminder_df, [chart_configurations[1], chart_configurations[2]]) # Example with Gapminder data