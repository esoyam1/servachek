import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Rectangle, FancyBboxPatch
import numpy as np

# Размеры помещения в мм
room_width = 12175  # ширина
room_height = 8275   # высота

# Создаем фигуру
fig, ax = plt.subplots(1, 1, figsize=(16, 12))
ax.set_xlim(0, room_width)
ax.set_ylim(0, room_height)

# Основные стены помещения
main_room = Rectangle((0, 0), room_width, room_height, 
                     linewidth=3, edgecolor='black', facecolor='none')
ax.add_patch(main_room)

# Добавляем сетку для масштаба (каждая клетка 500мм)
grid_size = 500
for x in range(0, room_width + 1, grid_size):
    ax.axvline(x, color='lightgray', alpha=0.3, linewidth=0.5)
for y in range(0, room_height + 1, grid_size):
    ax.axhline(y, color='lightgray', alpha=0.3, linewidth=0.5)

# План размещения комнат:

# 1. ПРИХОЖАЯ (входная зона)
# Размер: 3000×2500 мм (в левом нижнем углу)
entrance = Rectangle((0, 0), 3000, 2500, 
                    linewidth=2, edgecolor='blue', facecolor='lightblue', alpha=0.7)
ax.add_patch(entrance)
ax.text(1500, 1250, 'ПРИХОЖАЯ\n3000×2500', ha='center', va='center', fontsize=10, weight='bold')

# 2. КЛАДОВКА (рядом с прихожей)
# Размер: 2000×2500 мм
storage = Rectangle((3000, 0), 2000, 2500, 
                   linewidth=2, edgecolor='green', facecolor='lightgreen', alpha=0.7)
ax.add_patch(storage)
ax.text(4000, 1250, 'КЛАДОВКА\n2000×2500', ha='center', va='center', fontsize=10, weight='bold')

# 3. САНУЗЕЛ (в правом нижнем углу)
# Размер: 2500×3000 мм
bathroom = Rectangle((room_width-2500, 0), 2500, 3000, 
                    linewidth=2, edgecolor='red', facecolor='lightcoral', alpha=0.7)
ax.add_patch(bathroom)
ax.text(room_width-1250, 1500, 'САНУЗЕЛ\n2500×3000', ha='center', va='center', fontsize=10, weight='bold')

# 4. КУХНЯ (в левой части верхней зоны)
# Размер: 4000×3500 мм
kitchen = Rectangle((0, 2500), 4000, 3500, 
                   linewidth=2, edgecolor='orange', facecolor='moccasin', alpha=0.7)
ax.add_patch(kitchen)
ax.text(2000, 4250, 'КУХНЯ\n4000×3500', ha='center', va='center', fontsize=10, weight='bold')

# 5. ГОСТИНАЯ (оставшаяся площадь)
# Размер: 4675×4275 мм
living_room = Rectangle((4000, 2500), 4675, 4275, 
                       linewidth=2, edgecolor='purple', facecolor='lavender', alpha=0.7)
ax.add_patch(living_room)
ax.text(6337.5, 4637.5, 'ГОСТИНАЯ\n4675×4275', ha='center', va='center', fontsize=10, weight='bold')

# Добавляем дверные проемы
# Дверь в прихожую (вход)
door_entrance = Rectangle((room_width//2-500, 0), 1000, 100, 
                         linewidth=2, edgecolor='black', facecolor='white')
ax.add_patch(door_entrance)
ax.text(room_width//2, 50, 'ВХОД', ha='center', va='center', fontsize=8)

# Дверь между прихожей и кухней
door_entrance_kitchen = Rectangle((2500, 2400), 100, 200, 
                                 linewidth=2, edgecolor='black', facecolor='white')
ax.add_patch(door_entrance_kitchen)

# Дверь между прихожей и кладовкой
door_entrance_storage = Rectangle((2900, 1000), 200, 100, 
                                 linewidth=2, edgecolor='black', facecolor='white')
ax.add_patch(door_entrance_storage)

# Дверь между кухней и гостиной
door_kitchen_living = Rectangle((3900, 4000), 200, 100, 
                               linewidth=2, edgecolor='black', facecolor='white')
ax.add_patch(door_kitchen_living)

# Дверь в санузел
door_bathroom = Rectangle((room_width-2000, 2800), 100, 200, 
                         linewidth=2, edgecolor='black', facecolor='white')
ax.add_patch(door_bathroom)

# Настройка осей
ax.set_aspect('equal')
ax.set_xlabel('Ширина (мм)')
ax.set_ylabel('Длина (мм)')
ax.set_title('План размещения комнат\nПомещение 12175×8275 мм', fontsize=14, weight='bold')

# Добавляем размеры
ax.text(room_width//2, -500, f'Ширина помещения: {room_width} мм', ha='center', fontsize=12)
ax.text(-1000, room_height//2, f'Длина помещения: {room_height} мм', ha='center', rotation=90, fontsize=12)

# Добавляем легенду
legend_elements = [
    patches.Patch(color='lightblue', label='Прихожая (3000×2500 мм)'),
    patches.Patch(color='lightgreen', label='Кладовка (2000×2500 мм)'),
    patches.Patch(color='lightcoral', label='Санузел (2500×3000 мм)'),
    patches.Patch(color='moccasin', label='Кухня (4000×3500 мм)'),
    patches.Patch(color='lavender', label='Гостиная (4675×4275 мм)')
]
ax.legend(handles=legend_elements, loc='upper right', bbox_to_anchor=(1, 1))

plt.tight_layout()
plt.savefig('floor_plan_layout.png', dpi=300, bbox_inches='tight')
plt.show()

print("План размещения комнат создан!")
print("\nРАЗМЕРЫ КОМНАТ:")
print("1. Прихожая: 3000×2500 мм (7.5 м²)")
print("2. Кладовка: 2000×2500 мм (5 м²)")
print("3. Санузел: 2500×3000 мм (7.5 м²)")
print("4. Кухня: 4000×3500 мм (14 м²)")
print("5. Гостиная: 4675×4275 мм (20 м²)")
print(f"\nОбщая площадь: {room_width*room_height/1000000:.1f} м²")
print("Использованная площадь: 54 м²")