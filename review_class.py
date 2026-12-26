from datetime import date, timedelta

class Review_Object:
    def __init__(self):
        self.time = date.today()
        self.remind_day = [self.time + timedelta(days=d) for d in [1, 3, 7, 14]]
        self.stage = 0

    def is_due(self, today):
        return today >= self.remind_day[self.stage]

    def decision(self, answer):
        if self.stage < len(self.remind_day)-1:
          if answer:  
            self.stage += 1
          else:
            self.stage = 0
        return    