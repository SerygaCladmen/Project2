import plotly.graph_objects as go
import plotly.express as px
import math

# Define states and their positions for a UML-compliant layout
states = {
    'Initial': {'x': 0, 'y': 0, 'color': '#333333', 'type': 'initial'},
    'New': {'x': 2, 'y': 0, 'color': '#DB4545', 'type': 'state'}, 
    'In Progress': {'x': 4, 'y': 0, 'color': '#2E8B57', 'type': 'state'},
    'On Hold': {'x': 4, 'y': -2.5, 'color': '#5D878F', 'type': 'state'},
    'Completed': {'x': 6.5, 'y': 1, 'color': '#D2BA4C', 'type': 'state'},
    'Cancelled': {'x': 6.5, 'y': -1, 'color': '#B4413C', 'type': 'state'},
    'Final1': {'x': 8.5, 'y': 1, 'color': '#333333', 'type': 'final'},
    'Final2': {'x': 8.5, 'y': -1, 'color': '#333333', 'type': 'final'}
}

# Define transitions with their labels and label positions
transitions = [
    {'from': 'Initial', 'to': 'New', 'label': 'createTask', 'label_offset': (0, 0.3)},
    {'from': 'New', 'to': 'In Progress', 'label': 'startWork', 'label_offset': (0, 0.3)},
    {'from': 'In Progress', 'to': 'Completed', 'label': 'completeTask', 'label_offset': (-0.2, 0.4)},
    {'from': 'In Progress', 'to': 'On Hold', 'label': 'pauseWork', 'label_offset': (0.3, 0)},
    {'from': 'In Progress', 'to': 'Cancelled', 'label': 'cancelTask', 'label_offset': (0.2, 0.3)},
    {'from': 'On Hold', 'to': 'In Progress', 'label': 'resumeWork', 'label_offset': (-0.3, 0)},
    {'from': 'On Hold', 'to': 'Cancelled', 'label': 'cancelTask', 'label_offset': (0, -0.3)},
    {'from': 'Completed', 'to': 'Final1', 'label': '', 'label_offset': (0, 0)},
    {'from': 'Cancelled', 'to': 'Final2', 'label': '', 'label_offset': (0, 0)},
    {'from': 'Cancelled', 'to': 'New', 'label': 'reopenTask', 'label_offset': (0, -0.8)}
]

fig = go.Figure()

# Add transition arrows
for trans in transitions:
    from_state = states[trans['from']]
    to_state = states[trans['to']]
    
    # Calculate arrow position
    dx = to_state['x'] - from_state['x']
    dy = to_state['y'] - from_state['y']
    
    # Offset start and end points to account for node size
    if from_state['type'] == 'initial':
        offset_start = 0.15
    else:
        offset_start = 0.4
        
    if to_state['type'] == 'final':
        offset_end = 0.15
    else:
        offset_end = 0.4
    
    if dx != 0 or dy != 0:
        length = math.sqrt(dx**2 + dy**2)
        start_x = from_state['x'] + (dx/length) * offset_start
        start_y = from_state['y'] + (dy/length) * offset_start
        end_x = to_state['x'] - (dx/length) * offset_end
        end_y = to_state['y'] - (dy/length) * offset_end
    else:
        start_x, start_y = from_state['x'], from_state['y']
        end_x, end_y = to_state['x'], to_state['y']
    
    # Special handling for curved arrow (reopenTask)
    if trans['from'] == 'Cancelled' and trans['to'] == 'New':
        # Create curved path for reopenTask
        mid_x = (start_x + end_x) / 2
        mid_y = min(start_y, end_y) - 1.5
        
        fig.add_trace(go.Scatter(
            x=[start_x, mid_x, end_x],
            y=[start_y, mid_y, end_y],
            mode='lines',
            line=dict(color='#333333', width=2, shape='spline'),
            showlegend=False,
            hoverinfo='skip'
        ))
        
        # Add arrowhead for curved transition
        fig.add_annotation(
            x=end_x,
            y=end_y,
            ax=mid_x,
            ay=mid_y,
            xref='x', yref='y', axref='x', ayref='y',
            arrowhead=2, arrowsize=1.5, arrowwidth=2, arrowcolor='#333333',
            showarrow=True, text=''
        )
    else:
        # Add straight arrow line
        fig.add_trace(go.Scatter(
            x=[start_x, end_x],
            y=[start_y, end_y],
            mode='lines',
            line=dict(color='#333333', width=2),
            showlegend=False,
            hoverinfo='skip'
        ))
        
        # Add arrowhead for straight transitions
        if trans['label'] or trans['to'] in ['Final1', 'Final2']:
            fig.add_annotation(
                x=end_x, y=end_y, ax=start_x, ay=start_y,
                xref='x', yref='y', axref='x', ayref='y',
                arrowhead=2, arrowsize=1.5, arrowwidth=2, arrowcolor='#333333',
                showarrow=True, text=''
            )
    
    # Add transition label with better positioning
    if trans['label']:
        if trans['from'] == 'Cancelled' and trans['to'] == 'New':
            # Special position for curved transition
            label_x = (from_state['x'] + to_state['x']) / 2
            label_y = min(from_state['y'], to_state['y']) - 1.5
        else:
            label_x = (from_state['x'] + to_state['x']) / 2 + trans['label_offset'][0]
            label_y = (from_state['y'] + to_state['y']) / 2 + trans['label_offset'][1]
        
        fig.add_annotation(
            x=label_x, y=label_y,
            text=trans['label'],
            showarrow=False,
            font=dict(size=12, color='#21808d'),
            bgcolor='rgba(248,244,245,0.9)',
            bordercolor='#21808d',
            borderwidth=1,
            borderpad=2
        )

# Add state nodes with UML-compliant styling
for state_name, state_info in states.items():
    if state_info['type'] == 'initial':
        # Initial state: solid black circle
        fig.add_trace(go.Scatter(
            x=[state_info['x']], y=[state_info['y']],
            mode='markers',
            marker=dict(size=12, color='black', symbol='circle'),
            showlegend=False, hoverinfo='text',
            hovertext="Initial State"
        ))
    elif state_info['type'] == 'final':
        # Final state: double circle (outer circle)
        fig.add_trace(go.Scatter(
            x=[state_info['x']], y=[state_info['y']],
            mode='markers',
            marker=dict(size=16, color='white', symbol='circle', 
                       line=dict(width=3, color='black')),
            showlegend=False, hoverinfo='text',
            hovertext="Final State"
        ))
        # Final state: inner circle
        fig.add_trace(go.Scatter(
            x=[state_info['x']], y=[state_info['y']],
            mode='markers',
            marker=dict(size=8, color='black', symbol='circle'),
            showlegend=False, hoverinfo='skip'
        ))
    else:
        # Regular state: rounded rectangle (using rounded square marker)
        fig.add_trace(go.Scatter(
            x=[state_info['x']], y=[state_info['y']],
            mode='markers+text',
            marker=dict(
                size=35, color=state_info['color'], symbol='square',
                line=dict(width=2, color='#21808d')
            ),
            text=[state_name], textposition='middle center',
            textfont=dict(color='white', size=11, family='Arial'),
            showlegend=False, hoverinfo='text',
            hovertext=f"State: {state_name}"
        ))

# Update layout for better UML compliance
fig.update_layout(
    title='Task Lifecycle State Diagram',
    xaxis=dict(
        showgrid=False, showticklabels=False, zeroline=False,
        range=[-0.5, 9.5]
    ),
    yaxis=dict(
        showgrid=False, showticklabels=False, zeroline=False,
        range=[-4, 2.5], scaleanchor='x', scaleratio=1
    ),
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(family='Arial', size=12)
)

# Save the chart as both PNG and SVG
fig.write_image('task_lifecycle_diagram.png')
fig.write_image('task_lifecycle_diagram.svg', format='svg')

print("UML-compliant state machine diagram created successfully!")
print("States: New, In Progress, On Hold, Completed, Cancelled")
print("Events: createTask, startWork, completeTask, pauseWork, resumeWork, cancelTask, reopenTask")
print("PNG saved as: task_lifecycle_diagram.png")
print("SVG saved as: task_lifecycle_diagram.svg")