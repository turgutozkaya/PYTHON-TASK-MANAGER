from datetime import datetime

class Task:
    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed
        # Otomatik olarak o anın tarih ve saatini ekliyoruz
        self.date = datetime.now().strftime("%d-%m-%Y %H:%M")

    def to_dict(self):
        return {
            "title": self.title,
            "completed": self.completed,
            "date": self.date
        }

class ImportantTask(Task):
    def __init__(self, title, completed=False, priority="High"):
        super().__init__(title, completed)
        self.priority = priority

    def to_dict(self):
        data = super().to_dict()
        data["priority"] = self.priority
        return data