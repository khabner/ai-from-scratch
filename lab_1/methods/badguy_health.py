from swiplserver import PrologThread

class BadguyHealth:
    def __init__(self, health: int):
        self.health = int(health)
    
    def generate_query(self):
        if self.health < 1 or self.health > 200:
            raise ValueError('Health must be in range 1-200')
        
        queries = []
        for health in range(1, self.health):
            queries.append(f'badguy(X, {health})')
        return queries

    def success(self, result):
        print(f'Злодеи со здоровьем меньше {self.health}:')
        for badguy in result:
            if badguy:
                print(f' * Плохиш: {badguy[0].get("X")}')
    
    def failure(self):
        print(f'Не найдено злодеев со здоровьем меньше {self.health}')

    def process(self, prolog_thread: PrologThread):
        query = self.generate_query()
        result = [prolog_thread.query(q) for q in query]
        if result and any(result):
            self.success(result)
        else:
            self.failure()