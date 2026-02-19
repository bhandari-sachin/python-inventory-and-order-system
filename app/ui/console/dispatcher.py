from typing import Callable, Dict, Tuple

Action = Callable[[], bool]  # return True to exit menu

def run_menu(title: str, actions: Dict[str, Tuple[str, Action]]) -> None:
    while True:
        print(f"\n=== {title} ===")
        for key, (label, _) in actions.items():
            print(f"{key}) {label}")
        choice = input("Select: ").strip()
        action = actions.get(choice)
        if not action:
            print("Invalid choice.")
            continue
        if action[1]():
            return
