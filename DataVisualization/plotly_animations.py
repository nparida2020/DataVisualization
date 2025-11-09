from flask import Flask, render_template_string, request
import plotly.express as px
import plotly.io as pio

app = Flask(__name__)

# HTML template using only Python-rendered Plotly HTML
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Animated GDP and Population Dashboard</title>
</head>
<body style="font-family:Arial; margin:40px;">
    <h2>Animated GDP and Population over Decades</h2>
    <form method="post" action="/">
        <label for="selection">Select an animation:</label>
        <select name="selection" id="selection">
            <option value="GDP - Scatter" {% if selection == 'GDP - Scatter' %}selected{% endif %}>GDP - Scatter</option>
            <option value="Population - Bar" {% if selection == 'Population - Bar' %}selected{% endif %}>Population - Bar</option>
        </select>
        <input type="submit" value="Show Graph">
    </form>
    <div style="margin-top:40px;">
        {{ plot_div | safe }}
    </div>
</body>
</html>
"""

def generate_figure(selection: str):
    """Generate the requested Plotly figure."""
    df = px.data.gapminder()
    animations = {
        'GDP - Scatter': px.scatter(
            df, x="gdpPercap", y="lifeExp", animation_frame="year",
            animation_group="country", size="pop", color="continent",
            hover_name="country", log_x=True, size_max=55,
            range_x=[100, 100000], range_y=[25, 90]
        ),
        'Population - Bar': px.bar(
            df, x="continent", y="pop", color="continent",
            animation_frame="year", animation_group="country",
            range_y=[0, 4000000000]
        ),
    }
    return animations.get(selection, animations['GDP - Scatter'])

@app.route("/", methods=["GET", "POST"])
def index():
    selection = request.form.get("selection", "GDP - Scatter")
    fig = generate_figure(selection)
    plot_div = pio.to_html(fig, full_html=False)
    return render_template_string(HTML_TEMPLATE, plot_div=plot_div, selection=selection)

if __name__ == "__main__":
    app.run(debug=True)
