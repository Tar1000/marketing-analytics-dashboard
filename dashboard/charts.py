import plotly.express as px
import plotly.graph_objects as go

def line_chart(df, x, y, title):
    return px.line(df, x=x, y=y, markers=True, title=title)

def bar_chart(df, x, y, title, color=None):
    return px.bar(df, x=x, y=y, color=color, title=title)

def pie_chart(df, names, values, title):
    return px.pie(df, names=names, values=values, title=title, hole=0.45)

def funnel_chart(df, x, y, title):
    fig = go.Figure(go.Funnel(y=df[y], x=df[x]))
    fig.update_layout(title=title)
    return fig
