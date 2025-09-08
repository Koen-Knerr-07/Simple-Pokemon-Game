import math, random
#Global variables
OP_SPEEDD = 1
Moves_used = "i"
PL_Damage = "i"
items = []
#EVs and IVs for allpokemon
EV = 85
HIV = 7
AIV = 27
DIV = 31
SIV = 2
#Moves for all pokemon
move_data = {
  # Bug-type moves
  "U-Turn": {"type": "bug", "power": 80, "name": "U-Turn", "description": "It is a bug-type move. It does 80 damage."},
  "Infestation": {"type": "bug", "power": 60, "name": "Infestation", "description": "It is a bug-type move. It does 60 damage."},
  "Pin Missile": {"type": "bug", "power": 75, "name": "Pin Missile", "description": "It is a bug-type move. It does 25 damage."},
  "Bug Buzz": {"type": "bug", "power": 90, "name": "Bug Buzz", "description": "It is a bug-type move. It does 90 damage."},
  
  # Dark-type moves
  "Bite": {"type": "dark", "power": 60, "name": "Bite", "description": "It is a dark-type move. It does 60 damage."},
  "Payback": {"type": "dark", "power": 60, "name": "Payback", "description": "It is a dark-type move. It does 60 damage."},
  "Assurance": {"type": "dark", "power": 60, "name": "Assurance", "description": "It is a dark-type move. It does 60 damage."},
  "Dark Pulse": {"type": "dark", "power": 80, "name": "Dark Pulse", "description": "It is a dark-type move. It does 80 damage."},
  "Sucker Punch": {"type": "dark", "power": 70, "name": "Sucker Punch", "description": "It is a dark-type move. It does 70 damage."},
  "Crunch": {"type": "dark", "power": 80, "name": "Crunch", "description": "It is a dark-type move. It does 80 damage."},
  
  # Dragon-type moves
  "Dragon Pulse": {"type": "dragon", "power": 85, "name": "Dragon Pulse", "description": "It is a dragon-type move. It does 85 damage."},
  "Dragon Rush": {"type": "dragon", "power": 100, "name": "Dragon Rush", "description": "It is a dragon-type move. It does 100 damage."},
  
  # Electric-type moves
  "Shock Wave": {"type": "electric", "power": 60, "name": "Shock Wave", "description": "It is an electric-type move. It does 60 damage."},
  "Wild Charge": {"type": "electric", "power": 90, "name": "Wild Charge", "description": "It is an electric-type move. It does 90 damage."},
  "Thunder": {"type": "electric", "power": 110, "name": "Thunder", "description": "It is an electric-type move. It does 110 damage."},
  "Thunder Fang": {"type": "electric", "power": 65, "name": "Thunder Fang", "description": "It is an electric-type move. It does 65 damage."},
  
  # Fairy-type moves
  "Dazzling Gleam": {"type": "fairy", "power": 80, "name": "Dazzling Gleam", "description": "It is a fairy-type move. It does 80 damage."},
  
  # Fighting-type moves
  "Double Kick": {"type": "fighting", "power": 60, "name": "Double Kick", "description": "It is a fighting-type move. It does 60 damage."},
  "Close Combat": {"type": "fighting", "power": 110, "name": "Close Combat", "description": "It is a fighting-type move. It does 110 damage."},
  "Low Sweep": {"type": "fighting", "power": 65, "name": "Low Sweep", "description": "It is a fighting-type move. It does 65 damage."},
  "Karate Chop": {"type": "fighting", "power": 50, "name": "Karate Chop", "description": "It is a fighting-type move. It does 50 damage."},
  "Aura Sphere": {"type": "fighting", "power": 80, "name": "Aura Sphere", "description": "It is a fighting-type move. It does 80 damage."},
  "Focus Punch": {"type": "fighting", "power": 150, "name": "Focus Punch", "description": "It is a fighting-type move. It does 150 damage."},
  "Mach Punch": {"type": "fighting", "power": 40, "name": "Mach Punch", "description": "It is a fighting-type move. It does 40 damage."},
  "Force Palm": {"type": "fighting", "power": 60, "name": "Force Palm", "description": "It is a fighting-type move. It does 60 damage."},
  
  # Fire-type moves
  "Ember": {"type": "fire", "power": 40, "name": "Ember", "description": "It is a fire-type move. It does 40 damage."},
  "Flame Charge": {"type": "fire", "power": 50, "name": "Flame Charge", "description": "It is a fire-type move. It does 50 damage."},
  "Flame Wheel": {"type": "fire", "power": 60, "name": "Flame Wheel", "description": "It is a fire-type move. It does 60 damage."},
  "Flare Blitz": {"type": "fire", "power": 100, "name": "Flare Blitz", "description": "It is a fire-type move. It does 100 damage."},
  "Flamethrower": {"type": "fire", "power": 90, "name": "Flamethrower", "description": "It is a fire-type move. It does 90 damage."},
  "Sacred Fire": {"type": "fire", "power": 100, "name": "Sacred Fire", "description": "It is a fire-type move. It does 100 damage."},
  
  # Flying-type moves
  "Pluck": {"type": "flying", "power": 60, "name": "Pluck", "description": "It is a flying-type move. It does 60 damage."},
  "Aerial Ace": {"type": "flying", "power": 60, "name": "Aerial Ace", "description": "It is a flying-type move. It does 60 damage."},
  "Acrobatics": {"type": "flying", "power": 55, "name": "Acrobatics", "description": "It is a flying-type move. It does 55 damage."},
  "Drill Peck": {"type": "flying", "power": 80, "name": "Drill Peck", "description": "It is a flying-type move. It does 80 damage."},
  "Air Slash": {"type": "flying", "power": 75, "name": "Air Slash", "description": "It is a flying-type move. It does 75 damage."},
  "Brave Bird": {"type": "flying", "power": 120, "name": "Brave Bird", "description": "It is a flying-type move. It does 120 damage."},
  "Peck": {"type": "flying", "power": 30, "name": "Peck", "description": "It is a flying-type move. It does 30 damage."},
  "Gust": {"type": "flying", "power": 40, "name": "Gust", "description": "It is a flying-type move. It does 40 damage."},
  
  # Ghost-type moves
  "Spirit Shackle": {"type": "ghost", "power": 80, "name": "Spirit Shackle", "description": "It is a ghost-type move. It does 80 damage."},
  "Shadow Claw": {"type": "ghost", "power": 70, "name": "Shadow Claw", "description": "It is a ghost-type move. It does 70 damage."},
  "Hex": {"type": "ghost", "power": 65, "name": "Hex", "description": "It is a ghost-type move. It does 65 damage."},
  "Shadow Ball": {"type": "ghost", "power": 80, "name": "Shadow Ball", "description": "It is a ghost-type move. It does 80 damage."},
  
  # Grass-type moves
  "Leafage": {"type": "grass", "power": 40, "name": "Leafage", "description": "It is a grass-type move. It does 40 damage."},
  "Razor Leaf": {"type": "grass", "power": 55, "name": "Razor Leaf", "description": "It is a grass-type move. It does 55 damage."},
  "Leaf Blade": {"type": "grass", "power": 90, "name": "Leaf Blade", "description": "It is a grass-type move. It does 90 damage."},
  "Energy Ball": {"type": "grass", "power": 90, "name": "Energy Ball", "description": "It is a grass-type move. It does 90 damage."},
  "Leaf Storm": {"type": "grass", "power": 130, "name": "Leaf Storm", "description": "It is a grass-type move. It does 130 damage."},
  "Apple Acid": {"type": "grass", "power": 80, "name": "Apple Acid", "description": "It is a grass-type move. It does 80 damage."},
  "Wood Hammer": {"type": "grass", "power": 120, "name": "Wood Hammer", "description": "It is a grass-type move. It does 120 damage."},
  "Absorb": {"type": "grass", "power": 30, "name": "Absorb", "description": "It is a grass-type move. It does 30 damage."},
  "Mega Drain": {"type": "grass", "power": 60, "name": "Mega Drain", "description": "It is a grass-type move. It does 60 damage."},
  "Energy Ball": {"type": "grass", "power": 90, "name": "Energy Ball", "description": "It is a grass-type move. It does 90 damage."},
  "Seed Bomb": {"type": "grass", "power": 70, "name": "Seed Bomb", "description": "It is a grass-type move. It does 70 damage."},
  
  # Ground-type moves
  "Dig": {"type": "ground", "power": 70, "name": "Dig", "description": "It is a ground-type move. It does 70 damage."},
  "Earthquake": {"type": "ground", "power": 100, "name": "Earthquake", "description": "It is a ground-type move. It does 100 damage."},
  
  # Ice-type moves
  "Icy Wind": {"type": "ice", "power": 60, "name": "Icy Wind", "description": "It is an ice-type move. It does 60 damage."},
  "Ice Beam": {"type": "ice", "power": 90, "name": "Ice Beam", "description": "It is an ice-type move. It does 90 damage."},
  "Blizzard": {"type": "ice", "power": 110, "name": "Blizzard", "description": "It is an ice-type move. It does 110 damage."},
  
  # Normal-type moves
  "Scratch": {"type": "normal", "power": 40, "name": "Scratch", "description": "It is a normal-type move. It does 40 damage."},
  "Tackle": {"type": "normal", "power": 40, "name": "Tackle", "description": "It is a normal-type move. It does 40 damage."},
  "Quick Attack": {"type": "normal", "power": 40, "name": "Quick Attack", "description": "It is a normal-type move. It does 40 damage."},
  "Vice Grip": {"type": "normal", "power": 55, "name": "Vice Grip", "description": "It is a normal-type move. It does 55 damage."},
  "Take Down": {"type": "normal", "power": 70, "name": "Take Down", "description": "It is a normal-type move. It does 70 damage."},
  "Facade": {"type": "normal", "power": 70, "name": "Facade", "description": "It is a normal-type move. It does 70 damage."},
  "Fury Swipes": {"type": "normal", "power": 48, "name": "Fury Swipes", "description": "It is a normal-type move. It does 48 damage."},
  "Extreme Speed": {"type": "normal", "power": 80, "name": "Extreme Speed", "description": "It is a normal-type move. It does 80 damage."},
  "Fury Attack": {"type": "normal", "power": 60, "name": "Fury Attack", "description": "It is a normal-type move. It does 60 damage."},  
  "Selfdestruct": {"type": "normal", "power": 200, "name": "Selfdestruct", "description": "It is a normal-type move. It does 200 damage."},
  "Giga Impact": {"type": "normal", "power": 150, "name": "Giga Impact", "description": "It is a normal-type move. It does 150 damage."},
  
  
  # Poison-type moves
  "Sludge": {"type": "poison", "power": 65, "name": "Sludge", "description": "It is a poison-type move. It does 65 damage."},
  "Sludge Bomb": {"type": "poison", "power": 90, "name": "Sludge Bomb", "description": "It is a poison-type move. It does 90 damage."},
  "Venoshock": {"type": "poison", "power": 80, "name": "Venoshock", "description": "It is a poison-type move. It does 65 damage."},
  "Poison Sting": {"type": "poison", "power": 25, "name": "Poison Sting", "description": "It is a poison-type move. It does 25 damage."},
  
  # Psychic-type moves
  "Zen Headbutt": {"type": "psychic", "power": 80, "name": "Zen Headbutt", "description": "It is a psychic-type move. It does 80 damage."},
  "Psychic": {"type": "psychic", "power": 90, "name": "Psychic", "description": "It is a psychic-type move. It does 90 damage."},
  "Psybeam": {"type": "psychic", "power": 65, "name": "Psybeam", "description": "It is a psychic-type move. It does 65 damage."},
  "Extrasensory": {"type": "psychic", "power": 80, "name": "Extrasensory", "description": "It is a psychic-type move. It does 80 damage."},
  "Confusion": {"type": "psychic", "power": 50, "name": "Confusion", "description": "It is a psychic-type move. It does 50 damage."},
  
  # Rock-type moves
  "Stone Edge": {"type": "rock", "power": 90, "name": "Stone Edge", "description": "It is a rock-type move. It does 90 damage."},
  "Rollout": {"type": "rock", "power": 60, "name": "Rollout", "description": "It is a rock-type move. It does 30 damage."}, 
  
  # Steel-type moves
  "Metal Claw": {"type": "steel", "power": 50, "name": "Metal Claw", "description": "It is a steel-type move. It does 50 damage."},
  "Steel Wing": {"type": "steel", "power": 70, "name": "Steel Wing", "description": "It is a steel-type move. It does 70 damage."},
  "Iron Head": {"type": "steel", "power": 80, "name": "Iron Head", "description": "It is a steel-type move. It does 80 damage."},
  "Flash Cannon": {"type": "steel", "power": 80, "name": "Flash Cannon", "description": "It is a steel-type move. It does 80 damage."},
  "Silver Wind": {"type": "steel", "power": 60, "name": "Silver Wind", "description": "It is a steel-type move. It does 60 damage."},
  
  # Water-type moves
  "Water Gun": {"type": "water", "power": 40, "name": "Water Gun", "description": "It is a water-type move. It does 40 damage."},
  "Water Pulse": {"type": "water", "power": 60, "name": "Water Pulse", "description": "It is a water-type move. It does 60 damage."},
  "Bubble Beam": {"type": "water", "power": 65, "name": "Bubble Beam", "description": "It is a water-type move. It does 65 damage."},
  "Hydro Pump": {"type": "water", "power": 110, "name": "Hydro Pump", "description": "It is a water-type move. It does 110 damage."},
  "Bubble": {"type": "water", "power": 40, "name": "Bubble", "description": "It is a water-type move. It does 40 damage."},
  "Surf": {"type": "water", "power": 90, "name": "Surf", "description": "It is a water-type move. It does 90 damage."},
  "Scald": {"type": "water", "power": 80, "name": "Scald", "description": "It is a water-type move. It does 80 damage."},
  
  # Stat-changing moves
  "Leer": {"type": "stat", "power": 0, "name": "Leer", "description": "It lowers your opponent's defence"},
  "Swords Dance": {"type": "stat", "power": 0, "name": "Swords Dance", "description": "It sharply raises your attack"},
  "Growl": {"type": "stat", "power": 0, "name": "Growl", "description": "It lowers your opponent's attack"},
  "Feather Dance": {"type": "stat", "power": 0, "name": "Feather Dance", "description": "It harshly lowers your opponent's attack"},
  "Swagger": {"type": "stat", "power": 0, "name": "Swagger", "description": "It raises your attack and lowers your opponent's attack"},
  "Withdraw": {"type": "stat", "power": 0, "name": "Withdraw", "description": "It raises your defence"},
  "Dragon Dance": {"type": "stat", "power": 0, "name": "Dragon Dance", "description": "It raises your attack and speed"},
  "Shell Smash": {"type": "stat", "power": 0, "name": "Shell Smash", "description": "It lowers your defence, but sharply raises your speed and attack"},
  "Scary Face": {"type": "stat", "power": 0, "name": "Scary Face", "description": "It sharply lowers your opponent's speed"},
  "Hone Claws": {"type": "stat", "power": 0, "name": "Hone Claws", "description": "It raises your attack"},
  "Nasty Plot": {"type": "stat", "power": 0, "name": "Nasty Plot", "description": "It sharply raises your attack"},
  "Curse": {"type": "stat", "power": 0, "name": "Curse", "description": "It raises your attack and defence but lowers your speed"},
  "Howl": {"type": "stat", "power": 0, "name": "Howl", "description": "It raises your attack"},
  "Amnesia": {"type": "stat", "power": 0, "name": "Amnesia", "description": "It sharply raises your  defence"},
  "Calm Mind": {"type": "stat", "power": 0, "name": "Calm Mind", "description": "It raises your attack and defence"},
  "Screech": {"type": "stat", "power": 0, "name": "Screech", "description": "It harshly lowers your opponent's defence"},
  "String Shot": {"type": "stat", "power": 0, "name": "String Shot", "description": "It lowers your opponent's speed"},
  "Quiver Dance": {"type": "stat", "power": 0, "name": "Quiver Dance", "description": "It raises your attack, speed, and defence"},
  "Iron Defence": {"type": "stat", "power": 0, "name": "Iron Defence", "description": "It sharply raises your defence"},
  "Growth": {"type": "stat", "power": 0, "name": "Growth", "description": "It raises your attack"},
  "Bulk Up": {"type": "stat", "power": 0, "name": "Bulk Up", "description": "It raises your attack and your defence"},
  "Harden": {"type": "stat", "power": 0, "name": "Harden", "description": "It raises your defence"},
  # Special case
  "Nothing": {"type": "i", "power": 0, "name": "Nothing", "description": "It does nothing"},
}

#Learnset dictionaries for each pokemon
Chimchar_Learn_Set = {
  0: {"move": move_data["Scratch"], "level": 0, "learned": "yes"},
  1: {"move": move_data["Leer"], "level": 1, "learned": "yes"},
  2: {"move": move_data["Ember"], "level": 7, "learned": "no"}
}

Monferno_Learn_Set = {
  0: {"move": move_data["Double Kick"], "level": 14, "learned": "no"},
  1: {"move": move_data["Fury Swipes"], "level": 16, "learned": "no"},
  2: {"move": move_data["Flame Wheel"], "level": 19, "learned": "no"},
  3: {"move": move_data["Swords Dance"], "level": 25, "learned": "no"}
}

Infernape_Learn_Set = {
  0: {"move": move_data["Close Combat"], "level": 36, "learned": "no"},
  1: {"move": move_data["Dig"], "level": 38, "learned": "no"},
  2: {"move": move_data["Flare Blitz"], "level": 40, "learned": "no"},
  3: {"move": move_data["Stone Edge"], "level": 45, "learned": "no"}
}

Rowlet_Learn_Set = {
  0: {"move": move_data["Tackle"], "level": 0, "learned": "yes"},
  1: {"move": move_data["Growl"], "level": 1, "learned": "yes"},
  2: {"move": move_data["Leafage"], "level": 7, "learned": "no"},
  3: {"move": move_data["Aerial Ace"], "level": 12, "learned": "no"}
}

Dartrix_Learn_Set = {
  0: {"move": move_data["Pluck"], "level": 17, "learned": "no"},
  1: {"move": move_data["Shadow Claw"], "level": 19, "learned": "no"},
  2: {"move": move_data["Razor Leaf"], "level": 22, "learned": "no"},
  3: {"move": move_data["Feather Dance"], "level": 30, "learned": "no"}
}

Decidueye_Learn_Set = {
  0: {"move": move_data["Spirit Shackle"], "level": 34, "learned": "no"},
  1: {"move": move_data["Earthquake"], "level": 38, "learned": "no"},
  2: {"move": move_data["Leaf Blade"], "level": 40, "learned": "no"},
  3: {"move": move_data["Swagger"], "level": 45, "learned": "no"}
}

Squirtle_Learn_Set = {
  0: {"move": move_data["Tackle"], "level": 0, "learned": "yes"},
  1: {"move": move_data["Dragon Dance"], "level": 1, "learned": "yes"},
  2: {"move": move_data["Water Gun"], "level": 7, "learned": "no"}
}

Wartortle_Learn_Set = {
  0: {"move": move_data["Bite"], "level": 16, "learned": "no"},
  1: {"move": move_data["Icy Wind"], "level": 18, "learned": "no"},
  2: {"move": move_data["Water Pulse"], "level": 21, "learned": "no"},
  3: {"move": move_data["Zen Headbutt"], "level": 27, "learned": "no"}
}

Blastoise_Learn_Set = {
  0: {"move": move_data["Hydro Pump"], "level": 36, "learned": "no"},
  1: {"move": move_data["Dragon Pulse"], "level": 38, "learned": "no"},
  2: {"move": move_data["Ice Beam"], "level": 40, "learned": "no"},
  3: {"move": move_data["Shell Smash"], "level": 45, "learned": "no"}
}

Rattata_Learn_Set = {
  0: {"move": move_data["Tackle"], "level": 0, "learned": "yes"},
  1: {"move": move_data["Leer"], "level": 1, "learned": "yes"},
  2: {"move": move_data["Bite"], "level": 9, "learned": "no"},
  3: {"move": move_data["Fury Attack"], "level": 16, "learned": "no"}
}

Raticate_Learn_Set = {
  0: {"move": move_data["Crunch"], "level": 24, "learned": "no"},
  1: {"move": move_data["Swords Dance"], "level": 28, "learned": "no"},
  2: {"move": move_data["Giga Impact"], "level": 36, "learned": "no"}
}

Rookidee_Learn_Set = {
  0: {"move": move_data["Peck"], "level": 0, "learned": "yes"},
  1: {"move": move_data["Leer"], "level": 1, "learned": "yes"},
  2: {"move": move_data["Assurance"], "level": 14, "learned": "no"}
}

Corvisquire_Learn_Set = {
  0: {"move": move_data["Fury Attack"], "level": 19, "learned": "no"},
  1: {"move": move_data["Pluck"], "level": 23, "learned": "no"},
  2: {"move": move_data["Hone Claws"], "level": 21, "learned": "no"}
}

Corviknight_Learn_Set = {
  0: {"move": move_data["Steel Wing"], "level": 38, "learned": "no"},
  1: {"move": move_data["Brave Bird"], "level": 42, "learned": "no"}
}

Wurmple_Learn_Set = {
  0: {"move": move_data["Tackle"], "level": 0, "learned": "yes"},
  1: {"move": move_data["String Shot"], "level": 1, "learned": "yes"},
  2: {"move": move_data["Poison Sting"], "level": 5, "learned": "yes"}
}

Silcoon_Learn_Set = {
  0: {"move": move_data["Harden"], "level": 7, "learned": "no"}
}

Beautifly_Learn_Set = {
  0: {"move": move_data["Absorb"], "level": 10, "learned": "no"},
  1: {"move": move_data["Gust"], "level": 13, "learned": "no"},
  2: {"move": move_data["Mega Drain"], "level": 24, "learned": "no"},
  3: {"move": move_data["Bug Buzz"], "level": 34, "learned": "no"},
  4: {"move": move_data["Energy Ball"], "level": 38, "learned": "no"},
  5: {"move": move_data["Quiver Dance"], "level": 43, "learned": "no"}
}

Blipbug_Learn_Set = {
  0: {"move": move_data["Infestation"], "level": 1, "learned": "yes"}
}

Dottler_Learn_Set = {
  0: {"move": move_data["Confusion"], "level": 10, "learned": "no"},
  1: {"move": move_data["Calm Mind"], "level": 15, "learned": "no"}
}

Orbeetle_Learn_Set = {
  0: {"move": move_data["Bug Buzz"], "level": 30, "learned": "no"},
  1: {"move": move_data["Psychic"], "level": 40, "learned": "no"},
  2: {"move": move_data["Iron Defence"], "level": 45, "learned": "no"}
}

Shroomish_Learn_Set = {
  0: {"move": move_data["Tackle"], "level": 1, "learned": "yes"},
  1: {"move": move_data["Mega Drain"], "level": 15, "learned": "no"},
  2: {"move": move_data["Growth"], "level": 18, "learned": "no"}
}

Breloom_Learn_Set = {
  0: {"move": move_data["Mach Punch"], "level": 23, "learned": "no"},
  1: {"move": move_data["Force Palm"], "level": 33, "learned": "no"},
  3: {"move": move_data["Seed Bomb"], "level": 36, "learned": "no"},
  4: {"move": move_data["Bulk Up"], "level": 40, "learned": "no"},
  5: {"move": move_data["Focus Punch"], "level": 42, "learned": "no"}
}


#Dictionarys with pokemon information
Infernape = {"name":"Infernape","type1": "fire", "type2": "fighting", "evolve": 999999999999, "evolution": None, "evo_learnset": None}
Monferno = {"name": "Monferno","type1": "fire", "type2": "fighting", "evolve": 36, "evolution": Infernape, "evo_learnset": Infernape_Learn_Set}
Chimchar = {"name":"Chimchar","type1": "fire", "type2": "i", "evolve": 14, "evolution": Monferno,"evo_learnset": Monferno_Learn_Set }

Decidueye = {"name": "Decidueye", "type1": "grass", "type2": "ghost", "evolve": 999999999999, "evolution": None, "evo_learnset": None}
Dartrix = {"name": "Dartrix", "type1": "grass", "type2": "flying", "evolve": 34, "evolution": Decidueye, "evo_learnset": Decidueye_Learn_Set}
Rowlet = {"name": "Rowlet", "type1": "grass", "type2": "flying", "evolve": 17, "evolution": Dartrix, "evo_learnset": Dartrix_Learn_Set}

Blastoise = {"name": "Blastoise", "type1": "water", "type2": "i", "evolve": 999999999999, "evolution": None, "evo_learnset": None}
Wartortle = {"name": "Wartortle", "type1": "water", "type2": "i", "evolve": 36, "evolution": Blastoise, "evo_learnset": Blastoise_Learn_Set}
Squirtle = {"name": "Squirtle", "type1": "water", "type2": "i", "evolve": 16, "evolution": Wartortle, "evo_learnset": Wartortle_Learn_Set}

Raticate = {"name": "Raticate", "type1": "normal", "type2": "i", "evolve": 999999999999, "evolution": None, "evo_learnset": None}
Rattata = {"name": "Rattata", "type1": "normal", "type2": "i", "evolve": 20, "evolution": Raticate, "evo_learnset": Raticate_Learn_Set}

Corviknight = {"name": "Corviknight", "type1": "flying", "type2": "steel", "evolve": 999999999999, "evolution": None, "evo_learnset": None}
Corvisquire = {"name": "Corvisquire", "type1": "flying", "type2": "i", "evolve": 38, "evolution": Corviknight, "evo_learnset": Corviknight_Learn_Set}
Rookidee = {"name": "Rookidee", "type1": "flying", "type2": "i", "evolve": 18, "evolution": Corvisquire, "evo_learnset": Corvisquire_Learn_Set}

Beautifly = {"name": "Beautifly", "type1": "bug", "type2": "flying", "evolve": 999999999999, "evolution": None, "evo_learnset": None}
Silcoon = {"name": "Silcoon", "type1": "bug", "type2": "i", "evolve": 10, "evolution": Beautifly, "evo_learnset": Beautifly_Learn_Set}
Wurmple = {"name": "Wurmple", "type1": "bug", "type2": "i", "evolve": 7, "evolution": Silcoon, "evo_learnset": Silcoon_Learn_Set}

Orbeetle = {"name": "Orbeetle", "type1": "bug", "type2": "psychic", "evolve": 999999999999, "evolution": None, "evo_learnset": None}
Dottler = {"name": "Dottler", "type1": "bug", "type2": "psychic", "evolve": 30, "evolution": Orbeetle, "evo_learnset": Orbeetle_Learn_Set}
Blipbug = {"name": "Blipbug", "type1": "bug", "type2": "i", "evolve": 10, "evolution": Dottler, "evo_learnset": Dottler_Learn_Set}

Breloom = {"name": "Breloom", "type1": "grass", "type2": "fighting", "evolve": 999999999999, "evolution": None, "evo_learnset": None}
Shroomish = {"name": "Shroomish", "type1": "grass", "type2": "i", "evolve": 23, "evolution": Breloom, "evo_learnset": Breloom_Learn_Set}

Surskit = {"name": "Surskit", "type1": "bug", "type2": "water", "evolve": 22, "evolution": None, "evo_learnset": None}
Vivillon = {"name": "Vivillon", "type1": "bug", "type2": "flying", "evolve": 999999999999, "evolution": None, "evo_learnset": None}
#Lists of default variables for each list
Pokemon1 = ["i", "i", "i", "i", "fainted"]
Pokemon2 = ["i", "i", "i", "i", "fainted"]
Pokemon3 = ["i", "i", "i", "i", "fainted"]
Pokemon4 = ["i", "i", "i", "i", "fainted"]
Pokemon5 = ["i", "i", "i", "i", "fainted"]
Pokemon6 = ["i", "i", "i", "i", "fainted"]
Pokemon1_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
Pokemon2_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
Pokemon3_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
Pokemon4_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
Pokemon5_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
Pokemon6_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]

OP_Pokemon1 = ["i", "i", "i", "i", "fainted"]
OP_Pokemon2 = ["i", "i", "i", "i", "fainted"]
OP_Pokemon3 = ["i", "i", "i", "i", "fainted"]
OP_Pokemon4 = ["i", "i", "i", "i", "fainted"]
OP_Pokemon5 = ["i", "i", "i", "i", "fainted"]
OP_Pokemon6 = ["i", "i", "i", "i", "fainted"]
OP_Pokemon_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
OP_Pokemon2_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
OP_Pokemon3_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
OP_Pokemon4_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
OP_Pokemon5_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
OP_Pokemon6_moves = [move_data["Nothing"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
#Sets original stats
items = ["pokeball"]

#Pokemon Base stats
Chimchar_base_stats = [44,58,44,61, 500]
Monferno_base_stats = [64, 78, 52, 81, 650]
Infernape_base_stats = [76, 104, 71, 108, 800]
Rowlet_base_stats = [68, 55, 55, 42, 500]
Dartrix_base_stats = [78, 75, 75, 52, 650]
Decidueye_base_stats = [78, 107, 100, 60, 800]
Squirtle_base_stats = [44, 50, 65, 43, 500]
Wartortle_base_stats = [59, 65, 80, 58, 650]
Blastoise_base_stats = [79, 85, 105, 78, 800]
Rookidee_base_stats = [38,47,35,57, 500]
Corvisquire_base_stats = [68, 67, 55, 77, 650]
Corviknight_base_stats = [98, 87,105,67, 800]
Riolu_base_stats = [40, 70, 40, 60, 500]
Lucario_base_stats = [70,115, 70, 90, 750]
Haunter_base_stats = [45, 115, 55, 95, 650]
Gengar_base_stats = [60, 130, 75, 110, 800]
Milotic_base_stats = [95, 100, 125, 81, 750]
Houndoom_base_stats = [75, 110, 80, 95, 750]
Appletun_base_stats = [110, 100, 80, 30, 750]
HoOh_base_stats = [106, 130, 154, 90, 900]
Celebi_base_stats = [120, 120, 120, 120, 900]
Suicune_base_stats = [120, 120, 133, 107, 900]
Spiritomb_base_stats = [50, 92, 108, 35, 750]
Roserade_base_stats = [60, 125, 105, 90, 800]
Togekiss_base_stats = [85, 120, 115, 80, 800]
Garchomp_base_stats = [108, 130, 95, 102, 800]
Surskit_base_stats = [40, 50, 52, 65, 500]
Vivillon_base_stats = [80, 90, 50, 89, 650]
Machop_base_stats = [70, 80, 50, 35, 500]
Meditite_base_stats = [30, 40, 55, 60, 500]
Makuhita_base_stats = [72, 60, 30, 25, 500]
Clefairy_base_stats = [70, 60, 65, 35, 500]
Miltank_base_stats = [95, 80, 105, 100, 750]
Emolga_base_stats = [55, 75, 60, 103, 500]
Flaaffy_base_stats = [70, 80, 60, 45,500]
Zebstrika_base_stats = [75, 100, 63, 116, 750]
Koffing_base_stats = [40, 65, 95, 35, 500]
Muk_base_stats = [105, 105, 100, 50, 750]
Weezing_base_stats = [65, 90, 120, 60, 750]
Swellow_base_stats = [60, 85, 60, 125, 750]
Pelipper_base_stats = [60, 85, 100, 65, 750]
Skarmory_base_stats = [65, 80, 140, 70, 750]
Altaria_base_stats = [75, 70, 105, 80, 800]
Weavile_base_stats = [70, 120, 85, 125, 750]
Mamoswine_base_stats = [110, 130, 80, 80, 800]
Abomasnow_base_stats = [90, 92, 82, 60, 750]
Froslass_base_stats = [70, 80, 70, 110, 750]
Glaceon_base_stats = [65, 130, 110, 65, 750]
Krabby_base_stats = [30, 105, 90, 50, 500]
Cloyster_base_stats = [50, 95, 180, 70, 750]
Rattata_base_stats = [30, 56, 35, 72, 500]
Raticate_base_stats = [55, 81, 70, 97, 750]
Wurmple_base_stats = [45, 45, 35, 20, 500]
Silcoon_base_stats = [50, 35, 55, 15, 650]
Beautifly_base_stats = [60, 100, 50, 65, 800]
Blipbug_base_stats = [25, 20, 20, 45, 500]
Dottler_base_stats = [50, 35, 90, 30, 650]
Orbeetle_base_stats = [60, 80, 120, 90, 800]
Shroomish_base_stats = [60, 40, 60, 35, 500]
Breloom_base_stats = [60, 130, 80, 70, 750]


#Battle function
def Battle(OP_Type):
  global Moves_used, PL_Damage, EV, HIV, AIV, DIV, SIV, Chimchar_moves, Monferno_moves, Infernape_moves, Rowlet_moves, Dartrix_moves, Decidueye_moves, Squirtle_moves, Wartortle_moves,Blastoise_moves, Rookidee_moves, Corvisquire_moves, Corviknight_moves, Riolu_moves, Lucario_moves, Haunter_moves, Gengar_moves, Milotic_moves, Houndoom_moves, Appletun_moves, HoOh_moves,Celebi_moves, Suicune_moves, Chimchar_base_stats, Monferno_base_stats, Infernape_base_stats, Rowlet_base_stats,Dartrix_base_stats,Decidueye_base_stats, Squirtle_base_stats,Wartortle_base_stats,Blastoise_base_stats, Rookidee_base_stats,Corvisquire_base_stats,Corviknight_base_stats, Riolu_base_stats,Lucario_base_stats,Haunter_base_stats,Gengar_base_stats, Milotic_base_stats,Houndoom_base_stats, Appletun_base_stats, HoOh_base_stats, Celebi_base_stats, Suicune_base_stats, Pokemon1,Pokemon2, Pokemon3, Pokemon4, Pokemon5, Pokemon6, OP_Pokemon1, OP_Pokemon2, OP_Pokemon3, OP_Pokemon4, OP_Pokemon5, OP_Pokemon6, Spiritomb_base_stats, Spiritomb_moves, Roserade_base_stats, Roserade_moves, Togekiss_base_stats, Togekiss_moves, Lucario_moves2, Milotic_moves2, Garchomp_base_stats, Garchomp_moves, OP_Inplay_DEF_change, OP_Inplay_ATK_change, OP_Inplay_SPE_change, PL_Inplay_DEF_change, PL_Inplay_ATK_change, PL_Inplay_SPE_change, Post_PL_Inplay_ATK, Post_PL_Inplay_DEF, Post_PL_Inplay_SPE, Post_OP_Inplay_ATK, Post_OP_Inplay_DEF, Post_OP_Inplay_SPE, PL_Inplay_ATK, PL_Inplay_DEF, PL_Inplay_SPE, OP_Inplay_ATK, OP_Inplay_DEF, OP_Inplay_SPE, items, Pokemon1_Xp, Pokemon2_Xp, Pokemon3_Xp, Pokemon4_Xp, Pokemon5_Xp, Pokemon6_Xp, Pokemon1_moves, Pokemon2_moves, Pokemon3_moves, Pokemon4_moves, Pokemon5_moves, Pokemon6_moves, OP_Pokemon1_moves, OP_Pokemon2_moves, OP_Pokemon3_moves, OP_Pokemon4_moves, OP_Pokemon5_moves, OP_Pokemon6_moves, move_data, Pokemon1_moves_dictionary, catch_con, Raticate, Rattata, Raticate_Learn_Set, Rattata_Learn_Set, Rattata_base_stats, Raticate_base_stats, Rookidee, Rookidee_Learn_Set, Corviknight, Corviknight_Learn_Set, Corvisquire_Learn_Set, Corvisquire, Wurmple, Wurmple_base_stats, Wurmple_Learn_Set, Silcoon, Silcoon_base_stats, Silcoon_Learn_Set, Beautifly, Beautifly_Learn_Set, Beautifly_base_stats, Blipbug, Blipbug_Learn_Set, Blipbug_base_stats, Dottler, Dottler_Learn_Set, Dottler_base_stats, Orbeetle, Orbeetle_Learn_Set, Orbeetle_base_stats, Shroomish, Shroomish_Learn_Set, Shroomish_base_stats, Breloom, Breloom_Learn_Set, Breloom_base_stats, OP_Pokemon1_moves_dictionary, OP_Pokemon2_moves_dictionary, OP_Pokemon3_moves_dictionary, OP_Pokemon4_moves_dictionary, OP_Pokemon5_moves_dictionary, OP_Pokemon6_moves_dictionary, Pokemon1_moves_dictionary, Pokemon2_moves_dictionary, Pokemon3_moves_dictionary, Pokemon4_moves_dictionary, Pokemon5_moves_dictionary, Pokemon6_moves_dictionary
  lose = "1"
  #loop to be used for redoing battle
  while lose == "1":
      if OP_Type == "trainer":
        input("\nYou are challenged by " + OP_name + " (enter)")
      elif OP_Type == "wild":
        print("You encountered a wild", OP_Pokemon1[0])
      
      #Player's pokemon, have to change the pokemon to variables so it can be changed outside of battle

      #Creating the stats for each pokemon if they are in play
      def Set_Pokemon_Stats (Poke_Number):
        global Chimchar_base_stats, Monferno_base_stats, Infernape_base_stats, Rowlet_base_stats,Dartrix_base_stats,Decidueye_base_stats, Squirtle_base_stats,Wartortle_base_stats,Blastoise_base_stats, Rookidee_base_stats,Corvisquire_base_stats,Corviknight_base_stats, Riolu_base_stats,Lucario_base_stats,Haunter_base_stats,Gengar_base_stats, Milotic_base_stats,Houndoom_base_stats, Appletun_base_stats, HoOh_base_stats, Celebi_base_stats, Suicune_base_stats, Krabby_base_stats, Cloyster_base_stats

        #gets the stats of the pokemon by adding _base_stats to the end of the variable
        Str_Stats = Poke_Number + "_base_stats"
        Pokemon_Stats = globals()[Str_Stats]
        return Pokemon_Stats


    #setting stats and moves
      Pokemon1_base_stats = Set_Pokemon_Stats(Pokemon1[0])
      if Pokemon2[0] != "i":
        Pokemon2_base_stats = Set_Pokemon_Stats(Pokemon2[0])
      if Pokemon3[0] != "i":
        Pokemon3_base_stats = Set_Pokemon_Stats(Pokemon3[0])
      if Pokemon4[0] != "i":
        Pokemon4_base_stats = Set_Pokemon_Stats(Pokemon4[0])
      if Pokemon5[0] != "i":
        Pokemon5_base_stats = Set_Pokemon_Stats(Pokemon5[0])
      if Pokemon6[0] != "i":
        Pokemon6_base_stats = Set_Pokemon_Stats(Pokemon6[0])
      
      #Use this to make things that only happen when the pokemon is not caught
      catch_con = "fail"
      
      PL_Amount = 6
      #Makes the PLayer amount less when fainted pokemon or pokemon that do exist are there
    
      if Pokemon2[4] == "fainted":
        PL_Amount -= 1
      if Pokemon3[4] == "fainted":
        PL_Amount -= 1
      if Pokemon4[4] == "fainted":
        PL_Amount -= 1
      if Pokemon5[4] == "fainted":
        PL_Amount -= 1
      if Pokemon6[4] == "fainted":
        PL_Amount -= 1
        
      #Creating health for each player pokemon 
      Pokemon1_HP = math.floor(0.01 * (2 * Pokemon1_base_stats[0]+ HIV + math.floor(0.25 * 85)) * Pokemon1[1]) + Pokemon1[1] + 10
      if Pokemon2[0] != "i":
        Pokemon2_HP = math.floor(0.01 * (2 * Pokemon2_base_stats[0]+ HIV + math.floor(0.25 * 85)) * Pokemon2[1]) + Pokemon2[1] + 10
      if Pokemon3[0] != "i":
        Pokemon3_HP = math.floor(0.01 * (2 * Pokemon3_base_stats[0]+ HIV + math.floor(0.25 * 85)) * Pokemon3[1]) + Pokemon3[1] + 10
      if Pokemon4[0] != "i":
        Pokemon4_HP = math.floor(0.01 * (2 * Pokemon4_base_stats[0]+ HIV + math.floor(0.25 * 85)) * Pokemon4[1]) + Pokemon4[1] + 10
      if Pokemon5[0] != "i":
        Pokemon5_HP = math.floor(0.01 * (2 * Pokemon5_base_stats[0]+ HIV + math.floor(0.25 * 85)) * Pokemon5[1]) + Pokemon5[1] + 10
      if Pokemon6[0] != "i":
        Pokemon6_HP = math.floor(0.01 * (2 * Pokemon6_base_stats[0]+ HIV + math.floor(0.25 * 85)) * Pokemon6[1]) + Pokemon6[1] + 10

    #List of base health of pokemon
      Start_Health_list = []
      #The health of each pokemon and adding to different needed lists
      Pokemon1_start_Health = Pokemon1_HP
      Pokemon1_after_Health = Pokemon1_start_Health
      Start_Health_list.append(Pokemon1_start_Health)
      replace_list = [Pokemon1[0] + "(1)"]
      
      if Pokemon2[0] != "i":
        Pokemon2_start_Health = Pokemon2_HP
        Pokemon2_after_Health = Pokemon2_start_Health
        Start_Health_list.append(Pokemon2_start_Health)
        replace_list.append(Pokemon2[0] + "(2)")
        
      if Pokemon3[0] != "i":
        Pokemon3_start_Health = Pokemon3_HP
        Pokemon3_after_Health = Pokemon3_start_Health
        Start_Health_list.append(Pokemon3_start_Health)
        replace_list.append(Pokemon3[0] + "(3)")
        
      if Pokemon4[0] != "i":
        Pokemon4_start_Health = Pokemon4_HP
        Pokemon4_after_Health = Pokemon4_start_Health
        Start_Health_list.append(Pokemon4_start_Health)
        replace_list.append(Pokemon4[0] + "(4)")
        
      if Pokemon5[0] != "i":
        Pokemon5_start_Health = Pokemon5_HP
        Pokemon5_after_Health = Pokemon5_start_Health
        Start_Health_list.append(Pokemon5_start_Health)
        replace_list.append(Pokemon5[0] + "(5)")
        
      if Pokemon6[0] != "i":
        Pokemon6_start_Health = Pokemon6_HP
        Pokemon6_after_Health = Pokemon6_start_Health
        Start_Health_list.append(Pokemon6_start_Health)
        replace_list.append(Pokemon6[0] + "(6)")

      #making a list of changable health
      After_Health_list = Start_Health_list.copy()
      #List of Player's Pokemon
      PL_Pokemon = [Pokemon1[0], Pokemon2[0], Pokemon3[0], Pokemon4[0], Pokemon5[0], Pokemon6[0]]
     
      #list of opponent pokemon, and amount of opponent pokemon
      OP_Pokemon = [OP_Pokemon1[0], OP_Pokemon2[0], OP_Pokemon3[0], OP_Pokemon4[0], OP_Pokemon5[0], OP_Pokemon6[0]]
      OP_Amount = len(OP_Pokemon) - OP_Pokemon.count("i")
      OP_Inplay_pokemon = OP_Pokemon1

    
      #Setting base stats for opponent Pokemon
      OP_Pokemon1_base_stats = Set_Pokemon_Stats(OP_Pokemon1[0])
      if OP_Pokemon2[0] != "i":
        OP_Pokemon2_base_stats = Set_Pokemon_Stats(OP_Pokemon2[0])
      if OP_Pokemon3[0] != "i":
        OP_Pokemon3_base_stats = Set_Pokemon_Stats(OP_Pokemon3[0])
      if OP_Pokemon4[0] != "i":
        OP_Pokemon4_base_stats = Set_Pokemon_Stats(OP_Pokemon4[0])
      if OP_Pokemon5[0] != "i":
        OP_Pokemon5_base_stats = Set_Pokemon_Stats(OP_Pokemon5[0])
      if OP_Pokemon6[0] != "i":
        OP_Pokemon6_base_stats = Set_Pokemon_Stats(OP_Pokemon6[0])
    
      #Making HP stat for opponent Pokemon
      OP_Pokemon1_HP = math.floor(0.01 * (2 * OP_Pokemon1_base_stats[0]+ HIV + math.floor(0.25 * 85)) * OP_Pokemon1[1]) + OP_Pokemon1[1] + 10
      if OP_Pokemon2[0] != "i":
        OP_Pokemon2_HP = math.floor(0.01 * (2 * OP_Pokemon2_base_stats[0]+ HIV + math.floor(0.25 * 85)) * OP_Pokemon2[1]) + OP_Pokemon2[1] + 10
      if OP_Pokemon3[0] != "i":
        OP_Pokemon3_HP = math.floor(0.01 * (2 * OP_Pokemon3_base_stats[0]+ HIV + math.floor(0.25 * 85)) * OP_Pokemon3[1]) + OP_Pokemon3[1] + 10
      if OP_Pokemon4[0] != "i":
        OP_Pokemon4_HP = math.floor(0.01 * (2 * OP_Pokemon4_base_stats[0]+ HIV + math.floor(0.25 * 85)) * OP_Pokemon4[1]) + OP_Pokemon4[1] + 10
      if OP_Pokemon5[0] != "i":
        OP_Pokemon5_HP = math.floor(0.01 * (2 * OP_Pokemon5_base_stats[0]+ HIV + math.floor(0.25 * 85)) * OP_Pokemon5[1]) + OP_Pokemon5[1] + 10
      if OP_Pokemon6[0] != "i":
        OP_Pokemon6_HP = math.floor(0.01 * (2 * OP_Pokemon6_base_stats[0]+ HIV + math.floor(0.25 * 85)) * OP_Pokemon6[1]) + OP_Pokemon6[1] + 10
      #Setting values for the first player pokemon sent out
      PL_Inplay_pokemon = Pokemon1[0]
      PL_Inplay_lvl = Pokemon1[1]
      PL_Inplay_Type = [Pokemon1[2], Pokemon1[3]]
      PL_Inplay_stats = Pokemon1_base_stats 
      PL_Inplay_HP = Pokemon1_after_Health
      #Setting values for the first opponent pokemon sent out
      OP_Inplay_pokemon = OP_Pokemon1[0]
      OP_Inplay_lvl = OP_Pokemon1[1]
      OP_Inplay_Type = [OP_Pokemon1[2], OP_Pokemon1[3]]
      OP_Inplay_HP = OP_Pokemon1_HP
      OP_Pokemon1_Start_Health = OP_Pokemon1_HP
      OP_Inplay_stats = OP_Pokemon1_base_stats
      OP_Inplay_moves = OP_Pokemon1_moves

      #Makes stats that can be changed for new pokemon stats
      def stat_maker(stats, iv, ev, level):
        stat = math.floor(0.01 * (2 * stats[1] + iv + math.floor( 0.25 * ev)) * level) + 5
        return stat
        
      PL_Inplay_ATK = stat_maker(PL_Inplay_stats, AIV, EV, PL_Inplay_lvl)
      PL_Inplay_DEF =  stat_maker(PL_Inplay_stats, DIV, EV, PL_Inplay_lvl)
      PL_Inplay_SPE = stat_maker(PL_Inplay_stats, SIV, EV, PL_Inplay_lvl)
      Post_PL_Inplay_ATK = PL_Inplay_ATK
      Post_PL_Inplay_DEF = PL_Inplay_DEF
      Post_PL_Inplay_SPE = PL_Inplay_SPE

      
      OP_Inplay_ATK = stat_maker(OP_Inplay_stats, AIV, EV, OP_Inplay_lvl)
      OP_Inplay_DEF = stat_maker(OP_Inplay_stats, DIV, EV, OP_Inplay_lvl)
      OP_Inplay_SPE = stat_maker(OP_Inplay_stats, AIV, EV, OP_Inplay_lvl)
      Post_OP_Inplay_ATK = OP_Inplay_ATK
      Post_OP_Inplay_DEF = OP_Inplay_DEF
      Post_OP_Inplay_SPE = OP_Inplay_SPE

      #variables for stats moves
      OP_Inplay_DEF_change = 0 
      OP_Inplay_ATK_change = 0
      OP_Inplay_SPE_change = 0
      PL_Inplay_DEF_change = 0
      PL_Inplay_ATK_change = 0 
      PL_Inplay_SPE_change = 0

      OP_Inplay_Start_Health = OP_Inplay_HP
      if OP_Type == "trainer":
        items.remove(items[0])
      #creating a variable to be changed when the  pokemon is in play for memory for xp
      PL_In1 = "no"
      PL_In2 = "no"
      PL_In3 = "no"
      PL_In4 = "no"
      PL_In5 = "no"
      PL_In6 = "no"
      if PL_Inplay_pokemon == Pokemon1[0]:
        PL_In1 = "yes"
      elif PL_Inplay_pokemon == Pokemon2[0]:
        PL_In2 = "yes"
      elif PL_Inplay_pokemon == Pokemon3[0]:
        PL_In3 = "yes"
      elif PL_Inplay_pokemon == Pokemon4[0]:
        PL_In4 = "yes"
      elif PL_Inplay_pokemon == Pokemon5[0]:
        PL_In5 = "yes"
      elif PL_Inplay_pokemon == Pokemon6[0]:
        PL_In6 = "yes"



      xp_amount = 1
      #Loop for battling
      while OP_Amount > 0 and PL_Amount > 0:
        
        #Making a list for showing the pokemon during the instances where different lists are needed
        Revive_Shown = []
        Switch_Shown = []
        for i in range(len(PL_Pokemon)):
          if PL_Pokemon[i] != "i":
                if (i == 0 and Pokemon1[4] == "alive") or \
                   (i == 1 and Pokemon2[4] == "alive") or \
                   (i == 2 and Pokemon3[4] == "alive") or \
                   (i == 3 and Pokemon4[4] == "alive") or \
                   (i == 4 and Pokemon5[4] == "alive") or \
                   (i == 5 and Pokemon6[4] == "alive"):
                    Switch_Shown.append(PL_Pokemon[i] + f"({i+1})")
                else:
                    Revive_Shown.append(PL_Pokemon[i] + f"({i+1})")        

          #Setting stats becuase base stats can change through level and evolution
          Pokemon1_base_stats = Set_Pokemon_Stats(Pokemon1[0])
        if Pokemon2[0] != "i":
          Pokemon2_base_stats = Set_Pokemon_Stats(Pokemon2[0])
        if Pokemon3[0] != "i":
          Pokemon3_base_stats = Set_Pokemon_Stats(Pokemon3[0])
        if Pokemon4[0] != "i":
          Pokemon4_base_stats = Set_Pokemon_Stats(Pokemon4[0])
        if Pokemon5[0] != "i":
          Pokemon5_base_stats = Set_Pokemon_Stats(Pokemon5[0])
        if Pokemon6[0] != "i":
          Pokemon6_base_stats = Set_Pokemon_Stats(Pokemon6[0])

        PL_Inplay_ATK = stat_maker(PL_Inplay_stats, AIV, EV, PL_Inplay_lvl)
        PL_Inplay_DEF =  stat_maker(PL_Inplay_stats, DIV, EV, PL_Inplay_lvl)
        PL_Inplay_SPE = stat_maker(PL_Inplay_stats, SIV, EV, PL_Inplay_lvl)
        
        #List of moves for inplay player pokemon
        if PL_Inplay_pokemon == Pokemon1[0]:
          PL_Inplay_moves = Pokemon1_moves
          PL_Inplay_stats = Pokemon1_base_stats
        elif PL_Inplay_pokemon == Pokemon2[0]:
          PL_Inplay_moves = Pokemon2_moves
          PL_Inplay_stats = Pokemon2_base_stats
        elif PL_Inplay_pokemon == Pokemon3[0]:
          PL_Inplay_moves = Pokemon3_moves
          PL_Inplay_stats = Pokemon3_base_stats
        elif PL_Inplay_pokemon == Pokemon4[0]:
          PL_Inplay_moves = Pokemon4_moves
          PL_Inplay_stats = Pokemon4_base_stats
        elif PL_Inplay_pokemon == Pokemon5[0]:
          PL_Inplay_moves = Pokemon5_moves
          PL_Inplay_stats = Pokemon5_base_stats
        elif PL_Inplay_pokemon == Pokemon6[0]:
          PL_Inplay_moves = Pokemon6_moves
          PL_Inplay_stats = Pokemon6_base_stats

        #gets amount of items
        item_amount = len(items)

        




        #Setting amount of pokemon
        PL_switch = 7
        OP_Amount = OP_Amount = len(OP_Pokemon) - OP_Pokemon.count("i")



      #Action to take
        if PL_Inplay_Type[1] == "i" and OP_Inplay_Type[1] == "i":   
          print("\n\n Your Pokemon",PL_Inplay_pokemon, "a", PL_Inplay_Type[0], "type level,", PL_Inplay_lvl,"has", PL_Inplay_HP,"health and the opponent", OP_Inplay_pokemon,"a", OP_Inplay_Type[0], "type level,", OP_Inplay_lvl, "has", OP_Inplay_HP, "health")
        elif PL_Inplay_Type[1] == "i" and OP_Inplay_Type[1] != "i":
          print("\n\n Your Pokemon",PL_Inplay_pokemon, "a", PL_Inplay_Type[0], "type level,", PL_Inplay_lvl,"has", PL_Inplay_HP,"health and the opponent", OP_Inplay_pokemon,"a", OP_Inplay_Type[0], "and", OP_Inplay_Type[1], "type level,", OP_Inplay_lvl, "has", OP_Inplay_HP, "health")
        elif PL_Inplay_Type[1] != "i" and OP_Inplay_Type[1] == "i":
          print("\n\n Your Pokemon",PL_Inplay_pokemon, "a", PL_Inplay_Type[0], "and",PL_Inplay_Type[1], "type level,", PL_Inplay_lvl,"has", PL_Inplay_HP,"health and the opponent", OP_Inplay_pokemon,"a", OP_Inplay_Type[0], "type level,", OP_Inplay_lvl, "has", OP_Inplay_HP, "health")
        elif PL_Inplay_Type[1] != "i" and OP_Inplay_Type[1] != "i":
          print("\n\n Your Pokemon",PL_Inplay_pokemon, "a", PL_Inplay_Type[0], "and",PL_Inplay_Type[1], "type level,", PL_Inplay_lvl,"has", PL_Inplay_HP,"health and the opponent", OP_Inplay_pokemon,"a", OP_Inplay_Type[0], "and", OP_Inplay_Type[1], "type level,", OP_Inplay_lvl, "has", OP_Inplay_HP, "health")
          
        while True:
          Action = input("What action will you take? (switch (1), move (2), item (3)): ")
          if Action not in ["1", "2", "3"]:
            print("\nInvalid input, try again")
            continue
          if Action == "1" and PL_Amount < 2:
            print("\nYou don't have any extra Pokemon, you can't switch")
            continue
            #if the player doesnt have any items do nothing
          elif Action == "3" and item_amount < 1:
            print("\nYou don't have any items left")
            continue
          break
    



        #move calc function
        def Move_used(base_dam, move_type, usertype1, usertype2, enemytype1, enemytype2, user_level, user_ATK, enemy_DEF):
          #gets a random crit val
          crit = random.randint(1,24)
          #if these change say the thing happened
          effect_say = 0
          crit_say = 0

          #finds base damage
          damage = math.floor((((2*user_level)/5 + 2) * base_dam * user_ATK/enemy_DEF)/50 + 2)
          #If the play has the same type attack bonus
          if usertype1 == move_type or usertype2 == move_type:
            damage = math.floor(damage*1.5)
          if crit == 24:
            damage = math.floor(damage*1.5)
            crit_say = 1 

          #calculates effectiveness and says the values
          if move_type == "normal":
            if enemytype1 == "rock" or enemytype1 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "rock" or enemytype2 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "ghost":
              damage = 0
              effect_say -= 100
              
          if move_type == "fire":
            if enemytype1 == "fire" or enemytype1 == "water" or enemytype1 == "rock" or enemytype1 == "dragon":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "fire" or enemytype2 == "water" or enemytype2 == "rock" or enemytype2 == "dragon":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "grass" or enemytype1 == "ice" or enemytype1 == "bug" or enemytype1 == "steel":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "grass" or enemytype2 == "ice" or enemytype2 == "bug" or enemytype2 == "steel":
              damage = damage*2
              effect_say += 1
              
          if move_type == "water":
            if enemytype1 == "water" or enemytype1 == "grass" or enemytype1 == "dragon":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "water" or enemytype2 == "grass" or enemytype2 == "dragon":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "fire" or enemytype1 == "ground" or enemytype1 == "rock":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "fire" or enemytype2 == "ground" or enemytype2 == "rock":
              damage = damage*2
              effect_say += 1
              
          if move_type == "electric":
            if enemytype1 == "electric" or enemytype1 == "grass" or enemytype1 == "dragon":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "electric" or enemytype2 == "grass" or enemytype2 == "dragon":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "water" or enemytype1 == "flying":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "water" or enemytype2 == "flying":
              damage = damage*2
              effect_say += 1
            if enemytype1 == "ground":
              damage = 0
              effect_say -= 100
            if enemytype2 == "ground":
              damage = 0
              effect_say -= 100
              
          if move_type == "grass":
            if enemytype1 == "fire" or enemytype1 == "grass" or enemytype1 == "poison" or enemytype1 == "flying" or enemytype1 == "bug" or enemytype1 == "dragon" or enemytype1 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "fire" or enemytype2 == "grass" or enemytype2 == "poison" or enemytype2 == "flying" or enemytype2 == "bug" or enemytype2 == "dragon" or enemytype2 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "water" or enemytype1 == "ground" or enemytype1 == "rock":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "water" or enemytype2 == "ground" or enemytype2 == "rock":
              damage = damage*2
              effect_say += 1
              
          if move_type == "ice":
            if enemytype1 == "fire" or enemytype1 == "water" or enemytype1 == "ice" or enemytype1 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "fire" or enemytype2 == "water" or enemytype2 == "ice" or enemytype2 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "grass" or enemytype1 == "ground" or enemytype1 == "flying" or enemytype1 == "dragon":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "grass" or enemytype2 == "ground" or enemytype2 == "flying" or enemytype2 == "dragon":
              damage = damage*2
              effect_say += 1
              
          if move_type == "fighting":
            if enemytype1 == "poison" or enemytype1 == "flying" or enemytype1 == "psychic" or enemytype1 == "bug" or enemytype1 == "fairy":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "poison" or enemytype2 == "flying" or enemytype2 == "psychic" or enemytype2 == "bug" or enemytype2 == "fairy":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "normal" or enemytype1 == "ice" or enemytype1 == "rock" or enemytype1 == "dark" or enemytype1 == "steel":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "normal" or enemytype2 == "ice" or enemytype2 == "rock" or enemytype2 == "dark" or enemytype2 == "steel":
              damage = damage*2
              effect_say += 1
            if enemytype1 == "ghost":
              damage = 0
              effect_say -= 100
            if enemytype2 == "ghost":
              damage = 0
              effect_say -= 100
              
          if move_type == "poison":
            if enemytype1 == "poison" or enemytype1 == "ground" or enemytype1 == "rock" or enemytype1 == "ghost":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "poison" or enemytype2 == "ground" or enemytype2 == "rock" or enemytype2 == "ghost":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "grass" or enemytype1 == "fairy":
              damage == damage*2
              effect_say += 1
            if enemytype2 == "grass" or enemytype1 == "fairy":
              damage == damage*2
              effect_say += 1
            if enemytype1 == "steel":
              damage = 0
              effect_say -= 100
            if enemytype2 == "steel":
              damage = 0
              effect_say -= 100
              
          if move_type == "ground":
            if enemytype1 == "grass" or enemytype1 == "bug":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "grass" or enemytype2 == "bug":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "fire" or enemytype1 == "electric" or enemytype1 == "poison" or enemytype1 == "rock" or enemytype1 == "steel":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "fire" or enemytype2 == "electric" or enemytype2 == "poison" or enemytype2 == "rock" or enemytype2 == "steel":
              damage = damage*2
              effect_say += 1
            if enemytype1 == "flying":
              damage = 0
              effect_say -= 100
            if enemytype2 == "flying":
              damage = 0
              effect_say -= 100
              
          if move_type == "flying":
            if enemytype1 == "electric" or enemytype1 == "rock" or enemytype1 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "electric" or enemytype2 == "rock" or enemytype2 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "grass" or enemytype1 == "fighting" or enemytype1 == "bug":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "grass" or enemytype2 == "fighting" or enemytype2 == "bug":
              damage = damage*2
              effect_say += 1
              
          if move_type == "pyschic":
            if enemytype1 == "pyschic" or enemytype1 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "pyschic" or enemytype2 == "pyschic":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "fighting" or enemytype1 == "poison":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "fighting" or enemytype2 == "poison":
              damage = damage*2
              effect_say += 1

          if move_type == "bug":
            if enemytype1 == "fire" or enemytype1 == "fighting" or enemytype1 == "poison" or enemytype1 == "flying" or enemytype1 == "ghost" or enemytype1 == "steel" or enemytype1 == "fairy":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "fire" or enemytype2 == "fighting" or enemytype2 == "poison" or enemytype2 == "flying" or enemytype2 == "ghost" or enemytype2 == "steel" or enemytype2 == "fairy":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "grass" or enemytype1 == "pyschic" or enemytype1 == "dark":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "grass" or enemytype2 == "pyschic" or enemytype2 == "dark":
              damage = damage*2
              effect_say += 1
          
          if move_type == "rock":
            if enemytype1 == "fighting" or enemytype1 == "ground" or enemytype1 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "fighting" or enemytype2 == "ground" or enemytype2 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "fire" or enemytype1 == "ice" or enemytype1 == "flying" or enemytype1 == "bug":
              damage == damage*2
              effect_say += 1
            if enemytype2 == "fire" or enemytype2 == "ice" or enemytype2 == "flying" or enemytype2 == "bug":
              damage == damage*2
              effect_say += 1

          if move_type == "ghost":
            if enemytype1 == "dark":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "dark":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "pyschic" or enemytype1 == "ghost":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "pyschic" or enemytype2 == "ghost":
              damage = damage*2
              effect_say += 1
            if enemytype1 == "normal":
              damage = 0
              effect_say -= 100
            if enemytype2 == "normal":
              damage = 0
              effect_say -= 100

          if move_type == "dragon":
            if enemytype1 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "dragon":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "dragon":
              damage = damage*2
              effect_say += 1
            if enemytype1 == "fairy":
              damage = 0
              effect_say -= 100
            if enemytype2 == "fairy":
              damage = 0
              effect_say -= 100

          if move_type == "dark":
            if enemytype1 == "dark" or enemytype1 == "fairy" or enemytype1 == "fighting":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "dark" or enemytype2 == "fairy" or enemytype2 == "fighting":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "pyschic" or enemytype1 == "ghost":
              damage = damage*2
              effect_say += 1
            if enemytype2 == "pyschic" or enemytype2 == "ghost":
              damage = damage*2
              effect_say += 1
          
          if move_type == "steel":
            if enemytype1 == "fire" or enemytype1 == "water" or enemytype1 == "electric" or enemytype1 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "fire" or enemytype2 == "water" or enemytype2 == "electric" or enemytype2 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "ice" or enemytype1 == "rock" or enemytype1 == "fairy":
              damage == damage*2
              effect_say += 1
            if enemytype2 == "ice" or enemytype2 == "rock" or enemytype2 == "fairy":
              damage == damage*2
              effect_say += 1
              
          if move_type == "fairy":
            if enemytype1 == "fire" or enemytype1 == "poison" or enemytype1 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype2 == "fire" or enemytype2 == "poison" or enemytype2 == "steel":
              damage = damage*0.5
              effect_say -= 1
            if enemytype1 == "fighting" or enemytype1 == "dragon" or enemytype1 == "dark":
              damage == damage*2
              effect_say += 1
            if enemytype2 == "fighting" or enemytype2 == "dragon" or enemytype2 == "dark":
              damage == damage*2
              effect_say += 1
          #returns info in a list 
          info = [damage, effect_say, crit_say]
          return info

        #Gets damage and decides which move to use by comparing the damage calcs
        OP_Attack_Info1 = Move_used(OP_Inplay_moves[0]["power"], OP_Inplay_moves[0]["type"], OP_Inplay_Type[0], OP_Inplay_Type[1], PL_Inplay_Type[0], PL_Inplay_Type[1], OP_Inplay_lvl, Post_OP_Inplay_ATK, Post_PL_Inplay_DEF)
        OP_Attack_Info2 = Move_used(OP_Inplay_moves[1]["power"], OP_Inplay_moves[1]["type"], OP_Inplay_Type[0], OP_Inplay_Type[1], PL_Inplay_Type[0], PL_Inplay_Type[1], OP_Inplay_lvl, Post_OP_Inplay_ATK, Post_PL_Inplay_DEF)
        OP_Attack_Info3 = Move_used(OP_Inplay_moves[2]["power"], OP_Inplay_moves[2]["type"], OP_Inplay_Type[0], OP_Inplay_Type[1], PL_Inplay_Type[0], PL_Inplay_Type[1], OP_Inplay_lvl, Post_OP_Inplay_ATK, Post_PL_Inplay_DEF)
        if OP_Attack_Info1[0] >= OP_Attack_Info2[0] and OP_Attack_Info1[0] >= OP_Attack_Info3[0]:
          OP_Damage = OP_Attack_Info1[0]
          OP_Move_Type = OP_Attack_Info1[1]
          OP_Crit_Say = OP_Attack_Info1[2]
          OP_Move_used = OP_Inplay_moves[0]
        elif OP_Attack_Info2[0] > OP_Attack_Info1[0] and OP_Attack_Info2[0] >= OP_Attack_Info2[0]:
          OP_Damage = OP_Attack_Info2[0]
          OP_Move_Type = OP_Attack_Info2[1]
          OP_Crit_Say = OP_Attack_Info2[2]
          OP_Move_used = OP_Inplay_moves[1]
        elif OP_Attack_Info3[0] > OP_Attack_Info1[0] and OP_Attack_Info3[0] > OP_Attack_Info2[0]:
          OP_Damage = OP_Attack_Info3[0]
          OP_Move_Type = OP_Attack_Info3[1]
          OP_Crit_Say = OP_Attack_Info3[2]
          OP_Move_used = OP_Inplay_moves[2]

        #stat change function
        def stat_change(move):
          #Each stage repersents a different stage of stat change
          OP_DEF = 0
          OP_ATK = 0
          OP_SPE = 0
          PL_DEF = 0
          PL_ATK = 0
          PL_SPE = 0
          if move == "Leer":
            OP_DEF -= 1
          if move == "Dragon Dance":
            PL_ATK += 1
            PL_SPE += 1
          if move == "Swords Dance":
            PL_ATK += 2
          if move == "Feather Dance":
            OP_ATK -= 2
          if move == "Withdraw":
            PL_DEF = +1
          if move == "Shell Smash":
            PL_DEF  -= 1
            PL_ATK += 2
            PL_SPE += 2
          if move == "Swagger":
            OP_ATK -= 1
            PL_ATK += 1
          if move == "Hone Claws":
            PL_ATK += 1
          if move == "String Shot":
            OP_SPE -= 1
          if move == "Quiver Dance":
            PL_ATK += 1
            PL_SPE += 1
            PL_DEF += 1
          if move == "Calm Mind":
            PL_ATK += 1
            PL_DEF += 1
          if move == "Iron Defence":
            PL_DEF += 2
          if move == "Growth":
            PL_ATK += 1
          if move == "Bulk Up":
            PL_ATK += 1
            PL_DEF += 1
          if move == "Harden":  
            PL_DEF += 1
          Stat_changes = [OP_DEF, OP_ATK, OP_SPE, PL_DEF, PL_ATK, PL_SPE]
          return Stat_changes

        def set_stat_change():
          global OP_Inplay_DEF_change, OP_Inplay_ATK_change, OP_Inplay_SPE_change, PL_Inplay_DEF_change, PL_Inplay_ATK_change, PL_Inplay_SPE_change, Post_PL_Inplay_ATK, Post_PL_Inplay_DEF, Post_PL_Inplay_SPE, Post_OP_Inplay_ATK, Post_OP_Inplay_DEF, Post_OP_Inplay_SPE, PL_Inplay_ATK, PL_Inplay_DEF, PL_Inplay_SPE, OP_Inplay_ATK, OP_Inplay_DEF, OP_Inplay_SPE

          #changes stats depending on the stat changes
          if OP_Inplay_ATK_change < 0:
            Post_OP_Inplay_ATK = OP_Inplay_ATK * (2 / (3 - OP_Inplay_ATK_change))
          elif OP_Inplay_ATK_change > 0:
            Post_OP_Inplay_ATK = OP_Inplay_ATK * ((2 + OP_Inplay_ATK_change) / 2)
          else:
            Post_OP_Inplay_ATK = OP_Inplay_ATK
            
          if OP_Inplay_DEF_change < 0:
            Post_OP_Inplay_DEF = OP_Inplay_DEF * (2 / (3 - OP_Inplay_DEF_change))
          elif OP_Inplay_DEF_change > 0:
            Post_OP_Inplay_DEF = OP_Inplay_DEF * ((2 + OP_Inplay_DEF_change) / 2)
          else:
            Post_OP_Inplay_DEF = OP_Inplay_DEF
            
          if OP_Inplay_SPE_change < 0:
            Post_OP_Inplay_SPE = OP_Inplay_SPE * (2 / (3 - OP_Inplay_SPE_change))
          elif OP_Inplay_SPE_change > 0:
            Post_OP_Inplay_SPE = OP_Inplay_SPE * ((2 + OP_Inplay_SPE_change) / 2)
          else:
            Post_OP_Inplay_SPE = OP_Inplay_SPE

          if PL_Inplay_DEF_change < 0:
            Post_PL_Inplay_DEF = PL_Inplay_DEF * (2 / (3 - PL_Inplay_DEF_change))
          elif PL_Inplay_DEF_change > 0:
            Post_PL_Inplay_DEF = PL_Inplay_DEF * ((2 + PL_Inplay_DEF_change) / 2)
          else:
            Post_PL_Inplay_DEF = PL_Inplay_DEF

          if PL_Inplay_ATK_change < 0:
            Post_PL_Inplay_ATK = PL_Inplay_ATK * (2 / (3 - PL_Inplay_ATK_change))
          elif PL_Inplay_ATK_change > 0:
            Post_PL_Inplay_ATK = PL_Inplay_ATK * ((2 + PL_Inplay_ATK_change) / 2)
          else:
            Post_PL_Inplay_ATK = PL_Inplay_ATK 

          if PL_Inplay_SPE_change < 0:
            Post_PL_Inplay_SPE = PL_Inplay_SPE * (2 / (3 - PL_Inplay_SPE_change))
          elif PL_Inplay_SPE_change > 0:
            Post_PL_Inplay_SPE = PL_Inplay_SPE * ((2 + PL_Inplay_SPE_change) / 2)
          else:
            Post_PL_Inplay_SPE = PL_Inplay_SPE

        def say_stat_change(pre_change, post_change, Pokemon, Trainer, stat_name):

          #just a function to say different changes
          change = pre_change - post_change
          if change == 1:
            print(Trainer, Pokemon + "'s", stat_name,"fell!")
            
          elif change == 2:
            print(Trainer, Pokemon + "'s", stat_name, "harshly fell!")
          elif change == -1:
            print(Trainer, Pokemon + "'s", stat_name, "rose!")
          elif change == -2:
            print(Trainer, Pokemon + "'s", stat_name, "sharply rose!")

        #making moves
        if Action == "2":
    #making a loop if the player enters a letter instead of an integer
          names_PL_Inplay_moves = [PL_Inplay_moves[0]["name"], PL_Inplay_moves[1]["name"], PL_Inplay_moves[2]["name"], PL_Inplay_moves[3]["name"]]
          say_PL_Inplay_moves = [PL_Inplay_moves[0]["name"], PL_Inplay_moves[0]["type"], PL_Inplay_moves[1]["name"], PL_Inplay_moves[1]["type"], PL_Inplay_moves[2]["name"], PL_Inplay_moves[2]["type"], PL_Inplay_moves[3]["name"], PL_Inplay_moves[3]["type"]]
          nothing_amount = 1 
          while nothing_amount > 0:
            nothing_amount = names_PL_Inplay_moves.count("Nothing")
            if nothing_amount > 0:
              names_PL_Inplay_moves.remove("Nothing")
              say_PL_Inplay_moves.remove("Nothing")
              say_PL_Inplay_moves.remove("i")
          move_amount = len(names_PL_Inplay_moves)
          while True:
            print("\nWhat move are you going to use?", say_PL_Inplay_moves)
            try:
              PL_Move = int(input("Type the number corresponding to move in order (1, 2, 3, 4): "))
              break
            except ValueError:
              print("\nInvalid input. Please enter a number.")

          while PL_Move < 1 or PL_Move > move_amount:
            print("\nInvalid number.")
            while True:
              print("\nWhat move are you going to use?", say_PL_Inplay_moves)
              try:
                PL_Move = int(input("Type the number corresponding to move in order (1, 2, 3, 4): "))
                break
              except ValueError:
                print("\nInvalid input. Please enter a number.")

          #if moves are stats, apply the stat function, if they arent apply the damage function
          if PL_Move == 1:
            PL_Move_used = PL_Inplay_moves[0]   
          elif PL_Move == 2:
            PL_Move_used = PL_Inplay_moves[1]     
          elif PL_Move == 3:
            PL_Move_used = PL_Inplay_moves[2]              
          elif PL_Move == 4:
            PL_Move_used = PL_Inplay_moves[3]
            
          if PL_Move_used["type"] != "stat":
              PL_Attack_Info = Move_used(PL_Move_used["power"], PL_Move_used["type"], PL_Inplay_Type[0], PL_Inplay_Type[1], OP_Inplay_Type[0], OP_Inplay_Type[1], PL_Inplay_lvl, Post_PL_Inplay_ATK, Post_OP_Inplay_DEF)
              PL_Damage = PL_Attack_Info[0]
              Move_type = PL_Attack_Info[1]
              PL_Crit_Say = PL_Attack_Info[2]
          else:
            Stat_info = stat_change(PL_Move_used["name"])
            OP_Inplay_DEF_change += Stat_info[0]
            OP_Inplay_ATK_change += Stat_info[1]
            OP_Inplay_SPE_change += Stat_info[2]
            PL_Inplay_DEF_change += Stat_info[3]
            PL_Inplay_ATK_change += Stat_info[4]
            PL_Inplay_SPE_change += Stat_info[5]
            Move_type = -500
          




          #if player is faster or a speed tie
          if Post_PL_Inplay_SPE > Post_OP_Inplay_SPE or Post_PL_Inplay_SPE == Post_OP_Inplay_SPE:
            print("\n"+PL_Inplay_pokemon,"used",PL_Move_used["name"])

            #move type is -50 or less it does damage if not, it does damage
            if Move_type > -50:
              OP_Inplay_HP = OP_Inplay_HP - PL_Damage

                #different dialogue depending on if the move was effective super effective etc
              if Move_type >= 1:
                print("It was super effective")
              elif Move_type == -2 or Move_type == -1:
                print("It wasn't very effective")
              print("It did", PL_Damage,"damage")
              print("The opponent's", OP_Inplay_pokemon,"now has", OP_Inplay_HP,"health")
              if PL_Crit_Say == 1:
                print("It was a critical hit!")
            elif Move_type > -125 and Move_type < -50:
              print("The move had no effect")
            else:

              #applys stat changes
              Pre_OP_Inplay_DEF_change = OP_Inplay_DEF_change
              Pre_OP_Inplay_ATK_change = OP_Inplay_ATK_change
              Pre_OP_Inplay_SPE_change = OP_Inplay_SPE_change
              Pre_PL_Inplay_DEF_change = PL_Inplay_DEF_change
              Pre_PL_Inplay_ATK_change = PL_Inplay_ATK_change
              Pre_PL_Inplay_SPE_change = PL_Inplay_SPE_change
              OP_Inplay_DEF_change += Stat_info[0]
              OP_Inplay_ATK_change += Stat_info[1]
              OP_Inplay_SPE_change += Stat_info[2]
              PL_Inplay_DEF_change += Stat_info[3]
              PL_Inplay_ATK_change += Stat_info[4]
              PL_Inplay_SPE_change += Stat_info[5]
              
              set_stat_change()
              say_stat_change(Pre_OP_Inplay_DEF_change, OP_Inplay_DEF_change, OP_Inplay_pokemon, "The opponent", "defense")
              say_stat_change(Pre_OP_Inplay_SPE_change, OP_Inplay_SPE_change, OP_Inplay_pokemon, "The opponent", "speed")
              say_stat_change(Pre_OP_Inplay_ATK_change, OP_Inplay_ATK_change, OP_Inplay_pokemon, "The opponent", "attack")
              say_stat_change(Pre_PL_Inplay_DEF_change, PL_Inplay_DEF_change, PL_Inplay_pokemon, "Your", "defense")
              say_stat_change(Pre_PL_Inplay_SPE_change, PL_Inplay_SPE_change, PL_Inplay_pokemon, "Your", "speed")
              say_stat_change(Pre_PL_Inplay_ATK_change, PL_Inplay_ATK_change, PL_Inplay_pokemon, "Your", "attack")
             
            #if opponant is not fainted
            if OP_Inplay_HP > 0:
              print("\n"+OP_Inplay_pokemon,"used",OP_Move_used["name"])
              if OP_Move_Type > -50:
                PL_Inplay_HP = PL_Inplay_HP - OP_Damage

                if OP_Move_Type >= 1:
                  print("It was super effective")
                elif OP_Move_Type == -1 or OP_Move_Type == -2:
                  print("It wasn't very effective")
                print("It did", OP_Damage,"damage")
                print("Your Pokemon", PL_Inplay_pokemon,"now has", PL_Inplay_HP,"health")
                if OP_Crit_Say == 1:
                  print("It was a critical hit!")
              else:
                print("The move had no effect")


          #if opponent is faster
          if Post_OP_Inplay_SPE > Post_PL_Inplay_SPE:
            print("\n"+OP_Inplay_pokemon,"used",OP_Move_used["name"])
            if OP_Move_Type > -50:
              PL_Inplay_HP = PL_Inplay_HP - OP_Damage

              if OP_Move_Type >= 1:
                print("It was super effective")
              elif OP_Move_Type == -1 or OP_Move_Type == -2:
                print("It wasn't very effective")
              print("It did", OP_Damage,"damage")
              print("Your Pokemon", PL_Inplay_pokemon,"now has", PL_Inplay_HP,"health")
              if OP_Crit_Say == 1:
                print("It was a critical hit!")
            else:
              print("The move had no effect")


            #if player is not fainted
            if PL_Inplay_HP > 0:
              print("\n"+PL_Inplay_pokemon,"used",PL_Move_used["name"])

              if Move_type > -50:
                OP_Inplay_HP = OP_Inplay_HP - PL_Damage
  
                  #different dialogue depending on if the move was effective super effective etc
                if Move_type >= 1:
                  print("It was super effective")
                elif Move_type == -2 or Move_type == -1:
                  print("It wasn't very effective")
                print("It did", PL_Damage,"damage")
                print("The opponent's", OP_Inplay_pokemon,"now has", OP_Inplay_HP,"health")
                if PL_Crit_Say == 1:
                  print("It was a critical hit!")
              elif Move_type > -125 and Move_type < -50:
                print("The move had no effect")
              else:
                Pre_OP_Inplay_DEF_change = OP_Inplay_DEF_change
                Pre_OP_Inplay_ATK_change = OP_Inplay_ATK_change
                Pre_OP_Inplay_SPE_change = OP_Inplay_SPE_change
                Pre_PL_Inplay_DEF_change = PL_Inplay_DEF_change
                Pre_PL_Inplay_ATK_change = PL_Inplay_ATK_change
                Pre_PL_Inplay_SPE_change = PL_Inplay_SPE_change
                OP_Inplay_DEF_change += Stat_info[0]
                OP_Inplay_ATK_change += Stat_info[1]
                OP_Inplay_SPE_change += Stat_info[2]
                PL_Inplay_DEF_change += Stat_info[3]
                PL_Inplay_ATK_change += Stat_info[4]
                PL_Inplay_SPE_change += Stat_info[5]
  
                
                set_stat_change()
                say_stat_change(Pre_OP_Inplay_DEF_change, OP_Inplay_DEF_change, OP_Inplay_pokemon, "The opponent", "defense")
                say_stat_change(Pre_OP_Inplay_SPE_change, OP_Inplay_SPE_change, OP_Inplay_pokemon, "The opponent", "speed")
                say_stat_change(Pre_OP_Inplay_ATK_change, OP_Inplay_ATK_change, OP_Inplay_pokemon, "The opponent", "attack")
                say_stat_change(Pre_PL_Inplay_DEF_change, PL_Inplay_DEF_change, PL_Inplay_pokemon, "Your", "defense")
                say_stat_change(Pre_PL_Inplay_SPE_change, PL_Inplay_SPE_change, PL_Inplay_pokemon, "Your", "speed")
                say_stat_change(Pre_PL_Inplay_ATK_change, PL_Inplay_ATK_change, PL_Inplay_pokemon, "Your", "attack")
              


        #Switching
        elif Action == "1" and PL_Amount >= 2:
          while True:
            print("\nWhat pokemon are you going switch to?", Switch_Shown)
            try:
              PL_switch = int(input("Type the number corresponding to the Pokemon in order (1, 2, 3, 4, 5, 6): "))
              break
            except ValueError:
              print("\nInvalid input. Please enter a number.")

          #If they type wrong number
          while PL_switch not in [1, 2, 3, 4, 5, 6]:
            print("\nInvalid number.")
            while True:
              print("\nWhat pokemon are you going switch to?", Switch_Shown)
              try:
                PL_switch = int(input("Type the number corresponding to th Pokemon in order (1, 2, 3, 4, 5, 6): "))
                break
              except ValueError:
                print("\nInvalid input. Please enter a number.")
            while PL_switch == 1 and Pokemon1[4] == "fainted" or PL_switch == 2 and Pokemon2[4] == "fainted" or PL_switch == 3 and Pokemon3[4] == "fainted" or PL_switch == 4 and Pokemon4[4] == "fainted" or PL_switch == 5 and Pokemon5[4] == "fainted" or PL_switch == 6 and Pokemon6[4] == "fainted":
              print("\nInvalid option, that Pokemon has either fainted, or does not exist")
              while True:
                print("\nWhat pokemon are you going switch to?", Switch_Shown)
                try:
                  PL_switch = int(input("Type the number corresponding to th Pokemon in order (1, 2, 3, 4, 5, 6): "))
                  break
                except ValueError:
                  print("\nInvalid input. Please enter a number.")

          #If they switch to an invalid pokemon      
          while PL_switch == 1 and Pokemon1[4] == "fainted" or PL_switch == 2 and Pokemon2[4] == "fainted" or PL_switch == 3 and Pokemon3[4] == "fainted" or PL_switch == 4 and Pokemon4[4] == "fainted" or PL_switch == 5 and Pokemon5[4] == "fainted" or PL_switch == 6 and Pokemon6[4] == "fainted":
            print("\nInvalid option, that Pokemon has either fainted, or does not exist")
            while True:
              print("\nWhat pokemon are you going switch to?", Switch_Shown)
              try:
                PL_switch = int(input("Type the number corresponding to th Pokemon in order (1, 2, 3, 4, 5, 6): "))
                break
              except ValueError:
                print("\nInvalid input. Please enter a number.")
            while PL_switch not in [1, 2, 3, 4, 5, 6]:
              print("\nInvalid number.")
              while True:
                print("\nWhat pokemon are you going switch to?", Switch_Shown)
                try:
                  PL_switch = int(input("Type the number corresponding to th Pokemon in order (1, 2, 3, 4, 5, 6): "))
                  break
                except ValueError:
                  print("\nInvalid input. Please enter a number.")

            #If the player types in the corrosponding number
          if PL_switch == 1 and PL_Pokemon[0] != "i":
            print("You switched to", PL_Pokemon[0])
            #Sets up values for proper xp distribution when enemy is knocked out
            have_been = "no"
            if PL_In1 == "yes":
              have_been = "yes"
            if have_been == "no":
              PL_In1 = "yes"
              xp_amount += 0.5
            #sets new variables like types and resets stat changes
            PL_Inplay_pokemon = Pokemon1[0]
            PL_Inplay_lvl = Pokemon1[1]
            PL_Inplay_Type[0] = Pokemon1[2]
            PL_Inplay_Type[1] = Pokemon1[3]
            PL_Inplay_HP = After_Health_list[0]
            PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5

            Post_PL_Inplay_ATK = PL_Inplay_ATK
            Post_PL_Inplay_DEF = PL_Inplay_DEF
            Post_PL_Inplay_SPE = PL_Inplay_SPE
            PL_Inplay_ATK_change = 0
            PL_Inplay_DEF_change = 0
            PL_Inplay_SPE_change = 0
            
          elif PL_switch == 2 and PL_Pokemon[1] != "i":
            print("\nYou switched to", PL_Pokemon[1])

            have_been = "no"
            if PL_In2 == "yes":
              have_been = "yes"
            if have_been == "no":
              PL_In2 = "yes"
              xp_amount += 0.5
              
            PL_Inplay_pokemon = Pokemon2[0]
            PL_Inplay_lvl = Pokemon2[1]
            PL_Inplay_Type[0] = Pokemon2[2]
            PL_Inplay_Type[1] = Pokemon2[3]
            PL_Inplay_HP = After_Health_list[1]
            PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5

            Post_PL_Inplay_ATK = PL_Inplay_ATK
            Post_PL_Inplay_DEF = PL_Inplay_DEF
            Post_PL_Inplay_SPE = PL_Inplay_SPE
            PL_Inplay_ATK_change = 0
            PL_Inplay_DEF_change = 0
            PL_Inplay_SPE_change = 0

          elif PL_switch == 3 and PL_Pokemon[2] != "i":
            print("\nYou switched to", PL_Pokemon[2])

            have_been = "no"
            if PL_In3 == "yes":
              have_been = "yes"
            if have_been == "no":
              PL_In3 = "yes"
              xp_amount += 0.5
              
            PL_Inplay_pokemon = Pokemon3[0]
            PL_Inplay_lvl = Pokemon3[1]
            PL_Inplay_Type[0] = Pokemon3[2]
            PL_Inplay_Type[1] = Pokemon3[3]
            PL_Inplay_HP = After_Health_list[2]
            PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5

            Post_PL_Inplay_ATK = PL_Inplay_ATK
            Post_PL_Inplay_DEF = PL_Inplay_DEF
            Post_PL_Inplay_SPE = PL_Inplay_SPE
            PL_Inplay_ATK_change = 0
            PL_Inplay_DEF_change = 0
            PL_Inplay_SPE_change = 0

          elif PL_switch == 4 and PL_Pokemon[3] != "i":
            print("\nYou switched to", PL_Pokemon[3])
            
            have_been = "no"
            if PL_In4 == "yes":
              have_been = "yes"
            if have_been == "no":
              PL_In4 = "yes"
              xp_amount += 0.5
              
            PL_Inplay_pokemon = Pokemon4[0]
            PL_Inplay_lvl = Pokemon4[1]
            PL_Inplay_Type[0] = Pokemon4[2]
            PL_Inplay_Type[1] = Pokemon4[3]
            PL_Inplay_HP = After_Health_list[3]
            PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5

            Post_PL_Inplay_ATK = PL_Inplay_ATK
            Post_PL_Inplay_DEF = PL_Inplay_DEF
            Post_PL_Inplay_SPE = PL_Inplay_SPE
            PL_Inplay_ATK_change = 0
            PL_Inplay_DEF_change = 0
            PL_Inplay_SPE_change = 0

          elif PL_switch == 5 and PL_Pokemon[4] != "i":
            print("\nYou switched to", PL_Pokemon[4])

            have_been = "no"
            if PL_In5 == "yes":
              have_been = "yes"
            if have_been == "no":
              PL_In5 = "yes"
              xp_amount += 0.5
              
            PL_Inplay_pokemon = Pokemon5[0]
            PL_Inplay_lvl = Pokemon5[1]
            PL_Inplay_Type[0] = Pokemon5[2]
            PL_Inplay_Type[1] = Pokemon5[3]
            PL_Inplay_HP = After_Health_list[4]
            PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5

            Post_PL_Inplay_ATK = PL_Inplay_ATK
            Post_PL_Inplay_DEF = PL_Inplay_DEF
            Post_PL_Inplay_SPE = PL_Inplay_SPE
            PL_Inplay_ATK_change = 0
            PL_Inplay_DEF_change = 0
            PL_Inplay_SPE_change = 0

          elif PL_switch == 6 and PL_Pokemon[5] != "i":
            print("\nYou switched to", PL_Pokemon[5])
            have_been = "no"
            if PL_In6 == "yes":
              have_been = "yes"
            if have_been == "no":
              PL_In6 = "yes"
              xp_amount += 0.5
              
            PL_Inplay_pokemon = Pokemon6[0]
            PL_Inplay_lvl = Pokemon6[1]
            PL_Inplay_Type[0] = Pokemon6[2]
            PL_Inplay_Type[1] = Pokemon6[3]
            PL_Inplay_HP = After_Health_list[5]
            PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
            PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5

            Post_PL_Inplay_ATK = PL_Inplay_ATK
            Post_PL_Inplay_DEF = PL_Inplay_DEF
            Post_PL_Inplay_SPE = PL_Inplay_SPE
            PL_Inplay_ATK_change = 0
            PL_Inplay_DEF_change = 0
            PL_Inplay_SPE_change = 0

          #Redoing damage calcs for new stats
          OP_Attack_Info1 = Move_used(OP_Inplay_moves[0]["power"], OP_Inplay_moves[0]["type"], OP_Inplay_Type[0], OP_Inplay_Type[1], PL_Inplay_Type[0], PL_Inplay_Type[1], OP_Inplay_lvl, Post_OP_Inplay_ATK, Post_PL_Inplay_DEF)
          OP_Attack_Info2 = Move_used(OP_Inplay_moves[1]["power"], OP_Inplay_moves[1]["type"], OP_Inplay_Type[0], OP_Inplay_Type[1], PL_Inplay_Type[0], PL_Inplay_Type[1], OP_Inplay_lvl, Post_OP_Inplay_ATK, Post_PL_Inplay_DEF)
          OP_Attack_Info3 = Move_used(OP_Inplay_moves[2]["power"], OP_Inplay_moves[2]["type"], OP_Inplay_Type[0], OP_Inplay_Type[1], PL_Inplay_Type[0], PL_Inplay_Type[1], OP_Inplay_lvl, Post_OP_Inplay_ATK, Post_PL_Inplay_DEF)
          if OP_Attack_Info1[0] >= OP_Attack_Info2[0] and OP_Attack_Info1[0] >= OP_Attack_Info3[0]:
            OP_Damage = OP_Attack_Info1[0]
            OP_Move_Type = OP_Attack_Info1[1]
            OP_Crit_Say = OP_Attack_Info1[2]
            OP_Move_used = OP_Inplay_moves[0]
          elif OP_Attack_Info2[0] > OP_Attack_Info1[0] and OP_Attack_Info2[0] >= OP_Attack_Info2[0]:
            OP_Damage = OP_Attack_Info2[0]
            OP_Move_Type = OP_Attack_Info2[1]
            OP_Crit_Say = OP_Attack_Info2[2]
            OP_Move_used = OP_Inplay_moves[1]
          elif OP_Attack_Info3[0] > OP_Attack_Info1[0] and OP_Attack_Info3[0] > OP_Attack_Info2[0]:
            OP_Damage = OP_Attack_Info3[0]
            OP_Move_Type = OP_Attack_Info3[1]
            OP_Crit_Say = OP_Attack_Info3[2]
            OP_Move_used = OP_Inplay_moves[2]
          #opponent's move
          print("\n"+OP_Inplay_pokemon,"used",OP_Move_used["name"])
          if OP_Move_Type > -50:
            PL_Inplay_HP = PL_Inplay_HP - OP_Damage

            #different dialogue depending on if the move was effective super effective etc
            if OP_Move_Type >= 1:
              print("It was super effective")
            elif OP_Move_Type == -1 or OP_Move_Type == -2:
              print("It wasn't very effective")
            print("It did", OP_Damage,"damage")
            print("Your Pokemon", PL_Inplay_pokemon,"now has", PL_Inplay_HP,"health")
            if OP_Crit_Say == 1:
              print("It was a critical hit!")
          else:
            print("The move had no effect")

        #using an item
        elif Action == "3" and item_amount > 0:
          
          def item_find(list, item_num):      
              #a function to find the item base off input
              item_num -= 1 
              item = list[item_num]
              return item
            
          #a loop to add (#) after an item 
          item_index = 0
          item_add = 1
          items_show = items.copy()
        
          while item_add <= item_amount:
            str_item_add = str(item_add)
            items_show[item_index] = items_show[item_index] + "(" + str_item_add + ")"
            item_index += 1
            item_add += 1

          print("")
          #loop to get item input
          while True:
            try:
              print(items_show)
              item_choice = int(input("Pick an item: "))
              if 0 > item_choice or item_choice > item_add:
                print("Invalid option try again")
                continue
              item = item_find(items, item_choice)
              #if there are no revivable pokemon
              if item == "revive" or item == "max revive":
                if len(Revive_Shown) == 0:
                  print("You have no fainted Pokemon, a revive can not be used")
                  continue
            except ValueError:
              print("Invalid option try again")
              continue
            break
              
            
           
          #doesnt remove pokeballs
          if item not in ["pokeball", "great ball" ,"ultra ball","master ball"]:
            items.remove(item)
          #if the item is a potion
          if item == "potion" or item == "super potion" or item == "hyper potion" or item == "max potion":
            print("")
            print("What Pokemon are you going to use the item on?")
            #finds the pokemon that needs the potion
            while True:
              try:
                print(Switch_Shown)
                PL_item_use = int(input("Type the number corresponding to the Pokemon in order (1, 2, 3, 4, 5, 6): "))
                if PL_item_use not in [1, 2, 3, 4, 5, 6]:
                  print("\nInvalid number.")
                  continue
                if PL_item_use == 1 and Pokemon1[4] == "fainted" or PL_item_use == 2 and Pokemon2[4] == "fainted" or PL_item_use == 3 and Pokemon3[4] == "fainted" or PL_item_use == 4 and Pokemon4[4] == "fainted" or PL_item_use == 5 and Pokemon5[4] == "fainted" or PL_item_use == 6 and Pokemon6[4] == "fainted":
                  print("\nInvalid option, that Pokemon has either fainted, or does not exist")
                  continue
              except ValueError:
                print("\nInvalid input. Please enter a number.")
                continue
              break
            #potion use function
            def potion_use(index, after_list, start_list, inplay_pokemon, inplay_health, amount, pokemon_list):
              #gets the index of the pokemon and changes health due to it, maxes at max health
              index -= 1
              pre_heal_health = after_list[index]
              after_list[index] += amount
              if after_list[index] > start_list[index]:
                after_list[index] = start_list[index]
              difference_health = after_list[index] - pre_heal_health
              if inplay_pokemon == pokemon_list[index]:
                inplay_health += difference_health
              return after_list, difference_health, inplay_health

           #applies the effect of potions   
            if item == "potion":
              After_Health_list, difference_health, PL_Inplay_HP = potion_use(PL_item_use, After_Health_list, Start_Health_list, PL_Inplay_pokemon, PL_Inplay_HP, 20, PL_Pokemon)
            elif item == "super potion":
              After_Health_list, difference_health, PL_Inplay_HP = potion_use(PL_item_use, After_Health_list, Start_Health_list, PL_Inplay_pokemon, PL_Inplay_HP, 60, PL_Pokemon)
            elif item == "hyper potion":
              After_Health_list, difference_health, PL_Inplay_HP = potion_use(PL_item_use, After_Health_list, Start_Health_list, PL_Inplay_pokemon,  PL_Inplay_HP, 120, PL_Pokemon)
            elif item == "max potion":
              After_Health_list, difference_health, PL_Inplay_HP = potion_use(PL_item_use, After_Health_list, Start_Health_list, PL_Inplay_pokemon,  PL_Inplay_HP, 999999999, PL_Pokemon)

            
            PL_item_use -= 1
            print("")
            print("You used a", item, "on", PL_Pokemon[PL_item_use], "it healed", difference_health, "and", PL_Pokemon[PL_item_use], "is now at", After_Health_list[PL_item_use])

          #if the item is a revive
          elif item == "revive" or item == "max revive":

            #gets the pokemon that will be used on
            print("")
            print("What Pokemon are you going to use the item on?")
            while True:
              print(Revive_Shown)
              try:
                PL_item_use = int(input("Type the number corresponding to the Pokemon in order (1, 2, 3, 4, 5, 6): "))
                if PL_item_use not in [1, 2, 3, 4, 5, 6]:
                  print("\nInvalid number.")
                  continue
                #if the pokemon is alive does not allow it to be used
                if PL_item_use == 1 and Pokemon1[4] == "alive" or PL_item_use == 2 and Pokemon2[4] == "alive" or PL_item_use == 3 and Pokemon3[4] == "alive" or PL_item_use == 4 and Pokemon4[4] == "alive" or PL_item_use == 5 and Pokemon5[4] == "alive" or PL_item_use == 6 and Pokemon6[4] == "alive":
                  print("\nInvalid option, that Pokemon has either not fainted, or does not exist")
                  continue
              except ValueError:
                print("\nInvalid input. Please enter a number.")
                continue
              break

            #revive use function
            def revive_use(index, after_list, start_list, amount):
              #makes the pokemon's new health, different amount depending on the item
              index -= 1
              after_list[index] = math.floor(start_list[index] * amount)
              return after_list
                
            if item == "revive":
              After_Health_list = revive_use(PL_item_use, After_Health_list, Start_Health_list, 0.5)
            elif item == "max revive":
              After_Health_list = revive_use(PL_item_use, After_Health_list, Start_Health_list, 1)
            PL_item_use -= 1

            #adds one to the pl amount and makes the pokemon alive
            print("You used a", item, "on", PL_Pokemon[PL_item_use] + ".", PL_Pokemon[PL_item_use], "now has", After_Health_list[PL_item_use], "health")
            PL_Amount += 1
            if PL_Pokemon[PL_item_use] == Pokemon1[0]:
              Pokemon1[4] = "alive"
            elif PL_Pokemon[PL_item_use] == Pokemon2[0]:
              Pokemon2[4] = "alive"
            elif PL_Pokemon[PL_item_use] == Pokemon3[0]:
              Pokemon3[4] = "alive"
            elif PL_Pokemon[PL_item_use] == Pokemon4[0]:
              Pokemon4[4] = "alive"
            elif PL_Pokemon[PL_item_use] == Pokemon5[0]:
              Pokemon5[4] = "alive"
            elif PL_Pokemon[PL_item_use] == Pokemon6[0]:
              Pokemon6[4] = "alive"

          #if the item is a pokeball
          elif item == "pokeball" or item == "great ball" or item == "ultra ball" or item == "master ball":
            if item != "ultra ball":
              print("You threw a", item)
            else:
              print("You threw an ultra ball")
            # catch probabilty function
            def catch_function(item, OP_HP, OP_Start_Health):
              # the number found is greater than 75 its a catch, greater chance up untill 2 times with less health
              proportional_cr = (((abs(OP_HP - OP_Start_Health) + 1)/OP_Start_Health)) + 1
              if item == "pokeball":
                catch_rate = random.randint(math.floor(15*proportional_cr), 100)
              elif item == "great ball":
                catch_rate = random.randint(math.floor(25*proportional_cr), 100)
              elif item == "ultra ball":
                catch_rate = random.randint(math.floor(35*proportional_cr), 100)
              elif item == "master ball":
                catch_rate = random.randint(75, 100)
              if catch_rate >= 75:
                return "success"
              else:
                return "fail"
                      
            catch_con = catch_function(item, OP_Inplay_HP, OP_Pokemon1_Start_Health)
            #if the catch is a success add it to the pokemon list if there is no room prompt a switch out, sets the values depending on the OP values
            if catch_con == "success":
              if PL_Pokemon.count("i") > 0:
                Pokemon_Index = PL_Pokemon.index("i")
                if Pokemon_Index == 1:
                  PL_Pokemon[1] = OP_Inplay_pokemon
                  Pokemon2 = OP_Pokemon1
                  Pokemon2_moves = OP_Pokemon1_moves
                  Pokemon2_moves_dictionary = OP_Pokemon1_moves_dictionary
                  
                elif Pokemon_Index == 2:
                  PL_Pokemon[2] = OP_Inplay_pokemon
                  Pokemon3 = OP_Pokemon1
                  Pokemon3_moves = OP_Pokemon1_moves
                  Pokemon3_moves_dictionary = OP_Pokemon1_moves_dictionary
                elif Pokemon_Index == 3:
                  PL_Pokemon[3] = OP_Inplay_pokemon
                  Pokemon4 = OP_Pokemon1
                  Pokemon4_moves = OP_Pokemon1_moves
                  Pokemon4_moves_dictionary = OP_Pokemon1_moves_dictionary
                elif Pokemon_Index == 4:
                  PL_Pokemon[4] = OP_Inplay_pokemon
                  Pokemon5 = OP_Pokemon1
                  Pokemon5_moves = OP_Pokemon1_moves
                  Pokemon5_moves_dictionary = OP_Pokemon1_moves_dictionary
                elif Pokemon_Index == 5:
                  PL_Pokemon[5] = OP_Inplay_pokemon
                  Pokemon6 = OP_Pokemon1
                  Pokemon6_moves = OP_Pokemon1_moves
                  Pokemon6_moves_dictionary = OP_Pokemon1_moves_dictionary
                print("You caught", OP_Inplay_pokemon, "It was added to your party!")
              else:
                while True:
                  print("")
                  print("You caught", OP_Inplay_pokemon, "Your party is full, what Pokemon will you replace?")
                  print(PL_Pokemon)
                  try:
                    replace = int(input("Type the number corresponding to the Pokemon in order (1, 2, 3, 4, 5, 6) or type 7 to not replace a Pokemon: "))
                    if replace not in [1,2,3,4,5,6, 7]:
                      print("Invalid number try again")
                      continue
                  except ValueError:
                    print("Invaliud input, enter a number")
                    continue
                #Sets more stats for new replacement
                if replace != 7:
                  if replace == 1:
                    replaced = PL_Pokemon[0]
                    PL_Pokemon[0] = OP_Inplay_pokemon
                    Pokemon1 = OP_Pokemon1
                    Pokemon1_moves = OP_Pokemon1_moves
                    Pokemon1_moves_dictionary = OP_Pokemon1_moves_dictionary
                  elif replace == 2:
                    replaced = PL_Pokemon[1]
                    PL_Pokemon[1] = OP_Inplay_pokemon
                    Pokemon2[0] = OP_Inplay_pokemon
                    Pokemon2 = OP_Pokemon1
                    Pokemon2_moves = OP_Pokemon1_moves
                    Pokemon2_moves_dictionary = OP_Pokemon1_moves_dictionary
                  elif replace == 3:
                    replaced = PL_Pokemon[2]
                    PL_Pokemon[2] = OP_Inplay_pokemon
                    Pokemon3 = OP_Pokemon1
                    Pokemon3_moves = OP_Pokemon1_moves
                    Pokemo3_moves_dictionary = OP_Pokemon1_moves_dictionary
                  elif replace == 4:
                    replaced = PL_Pokemon[3]
                    PL_Pokemon[3] = OP_Inplay_pokemon
                    Pokemon4 = OP_Pokemon1
                    Pokemon4_moves = OP_Pokemon1_moves
                    Pokemon4_moves_dictionary = OP_Pokemon1_moves_dictionary
                  elif replace == 5:
                    replaced = PL_Pokemon[4]
                    PL_Pokemon[4] = OP_Inplay_pokemon
                    Pokemon5 = OP_Pokemon1
                    Pokemon5_moves = OP_Pokemon1_moves
                    Pokemon5_moves_dictionary = OP_Pokemon1_moves_dictionary
                  elif replace == 6:
                    replaced = PL_Pokemon[5]
                    PL_Pokemon[5] = OP_Inplay_pokemon
                    Pokemon6 = OP_Pokemon1
                    Pokemon6_moves = OP_Pokemon1_moves
                    Pokemon6_moves_dictionary = OP_Pokemon1_moves_dictionary

                    print(OP_Inplay_pokemon, "replaced", replaced, "goodbye", replaced + "! You'll be missed!")
                  else:
                    print(OP_Inplay_pokemon,"Was not added to the party")
              OP_Amount = 0                         
            #if it fails say it broke out
            if catch_con == "fail":
                print("\nAww, it broke out")    

          #attack after the item use or the pokeball fails
          if catch_con == "fail":
            print("\n"+OP_Inplay_pokemon,"used",OP_Move_used["name"])
            if OP_Move_Type > -50:
              PL_Inplay_HP = PL_Inplay_HP - OP_Damage
  
              #different dialogue depending on if the move was effective super effective etc
              if OP_Move_Type >= 1:
                print("It was super effective")
              elif OP_Move_Type == -1 or OP_Move_Type == -2:
                print("It wasn't very effective")
              print("It did", OP_Damage,"damage")
              print("Your POkemon", PL_Inplay_pokemon,"now has", PL_Inplay_HP,"health")
              if OP_Crit_Say == 1:
                print("It was a critical hit!")
            else:
              print("The move had no effect")
            
        #if the opponent's pokemon faints set new stats for pokemon switched in
        if OP_Inplay_HP <= 0:

          #Learning moves function
          def learning_moves(learn_set, level, moves, pokemon):
            #checks the amount of moves to see if a move has to be replaced
            moves_names_list = [moves[0]["name"], moves[1]["name"], moves[2]["name"], moves[3]["name"]]
            move_amount = len(learn_set)

            #checks for moves move_amount times
            for i in range(move_amount):
              #takes i and checks if the move at index i has been learned, and checks if level is high enough
              if level >= learn_set[i]["level"] and learn_set[i]["learned"] == "no":
                if moves_names_list.count("Nothing") > 0:
                  print("")
                  print("Your", pokemon[0], "learned", learn_set[i]["move"]["name"], learn_set[i]["move"]["description"])
                  input("(enter)")

                  if moves_names_list[1] == "Nothing":
                    moves[1] = learn_set[i]["move"]
                  elif moves_names_list[2] == "Nothing":
                    moves[2] = learn_set[i]["move"]
                  else:
                    moves[3] = learn_set[i]["move"]
                #If the pokemon has too many moves
                else:
                  print("")
                  print("Your", pokemon[0], "is trying to learn", learn_set[i]["move"]["name"], learn_set[i]["move"]["description"])
                  print("But your Pokemon already has 4 moves, what move would you like replace?", moves_names_list)
                  input("(enter)")
                  #input loop for replacable moves, and makes sure they want to replace a move or skip the move
                  
                  while True:
                    try:
                      replace = int(input("Type the number with the corrosponding move, type 5 to skip this move [1, 2, 3, 4, 5]: ")) - 1
                    except ValueError:
                      print("\nInvalid input. Please eneter a number")
                      continue
                    if replace not in [0, 1,2, 3, 4]:
                      print("Invalid number, try again")
                      continue
                    if replace in [0, 1, 2, 3]:
                      while True:
                        print("Are you sure you want to delete", moves[replace]["name"] + "?", moves[replace]["description"])
                        you_sure = input("(yes/no): ")
                        if you_sure not in ["yes", "no"]:
                          print("Invalid input, try again")
                          continue
                        else:
                          break
                    else:
                      while True:
                        print("Are you sure you want to skip", learn_set[i]["move"]["name"] + "?")
                        you_sure = input("(yes/no): ")
                        if you_sure not in ["yes", "no"]:
                          print("Invalid input, try again")
                          continue
                        else:
                          if you_sure == "yes":
                            print(pokemon[0], "Did not learn", learn_set[i]["move"]["name"])
                          break
                    if you_sure == "no":
                      continue
                    break
                  if replace != 4:
                    print(pokemon[0], "forgot", moves[replace]["name"], "and learned", learn_set[i]["move"]["name"])
                    moves[replace] = learn_set[i]["move"]
                learn_set[i]["learned"] = "yes"
            return learn_set, moves

          def evolve_check(pokemon, learn_set):
            #Evolve level is in the pokemon's stats, if the level is high enough, they can evolve
            if pokemon[1] >= pokemon[5]:
              print("What?")
              print(pokemon[0], "is evolving!")
              input("dun-da dun-da dun-da dun-da (enter)")
              print("Congratulations! Your", pokemon[0], "evolved into", pokemon[7]["name"] + "!")
              #all of the info for the evolved pokemon is at 7 for the unevolved pokemon, so set that to new evolution
              learn_set = pokemon[6]
              pokemon[0] = pokemon[7]["name"]
              pokemon[2] = pokemon[7]["type1"]
              pokemon[3] = pokemon[7]["type2"]
              pokemon[5] = pokemon[7]["evolve"]
              pokemon[6] = pokemon[7]["evo_learnset"]
              pokemon[7] = pokemon[7]["evolution"]
              
              
            return pokemon[0], pokemon[2], pokemon[3], pokemon[5], pokemon[6], pokemon[7], learn_set
          #gets the xp value and adds the right amount to the right pokemon
          xp_value = math.floor((((OP_Inplay_stats[4]*OP_Inplay_lvl)/5*1/xp_amount*((2*OP_Inplay_lvl +10)/(OP_Inplay_lvl+PL_Inplay_lvl + 10))**2.5)+1)*1.2*1.5)

          print("Your Pokemon gained", xp_value,"xp!")
          #checks if the pokemon contributed to the fainting of the enemy,if so adds xp, if xp is enough to get another level, add a level, check multiple times to make sure if it gets enough xp to level up multiple times, adds a level, checks if a pokemon evolves and checks if the pokemon learns a move
          if PL_In1 == "yes":    
            
            Pokemon1_Xp[0] += xp_value
            #Adds the new xp to each pokemon, checks if it has more than the required xp, if it does, go through the loop
            while Pokemon1_Xp[0] >= Pokemon1_Xp[1]:
            #subtracts the needed xp, adds a level, sets new xp target, if the pokemon gets enough xp to level up again, goes through the loop again with the new level changes, until the pokemon does not have anymore xp
              Pokemon1_Xp[0] = abs(Pokemon1_Xp[1] - Pokemon1_Xp[0])
              Pokemon1[1] += 1
              Pokemon1_Xp[1] = Pokemon1[1]**3
              print("Your Pokemon", Pokemon1[0], "leveled up to level", Pokemon1[1])
              Pokemon1[0], Pokemon1[2], Pokemon1[3], Pokemon1[5], Pokemon1[6], Pokemon1[7], Pokemon1_moves_dictionary = evolve_check(Pokemon1, Pokemon1_moves_dictionary)
              Pokemon1_moves_dictionary, Pokemon1_moves = learning_moves(Pokemon1_moves_dictionary, Pokemon1[1], Pokemon1_moves, Pokemon1)
            PL_In1 = "no"            
          if PL_In2 == "yes":            
            Pokemon2_Xp[0] += xp_value           
            while Pokemon2_Xp[0] >= Pokemon2_Xp[1]:
              Pokemon2_Xp[0] = abs(Pokemon2_Xp[1] - Pokemon2_Xp[0])
              Pokemon2[1] += 1
              Pokemon2_Xp[1] = Pokemon2[1]**3
              print("Your Pokemon", Pokemon2[0], "leveled up to level", Pokemon2[1])
              Pokemon2_moves_dictionary, Pokemon2_moves = learning_moves(Pokemon2_moves_dictionary, Pokemon2[1], Pokemon2_moves, Pokemon2)
            PL_In2 = "no"
          if PL_In3 == "yes":
            Pokemon3_Xp[0] += xp_value
            while Pokemon3_Xp[0] >= Pokemon3_Xp[1]:
              Pokemon3_Xp[0] = abs(Pokemon3_Xp[1] - Pokemon3_Xp[0])
              Pokemon3[1] += 1
              Pokemon3_Xp[1] = Pokemon3[1]**3
              print("Your Pokemon", Pokemon3[0], "leveled up to level", Pokemon3[1])
              Pokemon3_moves_dictionary, Pokemon3_moves = learning_moves(Pokemon3_moves_dictionary, Pokemon3[1], Pokemon3_moves, Pokemon3)
            PL_In3 = "no"
          if PL_In4 == "yes":
            Pokemon4_Xp[0] += xp_value
            while Pokemon4_Xp[0] >= Pokemon4_Xp[1]:
              Pokemon4_Xp[0] = abs(Pokemon4_Xp[1] - Pokemon4_Xp[0])
              Pokemon4[1] += 1
              Pokemon4_Xp[1] = Pokemon4[1]**3
              print("Your Pokemon", Pokemon4[0], "leveled up to level", Pokemon4[1])
              Pokemon4_moves_dictionary, Pokemon4_moves = learning_moves(Pokemon4_moves_dictionary, Pokemon4[1], Pokemon4_moves, Pokemon4)
            PL_In4 = "no"
          if PL_In5 == "yes":
            Pokemon5_Xp[0] += xp_value
            while Pokemon5_Xp[0] >= Pokemon5_Xp[1]:
              Pokemon5_Xp[0] = abs(Pokemon5_Xp[1] - Pokemon5_Xp[0])
              Pokemon5[1] += 1
              Pokemon5_Xp[1] = Pokemon5[1]**3
              print("Your Pokemon", Pokemon5[0], "leveled up to level", Pokemon5[1])
              Pokemon5_moves_dictionary, Pokemon5_moves = learning_moves(Pokemon5_moves_dictionary, Pokemon5[1], Pokemon5_moves, Pokemon5)
            PL_In5 = "no"
          if PL_In6 == "yes":
            Pokemon6_Xp[0] += xp_value
            while Pokemon6_Xp[0] >= Pokemon6_Xp[1]:
              Pokemon6_Xp[0] = abs(Pokemon6_Xp[1] - Pokemon6_Xp[0])
              Pokemon6[1] += 1
              Pokemon6_Xp[1] = Pokemon6[1]**3
              print("Your Pokemon", Pokemon6[0], "leveled up to level", Pokemon6[1])
              Pokemon6_moves_dictionary, Pokemon6_moves = learning_moves(Pokemon6_moves_dictionary, Pokemon6[1], Pokemon6_moves, Pokemon6)
            PL_In6 = "no"

          xp_amount = 1

          def new_health(pokemon , Start_Health, After_Health, number, base_stats):
            Start_new_Health = math.floor(0.01 * (2 * base_stats[0]+ HIV + math.floor(0.25 * 85)) * pokemon[1]) + pokemon[1] + 10
            difference_health = Start_new_Health - Start_Health[number]
            After_Health[number] += difference_health
            Start_Health[number] = Start_new_Health
            return After_Health, Start_Health

            #If a pokemon levels up it sets their new stats
          if Pokemon1[4] != "fainted":  
            if PL_Inplay_pokemon == Pokemon1[0]:
              PL_In1 = "yes"
              PL_Inplay_lvl = Pokemon1[1]
              After_Health_list[0]= PL_Inplay_HP
            health_lists = new_health(Pokemon1, Start_Health_list, After_Health_list, 0, Pokemon1_base_stats)
            After_Health_list = health_lists[0]
            Start_Health_list = health_lists[1]
            if PL_Inplay_pokemon == Pokemon1[0]:
              PL_Inplay_HP = After_Health_list[0]
              
          if Pokemon2[4] != "fainted" or Pokemon2[0] != "i":
            if PL_Inplay_pokemon == Pokemon2[0]:
              PL_In2 = "yes"
              PL_Inplay_lvl = Pokemon2[1]
              After_Health_list[1] = PL_Inplay_HP
            health_lists = new_health(Pokemon2, Start_Health_list, After_Health_list, 1, Pokemon2_base_stats)
            After_Health_list = health_lists[0]
            Start_Health_list = health_lists[1]
            if PL_Inplay_pokemon == Pokemon2[0]:
              PL_Inplay_HP = After_Health_list[1]
              
          if Pokemon3[4] != "fainted" or Pokemon3[0] != "i":
            if PL_Inplay_pokemon == Pokemon3[0]:
              PL_In3 = "yes"
              PL_Inplay_lvl = Pokemon3[1]
              After_Health_list[2] = PL_Inplay_HP  
            health_lists = new_health(Pokemon3, Start_Health_list, After_Health_list, 2, Pokemon3_base_stats)
            After_Health_list = health_lists[0]
            Start_Health_list = health_lists[1]
            if PL_Inplay_pokemon == Pokemon3[0]:
              PL_Inplay_HP = After_Health_list[2]
              
          if Pokemon4[4] != "fainted" or Pokemon4[0] != "i":
            if PL_Inplay_pokemon == Pokemon4[0]:
              PL_In4 = "yes"
              PL_Inplay_lvl = Pokemon4[1]
              After_Health_list[3] = PL_Inplay_HP 
            health_lists = new_health(Pokemon4, Start_Health_list, After_Health_list, 3, Pokemon4_base_stats)
            After_Health_list = health_lists[0]
            Start_Health_list = health_lists[1]
            if PL_Inplay_pokemon == Pokemon4[0]:
              PL_Inplay_HP = After_Health_list[3]
              
          if Pokemon5[4] != "fainted" or Pokemon5[0] != "i":
            if PL_Inplay_pokemon == Pokemon5[0]:
              PL_In5 = "yes"
              PL_Inplay_lvl = Pokemon5[1]
              PL_Inplay_HP = After_Health_list[4]
              After_Health_list[4] = PL_Inplay_HP 
            health_lists = new_health(Pokemon5, Start_Health_list, After_Health_list, 4, Pokemon5_base_stats)
            After_Health_list = health_lists[0]
            Start_Health_list = health_lists[1]
            if PL_Inplay_pokemon == Pokemon5[0]:
              PL_Inplay_HP = After_Health_list[4]
          if Pokemon6[4] != "fainted" or Pokemon6[0] != "i":
            if PL_Inplay_pokemon == Pokemon6[0]:
              PL_In6 = "yes"
              PL_Inplay_lvl = Pokemon6[1]
              After_Health_list[5] = PL_Inplay_HP              
            health_lists = new_health(Pokemon6, Start_Health_list, After_Health_list, 5, Pokemon6_base_stats)
            After_Health_list = health_lists[0]
            Start_Health_list = health_lists[1]
            if PL_Inplay_pokemon == Pokemon6[0]:
              PL_Inplay_HP = After_Health_list[5]
              
          
          PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
          PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
          PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
          
          print("The opponent's", OP_Inplay_pokemon,"has fainted")
          if OP_Amount >= 2 and OP_Inplay_pokemon == OP_Pokemon[0]:
            print("\nThe opponent sent out", OP_Pokemon[1])
            OP_Inplay_pokemon = OP_Pokemon2[0]
            OP_Inplay_lvl = OP_Pokemon2[1]
            OP_Inplay_Type[0] = OP_Pokemon2[2]
            OP_Inplay_Type[1] = OP_Pokemon2[3]
            OP_Inplay_HP = OP_Pokemon2_HP
            OP_Inplay_stats = OP_Pokemon2_base_stats
            OP_Inplay_moves = OP_Pokemon2_moves
            OP_Pokemon[0] = "i"
            OP_Inplay_ATK = math.floor(0.01 * (2 * OP_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5
            OP_Inplay_DEF =  math.floor(0.01 * (2 * OP_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5
            OP_Inplay_SPE = math.floor(0.01 * (2 * OP_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5

            Post_OP_Inplay_ATK = OP_Inplay_ATK
            Post_OP_Inplay_DEF = OP_Inplay_DEF
            Post_OP_Inplay_SPE = OP_Inplay_SPE
            OP_Inplay_ATK_change = 0
            OP_Inplay_DEF_change = 0
            OP_Inplay_SPE_change = 0
            
          elif OP_Amount >= 2 and OP_Inplay_pokemon == OP_Pokemon[1]:
            print("\nThe opponent sent out", OP_Pokemon[2])
            OP_Inplay_pokemon = OP_Pokemon3[0]
            OP_Inplay_lvl = OP_Pokemon3[1]
            OP_Inplay_Type[0] = OP_Pokemon3[2]
            OP_Inplay_Type[1] = OP_Pokemon3[3]
            OP_Inplay_HP = OP_Pokemon3_HP
            OP_Inplay_stats = OP_Pokemon3_base_stats
            OP_Inplay_moves = OP_Pokemon3_moves
            OP_Pokemon[1] = "i"
            OP_Inplay_ATK = math.floor(0.01 * (2 * OP_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5
            OP_Inplay_DEF =  math.floor(0.01 * (2 * OP_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5
            OP_Inplay_SPE = math.floor(0.01 * (2 * OP_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5

            Post_OP_Inplay_ATK = OP_Inplay_ATK
            Post_OP_Inplay_DEF = OP_Inplay_DEF
            Post_OP_Inplay_SPE = OP_Inplay_SPE
            OP_Inplay_ATK_change = 0
            OP_Inplay_DEF_change = 0
            OP_Inplay_SPE_change = 0
            
          elif OP_Amount >= 2 and OP_Inplay_pokemon == OP_Pokemon[2]:
            print("\nThe opponent sent out", OP_Pokemon[3])
            OP_Inplay_pokemon = OP_Pokemon4[0]
            OP_Inplay_lvl = OP_Pokemon4[1]
            OP_Inplay_Type[0] = OP_Pokemon4[2]
            OP_Inplay_Type[1] = OP_Pokemon4[3]
            OP_Inplay_HP = OP_Pokemon4_HP
            OP_Inplay_stats = OP_Pokemon4_base_stats
            OP_Inplay_moves = OP_Pokemon4_moves
            OP_Pokemon[2] = "i"
            OP_Inplay_ATK = math.floor(0.01 * (2 * OP_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5
            OP_Inplay_DEF =  math.floor(0.01 * (2 * OP_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5
            OP_Inplay_SPE = math.floor(0.01 * (2 * OP_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5

            Post_OP_Inplay_ATK = OP_Inplay_ATK
            Post_OP_Inplay_DEF = OP_Inplay_DEF
            Post_OP_Inplay_SPE = OP_Inplay_SPE
            OP_Inplay_ATK_change = 0
            OP_Inplay_DEF_change = 0
            OP_Inplay_SPE_change = 0
            
          elif OP_Amount >= 2 and OP_Inplay_pokemon == OP_Pokemon[3]:
            print("\nThe opponent sent out", OP_Pokemon[4])
            OP_Inplay_pokemon = OP_Pokemon5[0]
            OP_Inplay_lvl = OP_Pokemon5[1]
            OP_Inplay_Type[0] = OP_Pokemon5[2]
            OP_Inplay_Type[1] = OP_Pokemon5[3]
            OP_Inplay_HP = OP_Pokemon5_HP
            OP_Inplay_stats = OP_Pokemon5_base_stats
            OP_Inplay_moves = OP_Pokemon5_moves
            OP_Pokemon[3] = "i"
            OP_Inplay_ATK = math.floor(0.01 * (2 * OP_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5
            OP_Inplay_DEF =  math.floor(0.01 * (2 * OP_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5
            OP_Inplay_SPE = math.floor(0.01 * (2 * OP_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5

            Post_OP_Inplay_ATK = OP_Inplay_ATK
            Post_OP_Inplay_DEF = OP_Inplay_DEF
            Post_OP_Inplay_SPE = OP_Inplay_SPE
            OP_Inplay_ATK_change = 0
            OP_Inplay_DEF_change = 0
            OP_Inplay_SPE_change = 0
            
          elif OP_Amount >= 2 and OP_Inplay_pokemon == OP_Pokemon[4]:
            print("\nThe opponent sent out", OP_Pokemon[5])
            OP_Inplay_pokemon = OP_Pokemon6[0]
            OP_Inplay_lvl = OP_Pokemon6[1]
            OP_Inplay_Type[0] = OP_Pokemon6[2]
            OP_Inplay_Type[1] = OP_Pokemon6[3]
            OP_Inplay_HP = OP_Pokemon6_HP
            OP_Inplay_stats = OP_Pokemon6_base_stats
            OP_Inplay_moves = OP_Pokemon6_moves
            OP_Pokemon[4] = "i"
            OP_Inplay_ATK = math.floor(0.01 * (2 * OP_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5
            OP_Inplay_DEF =  math.floor(0.01 * (2 * OP_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5
            OP_Inplay_SPE = math.floor(0.01 * (2 * OP_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * OP_Inplay_lvl) + 5

            Post_OP_Inplay_ATK = OP_Inplay_ATK
            Post_OP_Inplay_DEF = OP_Inplay_DEF
            Post_OP_Inplay_SPE = OP_Inplay_SPE
            OP_Inplay_ATK_change = 0
            OP_Inplay_DEF_change = 0
            OP_Inplay_SPE_change = 0
            
          OP_Amount = OP_Amount - 1
          
        
        #switching when fainting
        if PL_Inplay_HP <=0:

          
          #setting the status of the pokemon to fainted
          if PL_Inplay_pokemon == PL_Pokemon[0]:
            Pokemon1[4] = "fainted"
            After_Health_list[0] = 0
          elif PL_Inplay_pokemon == PL_Pokemon[1]:
            Pokemon2[4] = "fainted"
            After_Health_list[1] = 0
          elif PL_Inplay_pokemon == PL_Pokemon[2]:
            Pokemon3[4] = "fainted"
            After_Health_list[2] = 0
          elif PL_Inplay_pokemon == PL_Pokemon[3]:
            Pokemon4[4] = "fainted"
            After_Health_list[3] = 0
          elif PL_Inplay_pokemon == PL_Pokemon[4]:
            Pokemon5[4] = "fainted"
            After_Health_list[4] = 0
          elif PL_Inplay_pokemon == PL_Pokemon[5]:
            Pokemon6[4] = "fainted"
            After_Health_list[5] = 0

          
          

          PL_Amount = PL_Amount - 1

          if PL_Amount != 0:

            #when a pokemon faints, re set the lists
            Revive_Shown = []
            Switch_Shown = []
            for i in range(len(PL_Pokemon)):
              if PL_Pokemon[i] != "i":
                    if (i == 0 and Pokemon1[4] == "alive") or \
                       (i == 1 and Pokemon2[4] == "alive") or \
                       (i == 2 and Pokemon3[4] == "alive") or \
                       (i == 3 and Pokemon4[4] == "alive") or \
                       (i == 4 and Pokemon5[4] == "alive") or \
                       (i == 5 and Pokemon6[4] == "alive"):
                        Switch_Shown.append(PL_Pokemon[i] + f"({i+1})")
                    else:
                        Revive_Shown.append(PL_Pokemon[i] + f"({i+1})")        
            
            print("Your Pokemon", PL_Inplay_pokemon,"has fainted")
            #makes it so the pokemon that fainted does not get xp
            xp_amount -= 0.5
            if PL_Inplay_pokemon == Pokemon1[0]:
              PL_In1 = "no"
            elif PL_Inplay_pokemon == Pokemon2[0]:
              PL_In2 = "no"
            elif PL_Inplay_pokemon == Pokemon3[0]:
              PL_In3 = "no"
            elif PL_Inplay_pokemon == Pokemon4[0]:
              PL_In4 = "no"
            elif PL_Inplay_pokemon == Pokemon5[0]:
              PL_In5 = "no"
            elif PL_Inplay_pokemon == Pokemon6[0]:
              PL_In6 = "no"
              
            #prompt the switched pokemon
            while True:
              print("\nWhat pokemon are you going switch to?", Switch_Shown)
              try:
                PL_F_switch = int(input("Type the number corresponding to the Pokemon in order (1, 2, 3, 4, 5, 6): "))
                if PL_F_switch not in [1, 2, 3, 4, 5, 6]:
                  print("\nInvalid number.")
                  continue
                if PL_F_switch == 1 and Pokemon1[4] == "fainted" or PL_F_switch == 2 and Pokemon2[4] == "fainted" or PL_F_switch == 3 and Pokemon3[4] == "fainted" or PL_F_switch == 4 and Pokemon4[4] == "fainted" or PL_F_switch == 5 and Pokemon5[4] == "fainted" or PL_F_switch == 6 and Pokemon6[4] == "fainted":
                  print("\nInvalid option, that Pokemon has either fainted, or does not exist")
                  continue
              except ValueError:
                print("\nInvalid input. Please enter a number.")
                continue
              break
          


              #If the player types in the corrosponding number
            if PL_F_switch == 1:
              print("You switched to", PL_Pokemon[0])

              #Setting the variable that dictates if the pokemon gets xp
              have_been = "no"
              if PL_In1 == "yes":
                have_been = "yes"
              if have_been == "no":
                PL_In1 = "yes"
                xp_amount += 0.5

              #setting in play stats
              PL_Inplay_pokemon = Pokemon1[0]
              PL_Inplay_lvl = Pokemon1[1]
              PL_Inplay_Type[0] = Pokemon1[2]
              PL_Inplay_Type[1] = Pokemon1[3]
              PL_Inplay_HP = After_Health_list[0]
              PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5

              Post_PL_Inplay_ATK = PL_Inplay_ATK
              Post_PL_Inplay_DEF = PL_Inplay_DEF
              Post_PL_Inplay_SPE = PL_Inplay_SPE
              PL_Inplay_ATK_change = 0
              PL_Inplay_DEF_change = 0
              PL_Inplay_SPE_change = 0
              
            elif PL_F_switch == 2:
              print("\nYou switched to", PL_Pokemon[1])
              
              have_been = "no"
              if PL_In2 == "yes":
                have_been = "yes"
              if have_been == "no":
                PL_In2 = "yes"
                xp_amount += 0.5
                
              PL_Inplay_pokemon = Pokemon2[0]
              PL_Inplay_lvl = Pokemon2[1]
              PL_Inplay_Type[0] = Pokemon2[2]
              PL_Inplay_Type[1] = Pokemon2[3]
              PL_Inplay_HP = After_Health_list[1]
              PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
  
              Post_PL_Inplay_ATK = PL_Inplay_ATK
              Post_PL_Inplay_DEF = PL_Inplay_DEF
              Post_PL_Inplay_SPE = PL_Inplay_SPE
              PL_Inplay_ATK_change = 0
              PL_Inplay_DEF_change = 0
              PL_Inplay_SPE_change = 0
              
            elif PL_F_switch == 3:
              print("\nYou switched to", PL_Pokemon[2])
              
              have_been = "no"
              if PL_In3 == "yes":
                have_been = "yes"
              if have_been == "no":
                PL_In3 = "yes"
                xp_amount += 0.5
                
              PL_Inplay_pokemon = Pokemon3[0]
              PL_Inplay_lvl = Pokemon3[1]
              PL_Inplay_Type[0] = Pokemon3[2]
              PL_Inplay_Type[1] = Pokemon3[3]
              PL_Inplay_HP = After_Health_list[2]

              PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5

              Post_PL_Inplay_ATK = PL_Inplay_ATK
              Post_PL_Inplay_DEF = PL_Inplay_DEF
              Post_PL_Inplay_SPE = PL_Inplay_SPE
              PL_Inplay_ATK_change = 0
              PL_Inplay_DEF_change = 0
              PL_Inplay_SPE_change = 0
            elif PL_F_switch == 4:
              print("\nYou switched to", PL_Pokemon[3])
              
              have_been = "no"
              if PL_In4 == "yes":
                have_been = "yes"
              if have_been == "no":
                PL_In4 = "yes"
                xp_amount += 0.5
                
              PL_Inplay_pokemon = Pokemon4[0]
              PL_Inplay_lvl = Pokemon4[1]
              PL_Inplay_Type[0] = Pokemon4[2]
              PL_Inplay_Type[1] = Pokemon4[3]
              PL_Inplay_HP = After_Health_list[3]

              PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5

              Post_PL_Inplay_ATK = PL_Inplay_ATK
              Post_PL_Inplay_DEF = PL_Inplay_DEF
              Post_PL_Inplay_SPE = PL_Inplay_SPE
              PL_Inplay_ATK_change = 0
              PL_Inplay_DEF_change = 0
              PL_Inplay_SPE_change = 0
            elif PL_F_switch == 5:
              print("\nYou switched to", PL_Pokemon[4])

              have_been = "no"
              if PL_In5 == "yes":
                have_been = "yes"
              if have_been == "no":
                PL_In5 = "yes"
                xp_amount += 0.5
                
              PL_Inplay_pokemon = Pokemon5[0]
              PL_Inplay_lvl = Pokemon5[1]
              PL_Inplay_Type[0] = Pokemon5[2]
              PL_Inplay_Type[1] = Pokemon5[3]
              PL_Inplay_HP = After_Health_list[4]

              PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
  
              Post_PL_Inplay_ATK = PL_Inplay_ATK
              Post_PL_Inplay_DEF = PL_Inplay_DEF
              Post_PL_Inplay_SPE = PL_Inplay_SPE
              PL_Inplay_ATK_change = 0
              PL_Inplay_DEF_change = 0
              PL_Inplay_SPE_change = 0
            elif PL_F_switch == 6:
              print("\nYou switched to", PL_Pokemon[5])

            
              have_been = "no"
              if PL_In6 == "yes":
                have_been = "yes"
              if have_been == "no":
                PL_In6 = "yes"
                xp_amount += 0.5
                
              PL_Inplay_pokemon = Pokemon6[0]
              PL_Inplay_lvl = Pokemon6[1]
              PL_Inplay_Type[0] = Pokemon6[2]
              PL_Inplay_Type[1] = Pokemon6[3]
              PL_Inplay_HP = After_Health_list[5]
              PL_Inplay_ATK = math.floor(0.01 * (2 * PL_Inplay_stats[1] + AIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_DEF =  math.floor(0.01 * (2 * PL_Inplay_stats[2] + DIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
              PL_Inplay_SPE = math.floor(0.01 * (2 * PL_Inplay_stats[3] + SIV + math.floor( 0.25 * EV)) * PL_Inplay_lvl) + 5
  
              Post_PL_Inplay_ATK = PL_Inplay_ATK
              Post_PL_Inplay_DEF = PL_Inplay_DEF
              Post_PL_Inplay_SPE = PL_Inplay_SPE
              PL_Inplay_ATK_change = 0
              PL_Inplay_DEF_change = 0
              PL_Inplay_SPE_change = 0
          
        #correcting health values
        if PL_Inplay_pokemon == PL_Pokemon[0]:
          After_Health_list[0] = PL_Inplay_HP
        elif PL_Inplay_pokemon == PL_Pokemon[1]:
          After_Health_list[1]= PL_Inplay_HP
        elif PL_Inplay_pokemon == PL_Pokemon[2]:
          After_Health_list[2] = PL_Inplay_HP
        elif PL_Inplay_pokemon == PL_Pokemon[3]:
          After_Health_list[3] = PL_Inplay_HP
        elif PL_Inplay_pokemon == PL_Pokemon[4]:
          After_Health_list[4] = PL_Inplay_HP
        elif PL_Inplay_pokemon == PL_Pokemon[5]:
          After_Health_list[5] = PL_Inplay_HP
      set_stat_change()
    
          
          
      if PL_Amount == 0:
        lose = input("\nDang! You lost. Would like to try the battle again or would you like to quit? (If you would like to try again, type 1, if you would like to quit, type 2): ")
        if lose == "2":
          print("\nThanks for playing!")
          quit()
        while lose not in ["1", "2"]:
          print("\nInvalid input")
          lose = input("Dang! You lost. Would like to try the battle again or would you like to quit? (If you would like to try again, type 1, if you would like to quit, type 2): ")
        Pokemon1[4] = "alive"

        #resets the status of pokemon
        if Pokemon2[0] != "i":
          Pokemon2[4] = "alive"

        if Pokemon3[0] != "i":
          Pokemon3[4] = "alive"

        if Pokemon4[0] != "i":
          Pokemon4[4] = "alive"

        if Pokemon5[0] != "i":
          Pokemon5[4] = "alive"

        if Pokemon6[0] != "i":
          Pokemon6[4] = "alive"

          PL_Inplay_ATK_change = 0
          PL_Inplay_DEF_change = 0
          PL_Inplay_SPE_change = 0
          OP_Inplay_ATK_change = 0
          OP_Inplay_DEF_change = 0
          OP_Inplay_SPE_change = 0
          set_stat_change()

        if lose == 2:
          print("\nThanks for playing!")
          exit()
      if OP_Amount == 0:
        lose = "0"
  if catch_con == "fail":      
    print("\nAll of the opponent's Pokemon have fainted. You won!")
      

#start of the game
input("Welcome to the world of Pokemon (enter)")
while True:
  starter_choice = input("I'm Professor Oak, Which starter would you like to pick? (Professor Oak) Chimchar (1), Rowlet (2), or Squirtle (3): ")
  if starter_choice not in ["1", "2", "3"]:
    print("Invalid option try again (enter)")
    continue
  else:
    break

#setting starter stats
if starter_choice == "1":
  Pokemon1 = [Chimchar["name"], 5, Chimchar["type1"], Chimchar["type2"], "alive", Chimchar["evolve"],Chimchar["evo_learnset"] , Chimchar["evolution"]]
  Pokemon1_moves = [move_data["Scratch"], move_data["Leer"], move_data["Nothing"], move_data["Nothing"]]
  Pokemon1_moves_dictionary = Chimchar_Learn_Set
elif starter_choice == "2":
  Pokemon1 = [Rowlet["name"], 5, Rowlet["type1"], Rowlet["type2"], "alive", Rowlet["evolve"],Rowlet["evo_learnset"] , Rowlet["evolution"]]
  Pokemon1_moves = [move_data["Tackle"], move_data["Growl"], move_data["Nothing"], move_data["Nothing"]]
  Pokemon1_moves_dictionary = Rowlet_Learn_Set
elif starter_choice == "3":
  Pokemon1 = [Squirtle["name"], 5, Squirtle["type1"], Squirtle["type2"], "alive", Squirtle["evolve"],Squirtle["evo_learnset"] , Squirtle["evolution"]]
  Pokemon1_moves = [move_data["Tackle"], move_data["Dragon Dance"], move_data["Nothing"], move_data["Nothing"]]
  Pokemon1_moves_dictionary = Squirtle_Learn_Set

#Setting xp values
Pokemon1_Xp = [0, Pokemon1[1]**3]
input("An excellent choice (Professor Oak) (enter)")
input("Here comes your friend Cole (Professor Oak) (enter)")
input("Hey Professor, I'd like to pick a Pokemon (Cole) (enter)")
input("Go ahead (Professor Oak) (enter)")

if starter_choice == "1":
  OP_Pokemon1 = [Rowlet["name"], 4, Rowlet["type1"], Rowlet["type2"], "alive", Rowlet["evolve"],Rowlet["evo_learnset"] , Rowlet["evolution"]]
  OP_Pokemon1_moves = [move_data["Tackle"], move_data["Growl"], move_data["Nothing"], move_data["Nothing"]]
  input("I choose Rowlet! (Cole) (enter)")
elif starter_choice == "2":
  OP_Pokemon1 = [Squirtle["name"], 4, Squirtle["type1"], Squirtle["type2"], "alive", Squirtle["evolve"],Squirtle["evo_learnset"] , Squirtle["evolution"]]
  OP_Pokemon1_moves = [move_data["Tackle"], move_data["Dragon Dance"], move_data["Nothing"], move_data["Nothing"]]
  input("I choose Squirtle! (Cole) (enter)")
elif starter_choice == "3":
  OP_Pokemon1 = [Chimchar["name"], 4, Chimchar["type1"], Chimchar["type2"], "alive", Chimchar["evolve"],Chimchar["evo_learnset"] , Chimchar["evolution"]]
  OP_Pokemon1_moves = [move_data["Scratch"], move_data["Leer"], move_data["Nothing"], move_data["Nothing"]]
  input("I choose Chimchar! (Cole) (enter)")
input("Let's Battle! (Cole)")


OP_name = "Cole"
Battle("trainer")
items.insert(0, "pokeball")


#making all pokemon alive again 
Pokemon1[4] = "alive"
if Pokemon2[0] != "i":
  Pokemon2[4] = "alive"
if Pokemon3[0] != "i":
  Pokemon3[4] = "alive"
if Pokemon4[0] != "i":
  Pokemon4[4] = "alive"
if Pokemon5[0] != "i":
  Pokemon5[4] = "alive"
if Pokemon6[0] != "i":
  Pokemon6[4] = "alive"
  
input("Aww close battle! (Cole) (enter)")
input("Anyway, we should head off on our expedition, see you around! (Cole) (enter)")
input("Before you go, take some potions (Professor Oak)")
input("You head off into a nearby forest (enter)")
input("You go into some tall grass and a rattata pops out! (enter)")

#adding potions
items.append("potion")
items.append("potion")
items.append("potion")
OP_Pokemon1 = [Rattata["name"], 6, Rattata["type1"], Rattata["type2"], "alive", Rattata["evolve"],Rattata["evo_learnset"] , Rattata["evolution"]]
OP_Pokemon1_moves = [move_data["Tackle"], move_data["Leer"], move_data["Nothing"], move_data["Nothing"]]
OP_Pokemon1_moves_dictionary = Rattata_Learn_Set
Battle("wild")

Pokemon1[4] = "alive"
if Pokemon2[0] != "i":
  Pokemon2[4] = "alive"
if Pokemon3[0] != "i":
  Pokemon3[4] = "alive"
if Pokemon4[0] != "i":
  Pokemon4[4] = "alive"
if Pokemon5[0] != "i":
  Pokemon5[4] = "alive"
if Pokemon6[0] != "i":
  Pokemon6[4] = "alive"

#checking if new pokemon was caught to set xP
if Pokemon1[0] == "Rattata":
  Pokemon1_Xp = [0, Pokemon1[1]**3]
elif Pokemon2[0] == "Rattata":
  Pokemon2_Xp = [0, Pokemon2[1]**3]
elif Pokemon3[0] == "Rattata":
  Pokemon3_Xp = [0, Pokemon3[1]**3]
elif Pokemon4[0] == "Rattata":
  Pokemon4_Xp = [0, Pokemon4[1]**3]
elif Pokemon5[0] == "Rattata":
  Pokemon5_Xp = [0, Pokemon5[1]**3]
elif Pokemon6[0] == "Rattata":
  Pokemon6_Xp = [0, Pokemon6[1]**3]
input("You are walking around a forest and find a Rookidee! (enter)")
OP_Pokemon1 = [Rookidee["name"], 7, Rookidee["type1"], Rookidee["type2"], "alive", Rookidee["evolve"],Rookidee["evo_learnset"] , Rookidee["evolution"]]
OP_Pokemon1_moves = [move_data["Peck"], move_data["Leer"], move_data["Nothing"], move_data["Nothing"]]
OP_Pokemon1_moves_dictionary = Rookidee_Learn_Set
Battle("wild")

Pokemon1[4] = "alive"
if Pokemon2[0] != "i":
  Pokemon2[4] = "alive"
if Pokemon3[0] != "i":
  Pokemon3[4] = "alive"
if Pokemon4[0] != "i":
  Pokemon4[4] = "alive"
if Pokemon5[0] != "i":
  Pokemon5[4] = "alive"
if Pokemon6[0] != "i":
  Pokemon6[4] = "alive"
  
if Pokemon1[0] == "Rookidee":
  Pokemon1_Xp = [0, Pokemon1[1]**3]
elif Pokemon2[0] == "Rookidee":
  Pokemon2_Xp = [0, Pokemon2[1]**3]
elif Pokemon3[0] == "Rookidee":
  Pokemon3_Xp = [0, Pokemon3[1]**3]
elif Pokemon4[0] == "Rookidee":
  Pokemon4_Xp = [0, Pokemon4[1]**3]
elif Pokemon5[0] == "Rookidee":
  Pokemon5_Xp = [0, Pokemon5[1]**3]
elif Pokemon6[0] == "Rookidee":
  Pokemon6_Xp = [0, Pokemon6[1]**3]

while True:
  event_choice = input("You find a rock next to a tree, do you look under the rock (1), or climb the tree (2)?: ")
  if event_choice not in ["1", "2"]:
    print("Invalid option try again")
    continue
  else:
    break
if event_choice == "1":
  input("You looked under the rock and found a Wurmple! (enter)")
  OP_Pokemon1 = [Wurmple["name"], 6, Wurmple["type1"], Wurmple["type2"], "alive", Wurmple["evolve"], Wurmple["evo_learnset"] , Wurmple["evolution"]]
  OP_Pokemon1_moves = [move_data["Tackle"], move_data["String Shot"], move_data["Poison Sting"], move_data["Nothing"]]
  OP_Pokemon1_moves_dictionary = Wurmple_Learn_Set
  Battle("wild")
elif event_choice == "2":
  input("You Climbed the tree and found a Blip Bug! (enter)")
  if "potion" in items:
    input("You also fell out of the tree and lost a Potion! (enter)")
    items.remove("potion")
  
  OP_Pokemon1 = [Blipbug["name"], 6, Blipbug["type1"], Blipbug["type2"], "alive", Blipbug["evolve"], Blipbug["evo_learnset"] , Blipbug["evolution"]]
  OP_Pokemon1_moves = [move_data["Infestation"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
  OP_Pokemon1_moves_dictionary = Blipbug_Learn_Set
  Battle("wild")

Pokemon1[4] = "alive"
if Pokemon2[0] != "i":
  Pokemon2[4] = "alive"
if Pokemon3[0] != "i":
  Pokemon3[4] = "alive"
if Pokemon4[0] != "i":
  Pokemon4[4] = "alive"
if Pokemon5[0] != "i":
  Pokemon5[4] = "alive"
if Pokemon6[0] != "i":
  Pokemon6[4] = "alive"
  
if Pokemon1[0] == "Wurmple" or Pokemon1[0] == "Blipbug":
  Pokemon1_Xp = [0, Pokemon1[1]**3]
elif Pokemon2[0] == "Wurmple" or Pokemon2[0] == "Blipbug":
  Pokemon2_Xp = [0, Pokemon2[1]**3]
elif Pokemon3[0] == "Wurmple" or Pokemon3[0] == "Blipbug":
  Pokemon3_Xp = [0, Pokemon3[1]**3]
elif Pokemon4[0] == "Wurmple" or Pokemon4[0] == "Blipbug":
  Pokemon4_Xp = [0, Pokemon4[1]**3]
elif Pokemon5[0] == "Wurmple" or Pokemon5[0] == "Blipbug":
  Pokemon5_Xp = [0, Pokemon5[1]**3]
elif Pokemon6[0] == "Wurmple" or Pokemon6[0] == "Blipbug":
  Pokemon6_Xp = [0, Pokemon6[1]**3]

input("Next you are walking around and find a wild Shroomish! (enter)")
OP_Pokemon1 = [Shroomish["name"], 10, Shroomish["type1"], Shroomish["type2"], "alive", Shroomish["evolve"], Shroomish["evo_learnset"] , Shroomish["evolution"]]
OP_Pokemon1_moves = [move_data["Tackle"], move_data["Nothing"], move_data["Nothing"], move_data["Nothing"]]
OP_Pokemon1_moves_dictionary = Shroomish_Learn_Set
Battle("wild")

Pokemon1[4] = "alive"
if Pokemon2[0] != "i":
  Pokemon2[4] = "alive"
if Pokemon3[0] != "i":
  Pokemon3[4] = "alive"
if Pokemon4[0] != "i":
  Pokemon4[4] = "alive"
if Pokemon5[0] != "i":
  Pokemon5[4] = "alive"
if Pokemon6[0] != "i":
  Pokemon6[4] = "alive"
  
if Pokemon1[0] == "Shroomish":
  Pokemon1_Xp = [0, Pokemon1[1]**3]
elif Pokemon2[0] == "Shroomish":
  Pokemon2_Xp = [0, Pokemon2[1]**3]
elif Pokemon3[0] == "Shroomish":
  Pokemon3_Xp = [0, Pokemon3[1]**3]
elif Pokemon4[0] == "Shroomish":
  Pokemon4_Xp = [0, Pokemon4[1]**3]
elif Pokemon5[0] == "Shroomish":
  Pokemon5_Xp = [0, Pokemon5[1]**3]
elif Pokemon6[0] == "Shroomish":
  Pokemon6_Xp = [0, Pokemon6[1]**3]
  
input("You make it out of the forest and into the nearby town. At the town there is a gym, so you decide to challenge it (enter)")
input("The gym leader is a bug trainer named Viola (enter)")
input("Hey, are you a challenger? Come on, show me your Pokémon! I'll show you mine! (enter)")

OP_Pokemon1 = [Surskit["name"], 9, Surskit["type1"], Surskit["type2"], "alive", Surskit["evolve"], Surskit["evo_learnset"] , Surskit["evolution"]]
OP_Pokemon1_moves = [move_data["Bubble"], move_data["Quick Attack"], move_data["Infestation"], move_data["Nothing"]]
OP_Pokemon2 = [Vivillon["name"], 9, Vivillon["type1"], Vivillon["type2"], "alive", Vivillon["evolve"], Vivillon["evo_learnset"] , Vivillon["evolution"]]
OP_Pokemon2_moves = [move_data["Gust"], move_data["Psybeam"], move_data["Infestation"], move_data["Nothing"]]
OP_name = "Viola"
Battle("trainer")

Pokemon1[4] = "alive"
if Pokemon2[0] != "i":
  Pokemon2[4] = "alive"
if Pokemon3[0] != "i":
  Pokemon3[4] = "alive"
if Pokemon4[0] != "i":
  Pokemon4[4] = "alive"
if Pokemon5[0] != "i":
  Pokemon5[4] = "alive"
if Pokemon6[0] != "i":
  Pokemon6[4] = "alive"

print("Congratulations! You beat my game! It is not very long and I could have added more but, I felt this was a fine enough place to end it. Anthing I add for next is more repitive stuff not difficult stuff")