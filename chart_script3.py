import plotly.graph_objects as go
import plotly.io as pio

# Create UML class diagram using Plotly since mermaid service is unavailable
fig = go.Figure()

# Define class positions
classes = {
    'User': {'x': 1, 'y': 8, 'width': 2.5, 'height': 3},
    'Task': {'x': 6, 'y': 8, 'width': 2.5, 'height': 3.5},
    'Project': {'x': 11, 'y': 8, 'width': 2.5, 'height': 3},
    'Comment': {'x': 6, 'y': 3, 'width': 2.5, 'height': 2.5},
    'TaskService': {'x': 1, 'y': 3, 'width': 2.5, 'height': 2.5},
    'ProjectMgr': {'x': 11, 'y': 3, 'width': 2.5, 'height': 2},
    'NotifyService': {'x': 16, 'y': 8, 'width': 2.5, 'height': 2}
}

# Class details
class_details = {
    'User': ['id: int', 'name: string', 'email: string', 'role: string', 'createdAt: datetime', '', 'createTask()', 'assignTask()', 'updateProfile()', 'login()', 'logout()'],
    'Task': ['id: int', 'title: string', 'desc: string', 'status: string', 'priority: string', 'dueDate: datetime', 'createdAt: datetime', 'updatedAt: datetime', '', 'updateStatus()', 'setDueDate()', 'addComment()', 'assignUser()', 'updatePrio()'],
    'Project': ['id: int', 'name: string', 'desc: string', 'startDate: datetime', 'endDate: datetime', 'status: string', 'createdAt: datetime', '', 'createTask()', 'addMember()', 'updateStatus()', 'genReport()', 'setDeadline()'],
    'Comment': ['id: int', 'text: string', 'createdAt: datetime', 'authorId: int', 'taskId: int', '', 'editText()', 'delete()', 'getAuthor()'],
    'TaskService': ['validateData()', 'createTask()', 'updateTask()', 'deleteTask()', 'assignTask()'],
    'ProjectMgr': ['createProject()', 'assignMembers()', 'genReports()', 'trackProgress()'],
    'NotifyService': ['sendNotify()', 'notifyDeadline()', 'notifyStatus()']
}

# Colors for different types
colors = ['#1FB8CD', '#DB4545', '#2E8B57', '#5D878F', '#D2BA4C', '#B4413C', '#964325']

# Draw class rectangles and text
for i, (class_name, pos) in enumerate(classes.items()):
    color = colors[i % len(colors)]
    
    # Main class rectangle
    fig.add_shape(
        type="rect",
        x0=pos['x'], y0=pos['y'],
        x1=pos['x'] + pos['width'], y1=pos['y'] + pos['height'],
        fillcolor=color,
        opacity=0.3,
        line=dict(color=color, width=2)
    )
    
    # Class name header
    fig.add_shape(
        type="rect",
        x0=pos['x'], y0=pos['y'] + pos['height'] - 0.4,
        x1=pos['x'] + pos['width'], y1=pos['y'] + pos['height'],
        fillcolor=color,
        opacity=0.6,
        line=dict(color=color, width=2)
    )
    
    # Class name text
    fig.add_annotation(
        x=pos['x'] + pos['width']/2,
        y=pos['y'] + pos['height'] - 0.2,
        text=f"<b>{class_name}</b>",
        showarrow=False,
        font=dict(size=12, color="white"),
        bgcolor=color,
        bordercolor=color
    )
    
    # Class details
    details = class_details[class_name]
    y_offset = pos['height'] - 0.6
    for detail in details[:min(len(details), 10)]:  # Limit to prevent overcrowding
        if detail == '':
            y_offset -= 0.15
            # Add separator line
            fig.add_shape(
                type="line",
                x0=pos['x'] + 0.1, y0=pos['y'] + y_offset + 0.05,
                x1=pos['x'] + pos['width'] - 0.1, y1=pos['y'] + y_offset + 0.05,
                line=dict(color=color, width=1)
            )
        else:
            fig.add_annotation(
                x=pos['x'] + 0.1,
                y=pos['y'] + y_offset,
                text=detail,
                showarrow=False,
                font=dict(size=8),
                xanchor="left"
            )
        y_offset -= 0.2

# Add relationship lines
relationships = [
    ('User', 'Task', 'creates'),
    ('Task', 'Project', 'belongs'),
    ('Task', 'Comment', 'has'),
    ('User', 'Project', 'member'),
    ('TaskService', 'Task', 'manages'),
    ('ProjectMgr', 'Project', 'manages'),
    ('NotifyService', 'User', 'notifies')
]

for rel in relationships:
    from_class, to_class, label = rel
    from_pos = classes[from_class]
    to_pos = classes[to_class]
    
    # Calculate connection points
    from_x = from_pos['x'] + from_pos['width']/2
    from_y = from_pos['y'] + from_pos['height']/2
    to_x = to_pos['x'] + to_pos['width']/2
    to_y = to_pos['y'] + to_pos['height']/2
    
    # Draw relationship line
    fig.add_shape(
        type="line",
        x0=from_x, y0=from_y,
        x1=to_x, y1=to_y,
        line=dict(color="#333333", width=2)
    )
    
    # Add relationship label
    mid_x = (from_x + to_x) / 2
    mid_y = (from_y + to_y) / 2
    fig.add_annotation(
        x=mid_x,
        y=mid_y,
        text=label,
        showarrow=False,
        font=dict(size=8),
        bgcolor="white",
        bordercolor="#333333",
        borderwidth=1
    )

# Update layout
fig.update_layout(
    title="Task Mgmt System UML",
    showlegend=False,
    xaxis=dict(visible=False, range=[0, 20]),
    yaxis=dict(visible=False, range=[1, 12]),
    plot_bgcolor='white',
    paper_bgcolor='white'
)

# Save as PNG and SVG
fig.write_image("task_uml_diagram.png")
fig.write_image("task_uml_diagram.svg", format="svg")

print("UML class diagram created successfully using Plotly!")