import json
import os

class TaskManager:
    def __init__(self, filename="data.json"):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r", encoding="utf-8") as file:
            return json.load(file)

    def save_tasks(self):
        # ensure_ascii=False ile Türkçe karakterlerin (ş, ı, ğ) düzgün kaydedilmesini sağlıyoruz
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.tasks, file, indent=4, ensure_ascii=False)

    def add_task(self, task):
        self.tasks.append(task.to_dict())
        self.save_tasks()

    def list_tasks(self):
        if not self.tasks:
            print("Henüz hiç görev yok.")
            return
            
        for i, task in enumerate(self.tasks):
            durum = "[X]" if task.get("completed") else "[ ]"
            oncelik = f" (! {task['priority']} !)" if "priority" in task else ""
            tarih = task.get("date", "Tarih yok")
            print(f"{i+1}. {durum} {task['title']}{oncelik} (Tarih: {tarih})")

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            silinen = self.tasks.pop(index)
            self.save_tasks()
            print(f"🗑️ '{silinen['title']}' başarıyla silindi.")
        else:
            print("❌ Hatalı görev numarası!")

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
            self.save_tasks()
            print("✅ Görev başarıyla tamamlandı olarak işaretlendi!")
        else:
            print("❌ Hatalı görev numarası!")

    def filter_tasks(self, status):
        filtered_tasks = [t for t in self.tasks if t.get("completed") == status]
        
        if not filtered_tasks:
            print("Bu filtreye uygun görev bulunamadı.")
            return

        for i, task in enumerate(filtered_tasks):
            durum = "[X]" if task.get("completed") else "[ ]"
            oncelik = f" (! {task['priority']} !)" if "priority" in task else ""
            tarih = task.get("date", "Tarih yok")
            print(f"- {durum} {task['title']}{oncelik} (Tarih: {tarih})")