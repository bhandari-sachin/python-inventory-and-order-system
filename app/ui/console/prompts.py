def prompt_str(label: str) -> str:
    return input(label).strip()

def prompt_int(label: str) -> int:
    while True:
        s = input(label).strip()
        try:
            return int(s)
        except ValueError:
            print("Please enter a valid integer.")

def prompt_float(label: str) -> float:
    while True:
        s = input(label).strip()
        try:
            return float(s)
        except ValueError:
            print("Please enter a valid number.")

def pause():
    input("\nPress Enter to continue...")
