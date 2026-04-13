import time

def move_agent(grid, path):
    for step in path:
        print(f"Moving to {step}")
        time.sleep(0.2)