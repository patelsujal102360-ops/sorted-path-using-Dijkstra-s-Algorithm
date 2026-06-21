
# data.py

# Map of cities and edges
cities = {
    "Neverland": ["Skull Rock", "Mermaid Lagoon"],
    "Skull Rock": ["Neverland", "Lost Boys Hideout"],
    "Mermaid Lagoon": ["Neverland", "Lost Boys Hideout"],
    "Lost Boys Hideout": ["Skull Rock", "Mermaid Lagoon", "Jakes Ship"],
    "Jakes Ship": ["Lost Boys Hideout"]
}

# Edge weights (distance/time/cost)
weights = {
    ("Neverland", "Skull Rock"): 5,
    ("Neverland", "Mermaid Lagoon"): 7,
    ("Skull Rock", "Lost Boys Hideout"): 3,
    ("Mermaid Lagoon", "Lost Boys Hideout"): 2,
    ("Lost Boys Hideout", "Jakes Ship"): 6
}

# Treasures in each city
treasures = {
    "Neverland": 10,
    "Skull Rock": 20,
    "Mermaid Lagoon": 15,
    "Lost Boys Hideout": 25,
    "Jakes Ship": 50
}
