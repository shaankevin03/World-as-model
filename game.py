import pygame
from llm_physics import compute_physics

# --------------------------------------------------
# CONFIG
# --------------------------------------------------
GRID_SIZE = 5
CELL_SIZE = 100
WINDOW_SIZE = GRID_SIZE * CELL_SIZE

# --------------------------------------------------
# INIT
# --------------------------------------------------
pygame.init()
screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
pygame.display.set_caption("LLM Physics Engine (Gemini + LangChain)")
clock = pygame.time.Clock()

# --------------------------------------------------
# WORLD STATE
# --------------------------------------------------
world_state = {
    "entities": [
        {
            "id": "box",
            "type": "wooden_box",
            "position": [1, 2],
            "integrity": 1.0,
            "status": "intact"
        },
        {
            "id": "fire",
            "type": "fire",
            "position": [3, 2]
        }
    ]
}

# --------------------------------------------------
# DRAWING
# --------------------------------------------------
def draw_grid():
    for x in range(GRID_SIZE):
        for y in range(GRID_SIZE):
            rect = pygame.Rect(
                x * CELL_SIZE,
                y * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )
            pygame.draw.rect(screen, (180, 180, 180), rect, 1)

def draw_entities():
    for e in world_state["entities"]:
        x, y = e["position"]
        rect = pygame.Rect(
            x * CELL_SIZE + 10,
            y * CELL_SIZE + 10,
            CELL_SIZE - 20,
            CELL_SIZE - 20
        )

        if e["type"] == "fire":
            pygame.draw.rect(screen, (255, 80, 0), rect)
        else:
            color = (160, 82, 45)
            if e["status"] == "burning":
                color = (255, 140, 0)
            pygame.draw.rect(screen, color, rect)

# --------------------------------------------------
# APPLY PHYSICS
# --------------------------------------------------
def apply_delta(delta: dict):
    for change in delta["state_changes"]:
        for e in world_state["entities"]:
            if e["id"] == change["id"]:
                for k, v in change["update"].items():
                    e[k] = v

    print("LLM:", delta["explanation"])

# --------------------------------------------------
# GAME LOOP
# --------------------------------------------------
running = True
while running:
    screen.fill((30, 30, 30))
    draw_grid()
    draw_entities()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            dx, dy = 0, 0
            if event.key == pygame.K_UP:
                dy = -1
            elif event.key == pygame.K_DOWN:
                dy = 1
            elif event.key == pygame.K_LEFT:
                dx = -1
            elif event.key == pygame.K_RIGHT:
                dx = 1
            else:
                continue

            action = {
                "type": "move",
                "entity": "box",
                "delta": [dx, dy]
            }

            delta = compute_physics(world_state, action)
            apply_delta(delta)

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
