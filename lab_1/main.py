from swiplserver import PrologMQI, create_posix_path
import re
import json
import os
from methods import badguy_health, can_heal, can_play, can_sacrifice, game_preferences, can_fight

# Resolve everything relative to this file so the program runs from any directory.
HERE = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(HERE, 'config.json'), 'r') as f:
    config = json.load(f)
knowledge_base_path = os.path.join(HERE, config.get('knowledge_base_path'))

variables = {
    'badguy': ['leshy', 'heket', 'kallamar', 'shamura', 'narinder'],
    'weapon': ['sword', 'axe', 'superpower'],
    'type': ['default', 'vampiric', 'bane', 'necromantic', 'zealous', 'godly'],
    'follower': ['zebra', 'unicorn', 'hippo', 'fox', 'bear', 'wolf'],
    'extra_character': ['knucklebone_player'],
    'main_character': ['lamb'],
    'resource': ['gold', 'wood', 'stone', 'iron', 'web', 'fish']
}
queries = [
    "Можно ли принести в жертву последователя (follower)?",
    "Можно ли исцелить последователя (follower)?",
    "Может ли игрок (main_character / extra_character / follower / badguy) сыграть в кости, с (main_character / extra_character / follower / badguy), имея (resource)?",
    "Кто из злодеев имеет здоровье меньше 10 (min 0, max 200)?",
    "Меня зовут Иван, мне 20, я доброе / злое существо",
    "Я люблю карать / отравлять / высасывать энергию своим/ей массивным клинком/ легким клинком / магией в бою"

]

patterns = {
    r'Можно ли принести в жертву последователя (\w+)\?': can_sacrifice.CanSacrifice,
    r'Можно ли исцелить последователя (\w+)\?': can_heal.CanHeal,
    r'Может ли игрок (\w+) сыграть в кости, с (\w+), имея (\w+)\?': can_play.CanPlay,
    r'Кто из злодеев имеет здоровье меньше (\d+)\?': badguy_health.BadguyHealth,
    r'Меня зовут (\w+), мне (\d+), я (\w+) существо': game_preferences.GamePreferences,
    r'Я люблю (\w+|\w+\s\w+) (?:своим|своей) (\w+|\w+\s\w+) в бою': can_fight.CanFight
}

with PrologMQI() as mqi:
    with mqi.create_thread() as prolog_thread:
        path = create_posix_path(knowledge_base_path)
        
        try:
            prolog_thread.query(f'consult("{path}")')
        except Exception as e:
            print('Could not consult the knowledge base:', e)
            exit(1)
        

        print('Welcome to the game! \n')
        print('Available variables:')
        for key, value in variables.items():
            print(f'* {key}: {", ".join(value)}')     

        print('\nAvailable queries:')
        for query in queries:
            print(f'* {query}')
        
        print('\nTo finish the game, type "exit"')
        
        while True:
            user_input = input('> ')
            if user_input == 'exit':
                break
            
            for pattern in patterns:
                match = re.match(pattern, user_input, re.IGNORECASE)
                if match is None:
                    continue
                try:
                    processor = patterns[pattern](*match.groups())
                    processor.process(prolog_thread)
                except ValueError as e:
                    print("Error:", e)
                break
            else:
                print('Unknown query')

        
