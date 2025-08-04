import os
import importlib

SKILLS_DIR = os.path.join(os.path.dirname(__file__), "..", "skills")
SKILL_MODULE_PREFIX = "nova.skills"
loaded_skills = {}

def load_skills():
    print("Nova: Initializing skill modules...")

    for file in os.listdir(SKILLS_DIR):
        if file.endswith(".py") and not file.startswith("_"):
            module_name = file[:-3]
            module_path = f"{SKILL_MODULE_PREFIX}.{module_name}"

            try:
                module = importlib.import_module(module_path)
                if hasattr(module, "handle"):
                    loaded_skills[module_name] = module.handle
                    print(f"Nova: Skill '{module_name}' integrated successfully.")
                else:
                    print(f"Nova: Skill '{module_name}' ignored — no handle() method found.")
            except Exception as e:
                print(f"[Skill Load Error] {module_name}: {e}")

def route_command(command: str) -> bool:
    for name, handler in loaded_skills.items():
        try:
            if handler(command):
                print(f"Nova: Routed to skill '{name}'.")
                return True
        except Exception as e:
            print(f"[Skill Error] {name}: {e}")
    return False
