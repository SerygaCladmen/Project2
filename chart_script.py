import plotly.graph_objects as go
import math

# Create ER diagram using traditional notation with Plotly
fig = go.Figure()

# Define entity positions (rectangles)
entities = {
    'USER': {'x': 0.2, 'y': 0.7, 'width': 0.12, 'height': 0.08},
    'TASK': {'x': 0.5, 'y': 0.5, 'width': 0.12, 'height': 0.08},
    'PROJECT': {'x': 0.8, 'y': 0.7, 'width': 0.12, 'height': 0.08},
    'STATUS': {'x': 0.8, 'y': 0.3, 'width': 0.12, 'height': 0.08},
    'COMMENT': {'x': 0.2, 'y': 0.3, 'width': 0.12, 'height': 0.08}
}

# Define relationship positions (diamonds)
relationships = {
    'creates': {'x': 0.35, 'y': 0.6, 'width': 0.08, 'height': 0.06},
    'assigned': {'x': 0.35, 'y': 0.65, 'width': 0.08, 'height': 0.06},
    'participates': {'x': 0.5, 'y': 0.8, 'width': 0.08, 'height': 0.06},
    'belongs_to': {'x': 0.65, 'y': 0.6, 'width': 0.08, 'height': 0.06},
    'has_status': {'x': 0.65, 'y': 0.4, 'width': 0.08, 'height': 0.06},
    'has_comment': {'x': 0.35, 'y': 0.4, 'width': 0.08, 'height': 0.06}
}

# Define attributes for each entity (positioned around entities)
attributes = {
    'USER': [
        {'name': 'user_id', 'x': 0.1, 'y': 0.8, 'pk': True},
        {'name': 'name', 'x': 0.3, 'y': 0.8, 'pk': False},
        {'name': 'email', 'x': 0.1, 'y': 0.6, 'pk': False},
        {'name': 'role', 'x': 0.3, 'y': 0.6, 'pk': False}
    ],
    'TASK': [
        {'name': 'task_id', 'x': 0.4, 'y': 0.6, 'pk': True},
        {'name': 'title', 'x': 0.6, 'y': 0.6, 'pk': False},
        {'name': 'description', 'x': 0.4, 'y': 0.4, 'pk': False},
        {'name': 'deadline', 'x': 0.6, 'y': 0.4, 'pk': False}
    ],
    'PROJECT': [
        {'name': 'project_id', 'x': 0.9, 'y': 0.8, 'pk': True},
        {'name': 'name', 'x': 0.7, 'y': 0.8, 'pk': False},
        {'name': 'priority', 'x': 0.9, 'y': 0.6, 'pk': False}
    ],
    'STATUS': [
        {'name': 'status_id', 'x': 0.9, 'y': 0.4, 'pk': True},
        {'name': 'name', 'x': 0.7, 'y': 0.4, 'pk': False},
        {'name': 'color', 'x': 0.9, 'y': 0.2, 'pk': False}
    ],
    'COMMENT': [
        {'name': 'comment_id', 'x': 0.1, 'y': 0.4, 'pk': True},
        {'name': 'content', 'x': 0.3, 'y': 0.4, 'pk': False},
        {'name': 'created_at', 'x': 0.1, 'y': 0.2, 'pk': False}
    ]
}

# Brand colors
entity_colors = ['#1FB8CD', '#DB4545', '#2E8B57', '#5D878F', '#D2BA4C']
entity_names = list(entities.keys())

# Draw entities (rectangles)
for i, (entity, pos) in enumerate(entities.items()):
    fig.add_shape(
        type="rect",
        x0=pos['x'] - pos['width']/2,
        y0=pos['y'] - pos['height']/2,
        x1=pos['x'] + pos['width']/2,
        y1=pos['y'] + pos['height']/2,
        fillcolor=entity_colors[i % len(entity_colors)],
        line=dict(color="black", width=2)
    )
    
    # Add entity name
    fig.add_annotation(
        x=pos['x'],
        y=pos['y'],
        text=f"<b>{entity}</b>",
        showarrow=False,
        font=dict(size=12, color="black")
    )

# Draw attributes (ovals) and connect to entities
for entity, attrs in attributes.items():
    entity_pos = entities[entity]
    
    for attr in attrs:
        # Draw oval for attribute
        # Using circle approximation with scatter points
        fig.add_shape(
            type="circle",
            x0=attr['x'] - 0.03,
            y0=attr['y'] - 0.02,
            x1=attr['x'] + 0.03,
            y1=attr['y'] + 0.02,
            fillcolor="lightblue" if not attr['pk'] else "yellow",
            line=dict(color="black", width=1)
        )
        
        # Add attribute name
        fig.add_annotation(
            x=attr['x'],
            y=attr['y'],
            text=attr['name'],
            showarrow=False,
            font=dict(size=10, color="black")
        )
        
        # Connect attribute to entity with line
        fig.add_shape(
            type="line",
            x0=attr['x'], y0=attr['y'],
            x1=entity_pos['x'], y1=entity_pos['y'],
            line=dict(color="black", width=1)
        )

# Draw relationships (diamonds)
for rel_name, pos in relationships.items():
    # Create diamond shape using path
    x, y, w, h = pos['x'], pos['y'], pos['width']/2, pos['height']/2
    
    fig.add_shape(
        type="path",
        path=f"M {x-w},{y} L {x},{y+h} L {x+w},{y} L {x},{y-h} Z",
        fillcolor="#B4413C",
        line=dict(color="black", width=2)
    )
    
    # Add relationship name
    fig.add_annotation(
        x=pos['x'],
        y=pos['y'],
        text=rel_name.replace('_', ' '),
        showarrow=False,
        font=dict(size=9, color="white")
    )

# Define relationship connections and cardinalities
connections = [
    {'from': 'USER', 'rel': 'creates', 'to': 'TASK', 'card_from': '1', 'card_to': 'N'},
    {'from': 'USER', 'rel': 'assigned', 'to': 'TASK', 'card_from': '1', 'card_to': 'N'},
    {'from': 'USER', 'rel': 'participates', 'to': 'PROJECT', 'card_from': 'N', 'card_to': 'M'},
    {'from': 'TASK', 'rel': 'belongs_to', 'to': 'PROJECT', 'card_from': 'N', 'card_to': '1'},
    {'from': 'TASK', 'rel': 'has_status', 'to': 'STATUS', 'card_from': 'N', 'card_to': '1'},
    {'from': 'TASK', 'rel': 'has_comment', 'to': 'COMMENT', 'card_from': '1', 'card_to': 'N'}
]

# Draw connection lines and cardinalities
for conn in connections:
    from_pos = entities[conn['from']]
    rel_pos = relationships[conn['rel']]
    to_pos = entities[conn['to']]
    
    # Line from entity to relationship
    fig.add_shape(
        type="line",
        x0=from_pos['x'], y0=from_pos['y'],
        x1=rel_pos['x'], y1=rel_pos['y'],
        line=dict(color="black", width=2)
    )
    
    # Line from relationship to entity
    fig.add_shape(
        type="line",
        x0=rel_pos['x'], y0=rel_pos['y'],
        x1=to_pos['x'], y1=to_pos['y'],
        line=dict(color="black", width=2)
    )
    
    # Add cardinality labels
    # Near from entity
    mid_x1 = (from_pos['x'] + rel_pos['x']) / 2
    mid_y1 = (from_pos['y'] + rel_pos['y']) / 2
    fig.add_annotation(
        x=mid_x1, y=mid_y1 + 0.02,
        text=conn['card_from'],
        showarrow=False,
        font=dict(size=11, color="red")
    )
    
    # Near to entity
    mid_x2 = (rel_pos['x'] + to_pos['x']) / 2
    mid_y2 = (rel_pos['y'] + to_pos['y']) / 2
    fig.add_annotation(
        x=mid_x2, y=mid_y2 + 0.02,
        text=conn['card_to'],
        showarrow=False,
        font=dict(size=11, color="red")
    )

# Update layout
fig.update_layout(
    title="Task Management ER Diagram",
    xaxis=dict(range=[0, 1], showgrid=False, showticklabels=False, zeroline=False),
    yaxis=dict(range=[0, 1], showgrid=False, showticklabels=False, zeroline=False),
    showlegend=False,
    plot_bgcolor='white',
    width=1200,
    height=800
)

# Save as PNG and SVG
fig.write_image("task_management_er.png")
fig.write_image("task_management_er.svg", format="svg")

print("Traditional ER diagram created successfully!")