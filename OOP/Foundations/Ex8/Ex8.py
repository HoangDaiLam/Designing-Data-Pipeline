#Requirements Inheritance & Method Override() - Task: RPG Character System
"""
Create an RPG character hierarchy:

Base Class: Character
- Attributes: name, level, hp, max_hp, mp, max_mp, strength, defense
- Methods:
  - attack(target) - basic attack
  - take_damage(amount) - reduces hp
  - heal(amount) - restores hp
  - is_alive() - checks if hp > 0
  - level_up() - increases level and stats
  - display_stats() - shows all stats

Child Classes (inherit from Character):

1. Warrior
- Additional: rage (0-100)
- Override attack() - physical damage, builds rage
- Special: berserk_attack(target) - uses rage for massive damage
- Passive: 20% more hp and defense

2. Mage
- Additional: spell_power
- Override attack() - magic damage, uses mp
- Special: fireball(target) - AOE damage to multiple targets
- Special: ice_shield() - temporary defense boost
- Passive: 50% more mp

3. Rogue
- Additional: stealth (boolean), crit_chance
- Override attack() - can critical strike
- Special: backstab(target) - high damage if stealthed
- Special: enter_stealth() - becomes stealthed
- Passive: Higher dodge chance

4. Healer
- Additional: healing_power
- Override attack() - weak attack
- Special: group_heal(targets) - heals multiple allies
- Special: revive(target) - brings back dead character (if has mp)
- Passive: Auto-regen mp

Create a battle system:
- Turn-based combat
- 4v4 battles (team of 4 vs team of 4)
- Show battle log
- Victory/defeat conditions
"""
#Test case
'''
# 1. Create characters
warrior = Warrior("Conan", level=5)
mage = Mage("Gandalf", level=5)
rogue = Rogue("Ezio", level=5)
healer = Healer("Mercy", level=5)

# 2. Display stats (should be different for each class)
warrior.display_stats()
mage.display_stats()

# 3. Basic attacks
warrior.attack(mage)
print(mage.hp)

# 4. Special abilities
warrior.berserk_attack(mage)
mage.fireball([warrior, rogue, healer])  # AOE attack
rogue.enter_stealth()
rogue.backstab(mage)  # Extra damage when stealthed
healer.group_heal([warrior, rogue])

# 5. Level up
warrior.level_up()
print(warrior.level, warrior.max_hp)

# 6. Create teams and battle
team1 = [
    Warrior("Tank", 10),
    Mage("Mage", 10),
    Rogue("Assassin", 10),
    Healer("Priest", 10)
]

team2 = [
    Warrior("Enemy Tank", 10),
    Mage("Enemy Mage", 10),
    Rogue("Enemy Rogue", 10),
    Healer("Enemy Healer", 10)
]

# 7. Battle system
battle = Battle(team1, team2)
winner = battle.start()
print(f"Winner: Team {winner}")
'''
#Challenge
'''
Add more classes (Paladin, Necromancer, Bard)
Add equipment system (weapons, armor)
Add status effects (poison, stun, burn)
Add skill trees (unlock new abilities)
Add AI for enemy team
Save/load character data
Add experience points system
Create boss battles with unique mechanics
'''
#Success Criteria
'''
Proper inheritance hierarchy
Method overriding works correctly
Each class has unique behavior
Polymorphism (can treat all as Character)
Understands super() for calling parent methods
'''