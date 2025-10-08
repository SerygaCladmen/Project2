import plotly.graph_objects as go
import networkx as nx
import numpy as np

# Create a directed graph to represent the system
G = nx.DiGraph()

# Define components and their types
components = {
    'User Interface': 'input_output',
    'Auth Service': 'process', 
    'Task Controller': 'process',
    'Project Controller': 'process',
    'Business Logic': 'process',
    'Data Access': 'process',
    'Database': 'storage',
    'Notification': 'process',
    'Reporting': 'process'
}

# Add nodes to graph
for comp, comp_type in components.items():
    G.add_node(comp, type=comp_type)

# Define connections (bidirectional marked with both directions)
connections = [
    ('User Interface', 'Auth Service'),
    ('Auth Service', 'User Interface'),
    ('User Interface', 'Task Controller'),
    ('Task Controller', 'User Interface'),
    ('Task Controller', 'Business Logic'),
    ('Business Logic', 'Task Controller'),
    ('User Interface', 'Project Controller'),
    ('Project Controller', 'User Interface'),
    ('Project Controller', 'Business Logic'),
    ('Business Logic', 'Project Controller'),
    ('Business Logic', 'Data Access'),
    ('Data Access', 'Business Logic'),
    ('Data Access', 'Database'),
    ('Database', 'Data Access'),
    ('Business Logic', 'Notification'),
    ('Business Logic', 'Reporting')
]

# Add edges to graph
G.add_edges_from(connections)

# Use spring layout for positioning
pos = nx.spring_layout(G, k=3, iterations=50, seed=42)

# Create edge traces
edge_x = []
edge_y = []
for edge in G.edges():
    x0, y0 = pos[edge[0]]
    x1, y1 = pos[edge[1]]
    edge_x.extend([x0, x1, None])
    edge_y.extend([y0, y1, None])

edge_trace = go.Scatter(x=edge_x, y=edge_y,
                       line=dict(width=2, color='#5D878F'),
                       hoverinfo='none',
                       mode='lines')

# Define colors for different component types
type_colors = {
    'input_output': '#1FB8CD',  # Strong cyan for I/O
    'process': '#2E8B57',       # Sea green for processes  
    'storage': '#D2BA4C'        # Moderate yellow for storage
}

# Create node traces for each component type
node_traces = []
for comp_type, color in type_colors.items():
    # Get nodes of this type
    nodes_of_type = [node for node, data in G.nodes(data=True) if data['type'] == comp_type]
    
    if nodes_of_type:
        node_x = [pos[node][0] for node in nodes_of_type]
        node_y = [pos[node][1] for node in nodes_of_type]
        
        # Different shapes for different types
        if comp_type == 'input_output':
            symbol = 'diamond'
            size = 25
        elif comp_type == 'storage':
            symbol = 'circle'
            size = 30
        else:  # process
            symbol = 'square'
            size = 25
            
        node_trace = go.Scatter(x=node_x, y=node_y,
                               mode='markers+text',
                               hoverinfo='text',
                               text=nodes_of_type,
                               textposition='middle center',
                               textfont=dict(size=10, color='white'),
                               marker=dict(symbol=symbol,
                                         size=size,
                                         color=color,
                                         line=dict(width=2, color='white')),
                               name=comp_type.replace('_', ' ').title(),
                               hovertext=[f'{node}<br>Type: {comp_type.replace("_", " ").title()}' 
                                        for node in nodes_of_type])
        node_traces.append(node_trace)

# Create figure
fig = go.Figure(data=[edge_trace] + node_traces)

# Update layout
fig.update_layout(
    title='Task Mgmt System Schema',
    showlegend=True,
    hovermode='closest',
    annotations=[dict(
        text="Components and data flows",
        showarrow=False,
        xref="paper", yref="paper",
        x=0.005, y=-0.002,
        xanchor='left', yanchor='bottom',
        font=dict(color='gray', size=10)
    )],
    xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
    yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
    legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5)
)

# Save the chart
fig.write_image('task_management_schema.png')
fig.write_image('task_management_schema.svg', format='svg')

print("Functional schema diagram created successfully!")