
import plotly.graph_objects as go

# Data
data = {
    "components": [
        {"category": "Documentation", "items": "BRD, FRD, SDLC, Implementation Guide, README", "pages": 50, "status": "Complete"},
        {"category": "Database Design", "items": "4 Tables, 5 Indexes, 4 Views, Schema", "pages": 20, "status": "Complete"},
        {"category": "SQL Implementation", "items": "9 Queries, ETL Scripts, Data Validation", "pages": 30, "status": "Complete"},
        {"category": "Power BI", "items": "4 Dashboards, 15+ Visualizations, 10+ DAX", "components": 4, "status": "Ready to Build"},
        {"category": "Tableau", "items": "4 Sheets, 20+ Visualizations, Filters", "components": 4, "status": "Ready to Build"}
    ]
}

# Organize data by component type
categories = []
sub_component_names = []
sub_component_counts = []
statuses = []

for comp in data["components"]:
    cat = comp["category"]
    categories.append(cat)
    statuses.append(comp["status"])
    
    if cat == "Documentation":
        sub_component_names.append(["Docs (5)"])
        sub_component_counts.append([5])
    elif cat == "Database Design":
        sub_component_names.append(["Tables (4)", "Indexes (5)", "Views (4)", "Schema (1)"])
        sub_component_counts.append([4, 5, 4, 1])
    elif cat == "SQL Implementation":
        sub_component_names.append(["Queries (9)", "ETL (1)", "Validation (1)"])
        sub_component_counts.append([9, 1, 1])
    elif cat == "Power BI":
        sub_component_names.append(["Dashboards (4)", "Visual (15)", "DAX (10)"])
        sub_component_counts.append([4, 15, 10])
    elif cat == "Tableau":
        sub_component_names.append(["Sheets (4)", "Visual (20)", "Filters (1)"])
        sub_component_counts.append([4, 20, 1])

# Create figure
fig = go.Figure()

# Status colors with border
status_colors = {
    "Complete": "#2E8B57",  # Sea green
    "Ready to Build": "#1FB8CD"  # Strong cyan
}

# Build stacked bars for each category
for i, category in enumerate(categories):
    counts = sub_component_counts[i]
    names = sub_component_names[i]
    total = sum(counts)
    status = statuses[i]
    status_color = status_colors[status]
    
    # Create a single bar with the total, colored by status
    fig.add_trace(go.Bar(
        y=[category],
        x=[total],
        orientation='h',
        name=status if category == categories[0] or statuses[i] != statuses[i-1] else "",
        marker=dict(
            color=status_color,
            line=dict(width=0)
        ),
        text=f"{total} items",
        textposition='inside',
        textfont=dict(color='white', size=12),
        hovertemplate=f'<b>{category}</b><br>Total: {total} items<br>Status: {status}<br>Details: {", ".join(names)}<extra></extra>',
        showlegend=(i == 0 or statuses[i] != statuses[i-1]),
        legendgroup=status,
        cliponaxis=False
    ))

# Update layout
fig.update_layout(
    title='Retail Sales Analytics Dashboard',
    xaxis_title='Total Items',
    yaxis_title='Component',
    barmode='group',
    legend=dict(
        orientation='h',
        yanchor='bottom',
        y=1.05,
        xanchor='center',
        x=0.5,
        title_text='Status'
    ),
    yaxis=dict(categoryorder='total ascending')
)

# Save the chart
fig.write_image('project_deliverables.png')
fig.write_image('project_deliverables.svg', format='svg')
