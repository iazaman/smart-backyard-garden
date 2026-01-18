import json

def load_plants():
    with open("plants.json", "r") as file:
        return json.load(file)

def show_watering_schedule(plants):
    print("\n🌱 Backyard Garden Watering Schedule:\n")
    
    for plant, info in plants.items():
        print(f"- {plant.title()}: Water {info['water']}")

def main():
    plants = load_plants()
    show_watering_schedule(plants)

if __name__ == "__main__":
    main()
