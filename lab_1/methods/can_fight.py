from swiplserver import PrologThread

class CanFight:
    def __init__(self, type: str, weapon: str):
        types = {
            'карать': 'godly',
            'отравлять': 'bane',
            'высасывать энергию': 'vampiric'
        }

        weapons = {
            'массивным клинком': 'axe',
            'легким клинком': 'sword',
            'магией': 'superpower'
        }

        if type in types:
            self.type = types[type]
        else:
            raise ValueError('Type of the weapon is not valid')

        if weapon in weapons:
            self.weapon = weapons[weapon]
        else:
            raise ValueError('There is no weapon like this')

    
    def generate_query(self):
        return f'can_win_fight(lamb, X, {self.weapon}, {self.type})'

    def success(self, result):
        print('Вы можете пойти на: ')
        for follower in result:
            print(f' * {follower.get("X")}')
    
    def failure(self):
        print('Вы не достаточно сильны для боев 🥲')
    
    def process(self, prolog_thread: PrologThread):
        query = self.generate_query()
        result = prolog_thread.query(query)
        if result and any(result):
            self.success(result)
        else:
            self.failure()

