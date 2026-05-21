import re

path_mazes = r"C:\Users\LENOVO\OneDrive\Pictures\Desktop\Game_duaxe\mazes.txt"
path_config = r"C:\Users\LENOVO\OneDrive\Pictures\Desktop\Game_duaxe\config.py"

with open(path_mazes, "r", encoding="utf-8") as f:
    mazes_content = f.read()

with open(path_config, "r", encoding="utf-8") as f:
    config_content = f.read()

start_marker = "M1_ART ="
end_marker = "LEVELS ="
start_idx = config_content.find(start_marker)
end_idx = config_content.find(end_marker)

if start_idx != -1 and end_idx != -1:
    new_content = config_content[:start_idx] + mazes_content + "\n" + config_content[end_idx:]
    with open(path_config, "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Success: Updated config.py")
else:
    print(f"Error: Markers not found.")
