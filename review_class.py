from datetime import date, timedelta

class ReviewObject:
    def __init__(self,filename):
        self.posted_date = date.today()
        self.remind_day = [self.posted_date + timedelta(days=d) for d in [1, 3, 7, 14]]
        self.stage = 0
        self.filename = filename

    def is_due(self, today):
        return today >= self.remind_day[self.stage]

    def decision(self, answer):
        if not answer:
            self.stage = 0
        elif self.stage < 3:
            self.stage += 1