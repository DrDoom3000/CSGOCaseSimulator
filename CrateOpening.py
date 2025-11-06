#To Do:
#Add Fracture Case
#Add Chroma 3 Case
#Add Gamma 2 Case
#Add Operation Wildfire Case
#Rolling row (+animation?)
#Add GUI
import random
import time
import threading

win = ""
case = ""
pattern = 0
condition = ""
roll_possible = True
lock = threading.Lock()
rolled = False

probabilities = [4/5, 1/6, 1/31, 1/156, 1/385]
STWeights = [1/10, 9/10]
groups = ['Mil-Spec', 'Restricted', 'Classified', 'Covert', 'Gold']
recoil_ms = ['Glock-18 | Winterized', 'UMP-45 | Roadblock', 'Negev | Drop Me', 'MAC-10 | Monkeyflage', 'M4A4 | Poly Mag', 'Galil AR | Destroyer', 'FAMAS | Meow-36']
recoil_re = ['Dual Berettas | Flora Carnivora', 'P90 | Vent Rush', 'SG 553 | Dragon Tech', 'M249 | Downtown', 'R8 Revolver | Crazy 8']
recoil_cl = ['Sawed-Off | Kiss&Love', 'P250 | Visions', 'AK-47 | Ice Coaled']
recoil_cv = ['AWP | Crhomatic Aberration', 'USP-S | Printstream']
recoil_gold = ['Broken Fang Gloves | Jade', 'Broken Fang Gloves | Needle Point', 'Broken Fang Gloves | Unhinged', 'Broken Fang Gloves | Yellow-banded', 'Driver Gloves | Black Tie', 'Driver Gloves | Queen Jaguar', 'Driver Gloves | Rezan the Red', 'Driver Gloves | Snow Leopard', 'Hand Wraps | CAUTION!', 'Hand Wraps | Constrictor', 'Hand Wraps | Desert Shamagh', 'Hand Wraps | Giraffe', 'Moto Gloves | 3rd Commando Company', 'Moto Gloves | Blood Pressure', 'Moto Gloves | Finish Line', 'Moto Gloves | Smoke Out', 'Specialist Gloves | Field Agent', 'Specialist Gloves | Lt. Commander', 'Specialist Gloves | Marble Fade', 'Specialist Gloves | Tiger Strike', 'Sport Gloves | Big Game', 'Sport Gloves | Nocts', 'Sport Gloves | Scarlet Shamagh', 'Sport Gloves | Slingshot']
hydra_ms = ['UMP-45 | Metal Flowers', 'Tec-9 | Cut Out', 'MAG-7 | Hard Water', 'MAC-10 | Aloha', 'M4A1-S | Briefing', 'FAMAS | Macabre', 'USP-S | Blueprint']
hydra_re = ['P2000 | Woodsman', 'P250 | Red Rock', 'P90 | Death Grip', "SSG 08 | Death's Head", 'AK-47 | Orbit Mk01']
hydra_cl = ['Dual Berettas | Cobra Strike', 'Galil AR | Sugar Rush', 'M4A4 | Hellfire']
hydra_cv = ['AWP | OniTaiji', 'FiveSeveN | Hyper Beast']
hydra_gold = ['Bloodhound Gloves | Bronzed', 'Bloodhound Gloves | Charred', 'Bloodhound Gloves | Guerilla', 'Bloodhound Gloves | Snakebite', 'Driver Gloves | Convoy', 'Driver Gloves | Crimson Wave', 'Driver Gloves | Diamondback', 'Driver Gloves | Lunar Wave', 'Hand Wraps | Badlands', 'Hand Wraps | Leather', 'Hand Wraps | Slaughter', 'Hand Wraps | Spruce DDPAT', 'Moto Gloves | Boom!', 'Moto Gloves | Cool Mint', 'Moto Gloves | Eclipse', 'Moto Gloves | Spearmint', 'Specialist Gloves | Crimson Kimono', 'Specialist Gloves | Emerald Web', 'Specialist Gloves | Forest DDPAT', 'Specialist Gloves | Foundation']
bravo_ms = ['Nova | Tempest', 'Dual Berettas | Black Limba', 'UMP-45 | Bone Pile', 'SG 553 | Wave Spray', 'Galil AR | Shattered', 'G3SG1 | Demeter']
bravo_re = ['M4A1-S | Bright Water', 'M4A4 | Zirka', 'MAC-10 | Graven', 'USP-S | Overgrowth']
bravo_cl = ['P90 | Emerald Dragon', 'P2000 | Ocean Foam', 'AWP | Graphite']
bravo_cv = ['Desert Eagle | Golden Koi', 'AK-47 | Fire Serpent']
bravo_gold = ['Bayonet | Vanilla', 'Bayonet | Blue Steel', 'Bayonet | Boreal Forest', 'Bayonet | Case Hardened', 'Bayonet | Crimson Web', 'Bayonet | Fade', 'Bayonet | Forest DDPAT', 'Bayonet | Night', 'Bayonet | Safari Mesh', 'Bayonet | Scorched', 'Bayonet | Slaughter', 'Bayonet | Stained', 'Bayonet | Urban Masked', 'Flip Knife | Vanilla', 'Flip Knife | Blue Steel', 'Flip Knife | Boreal Forest', 'Flip Knife | Case Hardened', 'Flip Knife | Crimson Web', 'Flip Knife | Fade', 'Flip Knife | Forest DDPAT', 'Flip Knife | Night', 'Flip Knife | Safari Mesh', 'Flip Knife | Scorched', 'Flip Knife | Slaughter', 'Flip Knife | Stained', 'Flip Knife | Urban Masked', 'Gut Knife | Vanilla', 'Gut Knife | Blue Steel', 'Gut Knife | Boreal Forest', 'Gut Knife | Case Hardened', 'Gut Knife | Crimson Web', 'Gut Knife | Fade', 'Gut Knife | Forest DDPAT', 'Gut Knife | Night', 'Gut Knife | Safari Mesh', 'Gut Knife | Scorched', 'Gut Knife | Slaughter', 'Gut Knife | Stained', 'Gut Knife | Urban Masked', 'Karambit | Vanilla', 'Karambit | Blue Steel', 'Karambit | Boreal Forest', 'Karambit | Case Hardened', 'Karambit | Crimson Web', 'Karambit | Fade', 'Karambit | Forest DDPAT', 'Karambit | Night', 'Karambit | Safari Mesh', 'Karambit | Scorched', 'Karambit | Slaughter', 'Karambit | Stained', 'Karambit | Urban Masked', 'M9 Bayonet | Vanilla', 'M9 Bayonet | Blue Steel', 'M9 Bayonet | Boreal Forest', 'M9 Bayonet | Case Hardened', 'M9 Bayonet | Crimson Web', 'M9 Bayonet | Fade', 'M9 Bayonet | Forest DDPAT', 'M9 Bayonet | Night', 'M9 Bayonet | Safari Mesh', 'M9 Bayonet | Scorched', 'M9 Bayonet | Slaughter', 'M9 Bayonet | Stained', 'M9 Bayonet | Urban Masked']
dreamsan_ms = ['Sawed Off | Spirit Board', 'SCAR-20 | Poultrygeist', 'P2000 | Lifted Spirits', 'MP5-SD | Necro Jr.', 'MAG-7 | Foresight', 'MAC-10 | Ensnared', 'Five-SeveN | Scrawl']
dreamsan_re = ['USP-S | Ticket to Hell', 'XM1014 | Zombie Offensive', 'M4A1-S | Night Terror', 'G3SG1 | Dream Glade', 'PP-Bizon | Space Cat']
dreamsan_cl = ['MP7 | Abyssal Apparition', 'FAMAS | Rapid Eye Movement', 'Dual Berettas | Melondrama']
dreamsan_cv = ['MP9 | Starlight Protector', 'AK-47 | Nightwish']
dreamsan_gold = ['Falchion Knife | Autotronic', 'Falchion Knife | Black Laminate', 'Falchion Knife | Bright Water', 'Falchion Knife | Freehand', 'Falchion Knife | Gamma Doppler', 'Falchion Knife | Lore']
kilowatt_ms = ['Dual Berettas | Hideout', 'MAC-10 | Light Box', 'Nova | Dark Sigil', 'SSG 08 | Dezastre', 'Tec-9 | Slag', 'UMP-45 | Motorized', 'XM1014 | Irezumi']
kilowatt_re = ['Glock-18 | Block-18', 'M4A4 | Etch Lord', 'Five-SeveN | Hybrid', 'MP7 | Just Smile', 'Sawed Off | Analog Input']
kilowatt_cl = ['M4A1-S | Black Lotus', 'Zeus x27 | Olympus', 'USP-S | Jawbreaker']
kilowatt_cv = ['AWP | Chrome Cannon', 'AK-47 | Inheritance']
kilowatt_gold = ['Kukri Knife | Vanilla', 'Kukri Knife | Blue Steel', 'Kukri Knife | Boreal Forest', 'Kukri Knife | Case Hardened', 'Kukri Knife | Crimson Web', 'Kukri Knife | Fade', 'Kukri Knife | Forest DDPAT', 'Kukri Knife | Night', 'Kukri Knife | Safari Mesh', 'Kukri Knife | Scorched', 'Kukri Knife | Slaughter', 'Kukri Knife | Stained', 'Kukri Knife | Urban Masked']
prisma2_ms = ['AUG | Tom Cat', 'AWP | Capillary', 'CZ75-Auto | Distressed', 'Desert eagle | Blue Ply', 'MP5-SD | Desert Strike', 'Negev | Prototype', 'R8 Revolver | Bone Forged']
prisma2_re = ['P2000 | Acid Etched', 'Sawed Off | Apocalypto', 'SCAR-20 | Enforcer', 'SG 553 | Darkwing', 'SSG 08 | Fever Dream']
prisma2_cl = ['AK-47 | Phantom Disrupter', 'MAC-10 | Disco Tech', 'MAG-7 | Justice']
prisma2_cv = ['M4A1-S | Player Two', 'Glock-18 | Bullet Queen']
prisma2_gold = ['Talon Knife | Damascus Steel', 'Talon Knife | Marble Fade', 'Talon Knife | Rust Coat', 'Talon Knife | Tiger Tooth', 'Stiletto Knife | Tiger Tooth', 'Talon Knife | Ultraviolet', 'Talon Knife | Doppler', 'Stiletto Knife | Ultraviolet', 'Stiletto Knife | Marble Fade', 'Stiletto Knife | Damascus Steel', 'Navaja Knife | Marble Fade', 'Ursus Knife | Marble Fade', 'Ursus Knife | Doppler', 'Stiletto Knife | Doppler', 'Navaja Knife | Doppler', 'Ursus Knife | Ultraviolet', 'Navaja Knife | Damascus Steel', 'Navaja Knife | Ultraviolet', 'Navaja Knife | Tiger Tooth', 'Navaja Knife | Rust Coat', 'Stiletto Knife | Rust Coat', 'Ursus Knife | Rust Coat', 'Ursus Knife | Damascus Steel', 'Ursus Knife | Doppler Sapphire', 'Ursus Knife | Doppler Ruby', 'Ursus Knife | Doppler Phase 4', 'Ursus Knife | Doppler Phase 3', 'Ursus Knife | Doppler Phase 2', 'Ursus Knife | Doppler Phase 1', 'Talon Knife | Doppler Sapphire', 'Talon Knife | Doppler Ruby', 'Talon Knife | Doppler Phase 4', 'Talon Knife | Doppler Phase 3', 'Talon Knife | Doppler Phase 2', 'Talon Knife | Doppler Phase 1', 'Talon Knife | Doppler Black Pearl', 'Stiletto Knife | Doppler Sapphire', 'Stiletto Knife | Doppler Ruby', 'Stiletto Knife | Doppler Phase 4', 'Stiletto Knife | Doppler Phase 3', 'Stiletto Knife | Doppler Phase 2', 'Stiletto Knife | Doppler Phase 1', 'Stiletto Knife | Doppler Black Pearl', 'Navaja Knife | Doppler Sapphire', 'Navaja Knife | Doppler Ruby', 'Navaja Knife | Doppler Phase 4', 'Navaja Knife | Doppler Phase 3']
csgowc_ms = ['MP7 | Skulls', 'SG 553 | Ultraviolet', 'AUG | Wings']
csgowc_re = ['M4A1-S | Dark Water', 'USP-S | Dark Water', 'Glock-18 | Dragon Tattoo']
csgowc_cl = ['Desert Eagle | Hypnotic', 'AK-47 | Case Hardened']
csgowc_cv = ['AWP | Lightning Strike']
csgowc_gold = ['Bayonet | Vanilla', 'Bayonet | Blue Steel', 'Bayonet | Boreal Forest', 'Bayonet | Case Hardened', 'Bayonet | Crimson Web', 'Bayonet | Fade', 'Bayonet | Forest DDPAT', 'Bayonet | Night', 'Bayonet | Safari Mesh', 'Bayonet | Scorched', 'Bayonet | Slaughter', 'Bayonet | Stained', 'Bayonet | Urban Masked', 'Flip Knife | Vanilla', 'Flip Knife | Blue Steel', 'Flip Knife | Boreal Forest', 'Flip Knife | Case Hardened', 'Flip Knife | Crimson Web', 'Flip Knife | Fade', 'Flip Knife | Forest DDPAT', 'Flip Knife | Night', 'Flip Knife | Safari Mesh', 'Flip Knife | Scorched', 'Flip Knife | Slaughter', 'Flip Knife | Stained', 'Flip Knife | Urban Masked', 'Gut Knife | Vanilla', 'Gut Knife | Blue Steel', 'Gut Knife | Boreal Forest', 'Gut Knife | Case Hardened', 'Gut Knife | Crimson Web', 'Gut Knife | Fade', 'Gut Knife | Forest DDPAT', 'Gut Knife | Night', 'Gut Knife | Safari Mesh', 'Gut Knife | Scorched', 'Gut Knife | Slaughter', 'Gut Knife | Stained', 'Gut Knife | Urban Masked', 'Karambit | Vanilla', 'Karambit | Blue Steel', 'Karambit | Boreal Forest', 'Karambit | Case Hardened', 'Karambit | Crimson Web', 'Karambit | Fade', 'Karambit | Forest DDPAT', 'Karambit | Night', 'Karambit | Safari Mesh', 'Karambit | Scorched', 'Karambit | Slaughter', 'Karambit | Stained', 'Karambit | Urban Masked', 'M9 Bayonet | Vanilla', 'M9 Bayonet | Blue Steel', 'M9 Bayonet | Boreal Forest', 'M9 Bayonet | Case Hardened', 'M9 Bayonet | Crimson Web', 'M9 Bayonet | Fade', 'M9 Bayonet | Forest DDPAT', 'M9 Bayonet | Night', 'M9 Bayonet | Safari Mesh', 'M9 Bayonet | Scorched', 'M9 Bayonet | Slaughter', 'M9 Bayonet | Stained', 'M9 Bayonet | Urban Masked']
csgowc2_ms = ['Tec-9 | Blue Titanium', 'M4A1-S | Blood Tiger', 'FAMAS | Hexane', 'P250 | Hive', 'SCAR-20 | Crimson Web']
csgowc2_re = ['Five-SeveN | Case Hardened', 'MP9 | Hypnotic', 'Nova | Graphite', 'Dual Berettas | Hemoglobin']
csgowc2_cl = ['P90 | Cold Blooded', 'USP-S | Serum']
csgowc2_cv = ['SSG 08 | Blood in the Water']
csgowc2_gold = ['Bayonet | Vanilla', 'Bayonet | Blue Steel', 'Bayonet | Boreal Forest', 'Bayonet | Case Hardened', 'Bayonet | Crimson Web', 'Bayonet | Fade', 'Bayonet | Forest DDPAT', 'Bayonet | Night', 'Bayonet | Safari Mesh', 'Bayonet | Scorched', 'Bayonet | Slaughter', 'Bayonet | Stained', 'Bayonet | Urban Masked', 'Flip Knife | Vanilla', 'Flip Knife | Blue Steel', 'Flip Knife | Boreal Forest', 'Flip Knife | Case Hardened', 'Flip Knife | Crimson Web', 'Flip Knife | Fade', 'Flip Knife | Forest DDPAT', 'Flip Knife | Night', 'Flip Knife | Safari Mesh', 'Flip Knife | Scorched', 'Flip Knife | Slaughter', 'Flip Knife | Stained', 'Flip Knife | Urban Masked', 'Gut Knife | Vanilla', 'Gut Knife | Blue Steel', 'Gut Knife | Boreal Forest', 'Gut Knife | Case Hardened', 'Gut Knife | Crimson Web', 'Gut Knife | Fade', 'Gut Knife | Forest DDPAT', 'Gut Knife | Night', 'Gut Knife | Safari Mesh', 'Gut Knife | Scorched', 'Gut Knife | Slaughter', 'Gut Knife | Stained', 'Gut Knife | Urban Masked', 'Karambit | Vanilla', 'Karambit | Blue Steel', 'Karambit | Boreal Forest', 'Karambit | Case Hardened', 'Karambit | Crimson Web', 'Karambit | Fade', 'Karambit | Forest DDPAT', 'Karambit | Night', 'Karambit | Safari Mesh', 'Karambit | Scorched', 'Karambit | Slaughter', 'Karambit | Stained', 'Karambit | Urban Masked', 'M9 Bayonet | Vanilla', 'M9 Bayonet | Blue Steel', 'M9 Bayonet | Boreal Forest', 'M9 Bayonet | Case Hardened', 'M9 Bayonet | Crimson Web', 'M9 Bayonet | Fade', 'M9 Bayonet | Forest DDPAT', 'M9 Bayonet | Night', 'M9 Bayonet | Safari Mesh', 'M9 Bayonet | Scorched', 'M9 Bayonet | Slaughter', 'M9 Bayonet | Stained', 'M9 Bayonet | Urban Masked']
csgowc3_ms = ['Glock-18 | Blue Fissure', 'USP-S | Stainless', 'Dual Berettas | Panther', 'P2000 | Red FragCam', 'CZ75-Auto | Crimson Web']
csgowc3_re = ['Five-SeveN | Copper Galaxy', 'Desert Eagle | Heirloom', 'Tec-9 | Titanium Bit', 'CZ75-Auto | Tread Plate']
csgowc3_cl = ['P250 | Undertow', 'CZ75-Auto | The Fuschia is Now']
csgowc3_cv = ['CZ75-Auto | Victoria']
csgowc3_gold = ['Bayonet | Vanilla', 'Bayonet | Blue Steel', 'Bayonet | Boreal Forest', 'Bayonet | Case Hardened', 'Bayonet | Crimson Web', 'Bayonet | Fade', 'Bayonet | Forest DDPAT', 'Bayonet | Night', 'Bayonet | Safari Mesh', 'Bayonet | Scorched', 'Bayonet | Slaughter', 'Bayonet | Stained', 'Bayonet | Urban Masked', 'Flip Knife | Vanilla', 'Flip Knife | Blue Steel', 'Flip Knife | Boreal Forest', 'Flip Knife | Case Hardened', 'Flip Knife | Crimson Web', 'Flip Knife | Fade', 'Flip Knife | Forest DDPAT', 'Flip Knife | Night', 'Flip Knife | Safari Mesh', 'Flip Knife | Scorched', 'Flip Knife | Slaughter', 'Flip Knife | Stained', 'Flip Knife | Urban Masked', 'Gut Knife | Vanilla', 'Gut Knife | Blue Steel', 'Gut Knife | Boreal Forest', 'Gut Knife | Case Hardened', 'Gut Knife | Crimson Web', 'Gut Knife | Fade', 'Gut Knife | Forest DDPAT', 'Gut Knife | Night', 'Gut Knife | Safari Mesh', 'Gut Knife | Scorched', 'Gut Knife | Slaughter', 'Gut Knife | Stained', 'Gut Knife | Urban Masked', 'Karambit | Vanilla', 'Karambit | Blue Steel', 'Karambit | Boreal Forest', 'Karambit | Case Hardened', 'Karambit | Crimson Web', 'Karambit | Fade', 'Karambit | Forest DDPAT', 'Karambit | Night', 'Karambit | Safari Mesh', 'Karambit | Scorched', 'Karambit | Slaughter', 'Karambit | Stained', 'Karambit | Urban Masked', 'M9 Bayonet | Vanilla', 'M9 Bayonet | Blue Steel', 'M9 Bayonet | Boreal Forest', 'M9 Bayonet | Case Hardened', 'M9 Bayonet | Crimson Web', 'M9 Bayonet | Fade', 'M9 Bayonet | Forest DDPAT', 'M9 Bayonet | Night', 'M9 Bayonet | Safari Mesh', 'M9 Bayonet | Scorched', 'M9 Bayonet | Slaughter', 'M9 Bayonet | Stained', 'M9 Bayonet | Urban Masked']
clutch_ms = ['XM1014 | Oxide Blaze', 'SG 553 | Aloha', 'R8 Revolver | Grip', 'PP-Bizon | Night Riot', 'P2000 | Urban Hazard', 'MP9 | Black Sand', 'Five-SeveN | Flame Test']
clutch_re = ['UMP-45 | Arctic Wolf', 'Nova | Wild Six', 'Negev | Lionfish', 'MAG-7 | SWAG-7', 'Glock-18 | Moonrise']
clutch_cl = ['USP-S | Cortex', 'AUG | Stymphalian', 'AWP | Mortis']
clutch_cv = ['MP7 | Bloodsport', 'M4A4 | Neo-Noir']
clutch_gold = ['Driver Gloves | Imperial Plaid', 'Driver Gloves | King Snake', 'Driver Gloves | Overtake', 'Driver Gloves | Racing Green', 'Hand Wraps | Arboreal', 'Hand Wraps | Cobalt Skulls', 'Hand Wraps | Duct Tape', 'Hand Wraps | Overprint', 'Hydra Gloves | Case Hardened', 'Hydra Gloves | Emerald', 'Hydra Gloves | Mangrove', 'Hydra Gloves | Rattler', 'Moto Gloves | Polygon', 'Moto Gloves | POW!', 'Moto Gloves | Transport', 'Moto Gloves | Turtle', 'Specialist Gloves | Buckshot', 'Specialist Gloves | Crimson Web', 'Specialist Gloves | Fade', 'Specialist Gloves | Mogul', 'Sport Gloves | Amphibious', 'Sport Gloves | Bronze Morph', 'Sport Gloves | Omega', 'Sport Gloves | Vice']
opbf_ms = ['CZ75-Auto | Vendetta', 'P90 | Cocoa Rampage', 'G3SG1 | Digital Mesh', 'Galil AR | Vandal', 'P250 | Contaminant', 'M249 | Deep Relief', 'MP5-SD | Condition Zero']
opbf_re = ['Nova | Clear Polymer', 'AWP | Exoskeleton', 'Dual Berettas | Dezastre', 'SSG 08 | Parallax', 'UMP-45 | Gold Bismuth']
opbf_cl = ['Five-SeveN | Fairy Tale', 'USP-S | Monster Mashup', 'M4A4 | Cyber Security']
opbf_cv = ['Glock-18 | Neo-Noir', 'M4A1-S | Prinstream']
opbf_gold = ['Broken Fang Gloves | Jade', 'Broken Fang Gloves | Needle Point', 'Broken Fang Gloves | Unhinged', 'Broken Fang Gloves | Yellow-banded', 'Driver Gloves | Black Tie', 'Driver Gloves | Queen Jaguar', 'Driver Gloves | Rezan the Red', 'Driver Gloves | Snow Leopard', 'Hand Wraps | CAUTION!', 'Hand Wraps | Constrictor', 'Hand Wraps | Desert Shamagh', 'Hand Wraps | Giraffe', 'Moto Gloves | 3rd Commando Company', 'Moto Gloves | Blood Pressure', 'Moto Gloves | Finish Line', 'Moto Gloves | Smoke Out', 'Specialist Gloves | Field Agent', 'Specialist Gloves | Lt. Commander', 'Specialist Gloves | Marble Fade', 'Specialist Gloves | Tiger Strike', 'Sport Gloves | Big Game', 'Sport Gloves | Nocts', 'Sport Gloves | Scarlet Shamagh', 'Sport Gloves | Slingshot']
es13_ms = ['M4A4 | Faded Zebra', 'MAG-7 | Memento', 'FAMAS | Doomkitty']
es13_re = ['Galil AR | Orange DDPAT', 'Sawed Off | Orange DDPAT', 'P250 | Splash']
es13_cl = ['AK-47 | Red Laminate', 'AWP | BOOM']
es13_cv = ['P90 | Death by Kitty']
es13_gold = ['Bayonet | Vanilla', 'Bayonet | Blue Steel', 'Bayonet | Boreal Forest', 'Bayonet | Case Hardened', 'Bayonet | Crimson Web', 'Bayonet | Fade', 'Bayonet | Forest DDPAT', 'Bayonet | Night', 'Bayonet | Safari Mesh', 'Bayonet | Scorched', 'Bayonet | Slaughter', 'Bayonet | Stained', 'Bayonet | Urban Masked', 'Flip Knife | Vanilla', 'Flip Knife | Blue Steel', 'Flip Knife | Boreal Forest', 'Flip Knife | Case Hardened', 'Flip Knife | Crimson Web', 'Flip Knife | Fade', 'Flip Knife | Forest DDPAT', 'Flip Knife | Night', 'Flip Knife | Safari Mesh', 'Flip Knife | Scorched', 'Flip Knife | Slaughter', 'Flip Knife | Stained', 'Flip Knife | Urban Masked', 'Gut Knife | Vanilla', 'Gut Knife | Blue Steel', 'Gut Knife | Boreal Forest', 'Gut Knife | Case Hardened', 'Gut Knife | Crimson Web', 'Gut Knife | Fade', 'Gut Knife | Forest DDPAT', 'Gut Knife | Night', 'Gut Knife | Safari Mesh', 'Gut Knife | Scorched', 'Gut Knife | Slaughter', 'Gut Knife | Stained', 'Gut Knife | Urban Masked', 'Karambit | Vanilla', 'Karambit | Blue Steel', 'Karambit | Boreal Forest', 'Karambit | Case Hardened', 'Karambit | Crimson Web', 'Karambit | Fade', 'Karambit | Forest DDPAT', 'Karambit | Night', 'Karambit | Safari Mesh', 'Karambit | Scorched', 'Karambit | Slaughter', 'Karambit | Stained', 'Karambit | Urban Masked', 'M9 Bayonet | Vanilla', 'M9 Bayonet | Blue Steel', 'M9 Bayonet | Boreal Forest', 'M9 Bayonet | Case Hardened', 'M9 Bayonet | Crimson Web', 'M9 Bayonet | Fade', 'M9 Bayonet | Forest DDPAT', 'M9 Bayonet | Night', 'M9 Bayonet | Safari Mesh', 'M9 Bayonet | Scorched', 'M9 Bayonet | Slaughter', 'M9 Bayonet | Stained', 'M9 Bayonet | Urban Masked']
es13w_ms = ['Galil AR | Blue Titanium', 'Five-SeveN | Nightshade', 'PP-Bizon | Water Sigil', 'Nova | Ghost Camo', 'G3SG1 | Azure Zebra', 'P250 | Steel Disruption']
es13w_re = ['AK-47 | Blue Laminate', 'P90 | Blind Spot']
es13w_cl = ['FAMAS | Afterimage', 'AWP | Electric Hive', 'Desert Eagle | Cobalt Disruption']
es13w_cv = ['M4A4 | X-Ray']
es13w_gold = ['Bayonet | Vanilla', 'Bayonet | Blue Steel', 'Bayonet | Boreal Forest', 'Bayonet | Case Hardened', 'Bayonet | Crimson Web', 'Bayonet | Fade', 'Bayonet | Forest DDPAT', 'Bayonet | Night', 'Bayonet | Safari Mesh', 'Bayonet | Scorched', 'Bayonet | Slaughter', 'Bayonet | Stained', 'Bayonet | Urban Masked', 'Flip Knife | Vanilla', 'Flip Knife | Blue Steel', 'Flip Knife | Boreal Forest', 'Flip Knife | Case Hardened', 'Flip Knife | Crimson Web', 'Flip Knife | Fade', 'Flip Knife | Forest DDPAT', 'Flip Knife | Night', 'Flip Knife | Safari Mesh', 'Flip Knife | Scorched', 'Flip Knife | Slaughter', 'Flip Knife | Stained', 'Flip Knife | Urban Masked', 'Gut Knife | Vanilla', 'Gut Knife | Blue Steel', 'Gut Knife | Boreal Forest', 'Gut Knife | Case Hardened', 'Gut Knife | Crimson Web', 'Gut Knife | Fade', 'Gut Knife | Forest DDPAT', 'Gut Knife | Night', 'Gut Knife | Safari Mesh', 'Gut Knife | Scorched', 'Gut Knife | Slaughter', 'Gut Knife | Stained', 'Gut Knife | Urban Masked', 'Karambit | Vanilla', 'Karambit | Blue Steel', 'Karambit | Boreal Forest', 'Karambit | Case Hardened', 'Karambit | Crimson Web', 'Karambit | Fade', 'Karambit | Forest DDPAT', 'Karambit | Night', 'Karambit | Safari Mesh', 'Karambit | Scorched', 'Karambit | Slaughter', 'Karambit | Stained', 'Karambit | Urban Masked', 'M9 Bayonet | Vanilla', 'M9 Bayonet | Blue Steel', 'M9 Bayonet | Boreal Forest', 'M9 Bayonet | Case Hardened', 'M9 Bayonet | Crimson Web', 'M9 Bayonet | Fade', 'M9 Bayonet | Forest DDPAT', 'M9 Bayonet | Night', 'M9 Bayonet | Safari Mesh', 'M9 Bayonet | Scorched', 'M9 Bayonet | Slaughter', 'M9 Bayonet | Stained', 'M9 Bayonet | Urban Masked']
es14_ms = ['MAC-10 | Ultraviolet', 'SSG 08 | Dark Water', 'CZ75-Auto | Hexane', 'XM1014 | Red Python', 'Negev | Bratatat', 'USP-S | Blood Tiger']
es14_re = ['P90 | Virus', 'PP-Bizon | Blue Streak', 'MP7 | Ocean Foam', 'Desert Eagle | Crimson Web', 'Glock-18 | Steel Disruption']
es14_cl = ['P2000 | Corticera', 'AUG | Bengal Tiger', 'Nova | Boomstick', 'AWP | Corticera']
es14_cv = ['M4A4 | Bullet Rain', 'AK-47 | Jaguar']
es14_gold = ['Bayonet | Vanilla', 'Bayonet | Blue Steel', 'Bayonet | Boreal Forest', 'Bayonet | Case Hardened', 'Bayonet | Crimson Web', 'Bayonet | Fade', 'Bayonet | Forest DDPAT', 'Bayonet | Night', 'Bayonet | Safari Mesh', 'Bayonet | Scorched', 'Bayonet | Slaughter', 'Bayonet | Stained', 'Bayonet | Urban Masked', 'Flip Knife | Vanilla', 'Flip Knife | Blue Steel', 'Flip Knife | Boreal Forest', 'Flip Knife | Case Hardened', 'Flip Knife | Crimson Web', 'Flip Knife | Fade', 'Flip Knife | Forest DDPAT', 'Flip Knife | Night', 'Flip Knife | Safari Mesh', 'Flip Knife | Scorched', 'Flip Knife | Slaughter', 'Flip Knife | Stained', 'Flip Knife | Urban Masked', 'Gut Knife | Vanilla', 'Gut Knife | Blue Steel', 'Gut Knife | Boreal Forest', 'Gut Knife | Case Hardened', 'Gut Knife | Crimson Web', 'Gut Knife | Fade', 'Gut Knife | Forest DDPAT', 'Gut Knife | Night', 'Gut Knife | Safari Mesh', 'Gut Knife | Scorched', 'Gut Knife | Slaughter', 'Gut Knife | Stained', 'Gut Knife | Urban Masked', 'Karambit | Vanilla', 'Karambit | Blue Steel', 'Karambit | Boreal Forest', 'Karambit | Case Hardened', 'Karambit | Crimson Web', 'Karambit | Fade', 'Karambit | Forest DDPAT', 'Karambit | Night', 'Karambit | Safari Mesh', 'Karambit | Scorched', 'Karambit | Slaughter', 'Karambit | Stained', 'Karambit | Urban Masked', 'M9 Bayonet | Vanilla', 'M9 Bayonet | Blue Steel', 'M9 Bayonet | Boreal Forest', 'M9 Bayonet | Case Hardened', 'M9 Bayonet | Crimson Web', 'M9 Bayonet | Fade', 'M9 Bayonet | Forest DDPAT', 'M9 Bayonet | Night', 'M9 Bayonet | Safari Mesh', 'M9 Bayonet | Scorched', 'M9 Bayonet | Slaughter', 'M9 Bayonet | Stained', 'M9 Bayonet | Urban Masked']
fracture_ms = ['Negev | Ultralight', 'P2000 | Gnarled']
fracture_re = []
fracture_cl = []
fracture_cv = []
fracture_gold = []
StatTrak = ['StatTrak™ ', '']


def open_case(case):
    global roll_possible, rolled, condition, pattern
    rolled = True
    with lock:
        if not roll_possible:
            return
        roll_possible = False
    stattrak = ''
    win = ""
    condition = ""
    pattern = ""
    result = None

    if case == "recoil":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(recoil_ms)
        elif result == 'Restricted':
            win = random.choice(recoil_re)
        elif result == 'Classified':
            win = random.choice(recoil_cl)
        elif result == 'Covert':
            win = random.choice(recoil_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(recoil_gold)
    elif case == "hydra":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(hydra_ms)
        elif result == 'Restricted':
            win = random.choice(hydra_re)
        elif result == 'Classified':
            win = random.choice(hydra_cl)
        elif result == 'Covert':
            win = random.choice(hydra_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(hydra_gold)
    elif case == "operation bravo":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(bravo_ms)
        elif result == 'Restricted':
            win = random.choice(bravo_re)
        elif result == 'Classified':
            win = random.choice(bravo_cl)
        elif result == 'Covert':
            win = random.choice(bravo_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(bravo_gold)
    elif case == "dreams and nightmares":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(dreamsan_ms)
        elif result == 'Restricted':
            win = random.choice(dreamsan_re)
        elif result == 'Classified':
            win = random.choice(dreamsan_cl)
        elif result == 'Covert':
            win = random.choice(dreamsan_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(dreamsan_gold)
    elif case == "kilowatt":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(kilowatt_ms)
        elif result == 'Restricted':
            win = random.choice(kilowatt_re)
        elif result == 'Classified':
            win = random.choice(kilowatt_cl)
        elif result == 'Covert':
            win = random.choice(kilowatt_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(kilowatt_gold)
    elif case == "prisma 2":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(prisma2_ms)
        elif result == 'Restricted':
            win = random.choice(prisma2_re)
        elif result == 'Classified':
            win = random.choice(prisma2_cl)
        elif result == 'Covert':
            win = random.choice(prisma2_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(prisma2_gold)
    elif case == "weapon case":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(csgowc_ms)
        elif result == 'Restricted':
            win = random.choice(csgowc_re)
        elif result == 'Classified':
            win = random.choice(csgowc_cl)
        elif result == 'Covert':
            win = random.choice(csgowc_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(csgowc_gold)
    elif case == "weapon case 2":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(csgowc2_ms)
        elif result == 'Restricted':
            win = random.choice(csgowc2_re)
        elif result == 'Classified':
            win = random.choice(csgowc2_cl)
        elif result == 'Covert':
            win = random.choice(csgowc2_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(csgowc2_gold)
    elif case == "weapon case 3":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(csgowc3_ms)
        elif result == 'Restricted':
            win = random.choice(csgowc3_re)
        elif result == 'Classified':
            win = random.choice(csgowc3_cl)
        elif result == 'Covert':
            win = random.choice(csgowc3_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(csgowc3_gold)
    elif case == "clutch":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(clutch_ms)
        elif result == 'Restricted':
            win = random.choice(clutch_re)
        elif result == 'Classified':
            win = random.choice(clutch_cl)
        elif result == 'Covert':
            win = random.choice(clutch_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(clutch_gold)
    elif case == "operation broken fang":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(opbf_ms)
        elif result == 'Restricted':
            win = random.choice(opbf_re)
        elif result == 'Classified':
            win = random.choice(opbf_cl)
        elif result == 'Covert':
            win = random.choice(opbf_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(opbf_gold)
    elif case == "esports 2013":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(es13_ms)
        elif result == 'Restricted':
            win = random.choice(es13_re)
        elif result == 'Classified':
            win = random.choice(es13_cl)
        elif result == 'Covert':
            win = random.choice(es13_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(es13_gold)
    elif case == "esports 2013 winter":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(es13w_ms)
        elif result == 'Restricted':
            win = random.choice(es13w_re)
        elif result == 'Classified':
            win = random.choice(es13w_cl)
        elif result == 'Covert':
            win = random.choice(es13w_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(es13w_gold)
    elif case == "esports 2014":
        weight = probabilities
        result = random.choices(groups, weights=weight, k=1)[0]
        if result == 'Mil-Spec':
            win = random.choice(es14_ms)
        elif result == 'Restricted':
            win = random.choice(es14_re)
        elif result == 'Classified':
            win = random.choice(es14_cl)
        elif result == 'Covert':
            win = random.choice(es14_cv)
        elif result == 'Exceedingly Rare':
            win = random.choice(es14_gold)
    else:
        print(f"Unknown case '{case}'")
        roll_possible = True
        return

    print("Rolling", end="")
    for _ in range(3):
        time.sleep(0.666)
        print(".", end="")
    time.sleep(0.666)
    print("\n")
    stattrak = random.choices(StatTrak, weights=STWeights, k=1)[0]
    print(stattrak, end="")
    condition = random.random()
    pattern = random.randint(0, 1000)

    if result == 'Exceedingly Rare':
        print("GOLD!")
        time.sleep(0.5)
        print("Opening", end="")
        for _ in range(3):
            time.sleep(0.333)
            print(".", end="")
        print("\n")
        print(win, end="")
    else:
        print(win, end="")
    print(" (", result, ")")

    with lock:
        roll_possible = True

def get_float(condition):
    if condition < 0.07:
        return "Factory New"
    elif condition < 0.15:
        return "Minimal Wear"
    elif condition < 0.38:
        return "Field-Tested"
    elif condition < 0.45:
        return "Well-worn"
    else:
        return "Battle-scarred"

print("Press Enter to roll, I for information, L to list cases")

while True:
    print("\nEnter case to open (or press L to list cases):")
    text = input().strip().lower()

    if text == "l":
        print("\nAvailable cases:")
        print(" - Recoil case [recoil]")
        print(" - Hydra case [hydra]")
        print(" - Operation Bravo case [operation bravo]")
        print(" - Dreams and Nightmares Case [dreams and nightmares]")
        print(" - Kilowatt Case [kilowatt]")
        print(" - Prisma 2 Case [prisma 2]")
        print(" - CS:GO Weapon Case [weapon case]")
        print(" - CS:GO Weapon Case 2 [weapon case 2]")
        print(" - CS:GO Weapon Case 3 [weapon case 3]")
        print(" - Clutch Case [clutch]")
        print(" - Operation Broken Fang [operation broken fang]")
        print(" - eSports 2013 Case [esports 2013]")
        print(" - eSports 2013 Winter Case [esports 2013 winter]")
        print(" - eSports 2014 Case [esports 2014]")
        continue

    elif text == "exit":
        break

    case = text
    rolled = False

    while True:
        text = input().strip().lower()
        if text == "":
            if roll_possible:
                threading.Thread(target=open_case, args=(case,), daemon=True).start()
            else:
                print("Already rolling... please wait.")
        elif text == "i":
            if rolled:
                print("Pattern: #", pattern)
                print("Wear Level:", get_float(condition))
                print("Float:", condition)
            else:
                print("No item rolled to show information for.")
        elif text == "back":
            break
