from datetime import date, timedelta
class Review_Object:
    def __init__(self):
        self.time = date.today()
        self.remind_day = [self.time + timedelta(days=d) for d in [1, 3, 7, 14]]
        