import pandas as pd
import plotly.graph_objects as go

# Load CSV
df_unix_calls = pd.read_csv("data/unix_system_calls.csv")

# Define custom color palette - yellow to purple transition
color_palette = ["#FCED60", "#59A2A4", "#72CD8C", "#6F4688"]

# Calculate depth for each node to assign colors based on hierarchy level
def calculate_depth(df):
    depth_map = {}
    depth_map['root'] = 0
    
    # Build depth map by iterating through hierarchy
    max_iterations = 20  # Safety limit
    for i in range(max_iterations):
        updated = False
        for _, row in df.iterrows():
            if row['id'] not in depth_map and row['parent'] in depth_map:
                depth_map[row['id']] = depth_map[row['parent']] + 1
                updated = True
        if not updated:
            break
    
    return depth_map

depth_map = calculate_depth(df_unix_calls)

# Assign colors based on depth
def get_color_for_depth(depth, max_depth):
    # Normalize depth to color palette index
    if max_depth <= 1:
        return color_palette[0]
    color_index = min(int((depth / max_depth) * (len(color_palette) - 1)), len(color_palette) - 1)
    return color_palette[color_index]

max_depth = max(depth_map.values()) if depth_map else 1
colors = [get_color_for_depth(depth_map.get(id_val, 0), max_depth) for id_val in df_unix_calls['id']]

# Get top 50 system calls by value (excluding root)
df_top_calls = df_unix_calls[df_unix_calls['id'] != 'root'].nlargest(50, 'value')

# Create color mapping for the top calls
top_call_colors = {}
for _, row in df_top_calls.iterrows():
    depth = depth_map.get(row['id'], 0)
    color = get_color_for_depth(depth, max_depth)
    top_call_colors[row['label']] = color

# Create icicle plot - vertical orientation (top to bottom)
fig_icicle = go.Figure(go.Icicle(
    ids=df_unix_calls['id'],
    labels=df_unix_calls['label'], 
    parents=df_unix_calls['parent'],
    values=df_unix_calls['value'],
    branchvalues="total",
    pathbar_textfont_size=12,
    pathbar_textfont_color="white",
    tiling=dict(
        orientation='v'
    ),
    marker=dict(
        colors=colors,
        line=dict(width=1, color='white')
    )
))

fig_icicle.update_layout(
    height=1090,
    margin=dict(l=10, r=300, t=70, b=10),  # Increased right margin for legend
    title={
        'text': 'Unix System Call Hierarchy',
        'x': 0.4,  # Shifted left to account for legend
        'xanchor': 'center',
        'font': {'size': 30}
    },
    font=dict(
        family="Arial Black",
        size=14,
        color="black"
    )
)

# Convert to HTML fragment
icicle_html = fig_icicle.to_html(full_html=False, include_plotlyjs='cdn')

# Create legend HTML
legend_items = []
for _, row in df_top_calls.iterrows():
    color = top_call_colors[row['label']]
    legend_items.append(f"""
        <div style="display: flex; align-items: center; margin-bottom: 8px;">
            <div style="width: 12px; height: 12px; background-color: {color}; border-radius: 50%; margin-right: 8px; border: 1px solid #ccc;"></div>
            <span style="font-size: 12px; font-weight: bold;">{row['label']} ({row['value']})</span>
        </div>
    """)

legend_html = f"""
    <div style="position: absolute; top: 70px; right: 20px; background: white; padding: 15px; width: 250px;">
        {''.join(legend_items)}
    </div>
"""

# Build HTML - minimal styling with legend
html = f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Unix System Calls Icicle Plot</title>
  <style>
    body {{
      margin: 0;
      padding: 20px;
      font-family: Arial, sans-serif;
      position: relative;
    }}
  </style>
</head>
<body>
  {icicle_html}
  {legend_html}
</body>
</html>
"""

with open("unix_system_calls_icicle.html", "w") as f:
    f.write(html)

print("Generated unix_system_calls_icicle.html with legend")