from swiplserver import PrologThread

class CanPlay:
    def __init__(self, player1: str, player2: str, resource: str):
        self.player1 = player1.lower()
        self.player2 = player2.lower()
        self.resource = resource.lower()

    def generate_query(self):
        return f'can_play_dice({self.player1}, {self.player2}, {self.resource})'
    
    def success(self, result):
        print(f'{self.player1} и {self.player2} могут играть в кости')
    
    def failure(self):
        print(f'{self.player1} и {self.player2} не могут играть в кости')

    def process(self, prolog_thread: PrologThread):
        query = self.generate_query()
        result = prolog_thread.query(query)
        if result:
            self.success(result)
        else:
            self.failure()
        
    
