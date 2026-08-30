from swiplserver import PrologThread

class GamePreferences:
    def __init__(self, name: str, age: int, characteristic: str):
        self.name = name
        self.age = int(age)
        characteristics = {'доброе': 'good', 'злое': 'evil'}
        if characteristic in characteristics:
            self.characteristic = characteristics[characteristic]
        else:
            raise ValueError('Characteristic must be "доброе" or "злое"')
    
    def is_adult(self):
        return self.age >= 18

    def generate_query(self):
        if self.characteristic == 'evil':
            return 'can_sacrifice(lamb, X)' if self.is_adult() else 'can_deprive_freedom(lamb, X)'
        else:
            return 'can_play_dice(lamb, X, gold)' if self.is_adult() else 'can_heal(lamb, X)'
            
    def display_success(self, result):
        activity = {
            'evil': 'принести в жертву' if self.is_adult() else 'лишить свободы',
            'good': 'играть в кости с' if self.is_adult() else 'исцелить'
        }
        print(f'{self.name}, вот как вы можете развлечься:')
        print(f' Можно {activity[self.characteristic]}:')
        
        for item in result:
            print(f' * {item.get("X")}')
    
    def display_failure(self):
        print(f'{self.name}, кажется, вам скучно')

    def process(self, prolog_thread: PrologThread):
        query = self.generate_query()
        result = prolog_thread.query(query)
        if result:
            self.display_success(result)
        else:
            self.display_failure()