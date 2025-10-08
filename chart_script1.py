import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Загружаем данные из файла
df = pd.read_csv('sequence_diagram_data.csv')
print("Данные из файла:")
print(df)

# Создаем визуализацию последовательности как горизонтальную диаграмму
fig = go.Figure()

# Определяем участников и их позиции
participants = ['User', 'UI', 'TaskController', 'TaskService', 'Database']
participant_positions = {name: i for i, name in enumerate(participants)}

# Цвета для стрелок
colors = ['#1FB8CD', '#DB4545', '#2E8B57', '#5D878F', '#D2BA4C']

# Добавляем вертикальные линии для каждого участника
for i, participant in enumerate(participants):
    fig.add_shape(
        type="line",
        x0=i, y0=-0.5, x1=i, y1=len(df) + 0.5,
        line=dict(color="grey", width=2, dash="dash")
    )
    
    # Добавляем заголовки участников
    fig.add_annotation(
        x=i, y=len(df) + 0.8,
        text=participant,
        showarrow=False,
        font=dict(size=12, color="black"),
        bgcolor="lightgray",
        bordercolor="black",
        borderwidth=1
    )

# Добавляем стрелки для взаимодействий
for idx, row in df.iterrows():
    from_pos = participant_positions[row['From']]
    to_pos = participant_positions[row['To']]
    y_pos = len(df) - idx - 1
    
    # Цвет для стрелки
    color = colors[idx % len(colors)]
    
    # Определяем направление стрелки
    if 'return' in row['Action'].lower() or 'created' in row['Action'].lower() or 'object' in row['Action'].lower() or 'response' in row['Action'].lower() or 'confirmation' in row['Action'].lower():
        # Ответные сообщения - пунктирная стрелка
        line_style = "dash"
    else:
        # Запросы - сплошная стрелка  
        line_style = "solid"
    
    # Добавляем стрелку
    fig.add_annotation(
        x=to_pos, y=y_pos,
        ax=from_pos, ay=y_pos,
        xref="x", yref="y",
        axref="x", ayref="y", 
        arrowhead=2,
        arrowwidth=2,
        arrowcolor=color,
        text=f"{idx+1}. {row['Action'][:15]}",
        textangle=0,
        showarrow=True,
        font=dict(size=10, color=color),
        bgcolor="white",
        bordercolor=color,
        borderwidth=1
    )

# Настройка осей и макета
fig.update_layout(
    title="Task Creation Sequence",
    xaxis=dict(
        showgrid=False,
        showticklabels=False,
        range=[-0.5, len(participants) - 0.5]
    ),
    yaxis=dict(
        showgrid=False,
        showticklabels=False,
        range=[-0.5, len(df) + 1]
    ),
    plot_bgcolor="white",
    showlegend=False,
    height=600,
    width=800
)

# Сохранение диаграммы
fig.write_image("sequence_diagram.png")
fig.write_image("sequence_diagram.svg", format="svg")

print("Диаграмма последовательности создана и сохранена как sequence_diagram.png и sequence_diagram.svg")