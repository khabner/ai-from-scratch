from swiplserver import PrologThread

class CanHeal:
    def __init__(self, follower: str):
        self.follower = follower.lower()
    
    def generate_query(self):
        return f'can_heal(lamb, {self.follower})'
    
    def success(self, result):
        print(f'Можно исцелить {self.follower}')
    
    def failure(self):
        print(f'Нельзя исцелить {self.follower}')

    def process(self, prolog_thread: PrologThread):
        query = self.generate_query()
        result = prolog_thread.query(query)
        if result:
            self.success(result)
        else:
            self.failure()