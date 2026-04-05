from task import Task, ImportantTask
from manager import TaskManager

manager = TaskManager()

while True:
    print("\n" + "="*30)
    print(" 🚀 KİŞİSEL GÖREV YÖNETİCİSİ ")
    print("="*30)
    print("1- 📝 Normal Görev Ekle")
    print("2- 🚨 Önemli Görev Ekle")
    print("3- 📋 Tüm Görevleri Listele")
    print("4- ✅ Görevi Tamamlandı İşaretle")
    print("5- ⏳ Bekleyenleri Listele")
    print("6- 🏆 Tamamlananları Listele")
    print("7- 🗑️ Görev Sil")
    print("8- 🚪 Çıkış")
    print("="*30)

    secim = input("Seçiminiz: ")

    if secim == "1":
        title = input("Görev adı: ")
        task = Task(title)
        manager.add_task(task)
        print("✅ Görev başarıyla eklendi.")

    elif secim == "2":
        title = input("Görev adı: ")
        task = ImportantTask(title)
        manager.add_task(task)
        print("🚨 Önemli görev başarıyla eklendi.")

    elif secim == "3":
        print("\n--- TÜM GÖREVLER ---")
        manager.list_tasks()

    elif secim == "4":
        manager.list_tasks()
        try:
            index = int(input("Tamamlanan görev numarası: ")) - 1
            manager.complete_task(index)
        except ValueError:
            print("❌ Lütfen geçerli bir sayı giriniz!")

    elif secim == "5":
        print("\n--- BEKLEYEN GÖREVLER ---")
        manager.filter_tasks(status=False)

    elif secim == "6":
        print("\n--- TAMAMLANAN GÖREVLER ---")
        manager.filter_tasks(status=True)

    elif secim == "7":
        manager.list_tasks()
        try:
            index = int(input("Silinecek görev numarası: ")) - 1
            manager.delete_task(index)
        except ValueError:
            print("❌ Lütfen geçerli bir sayı giriniz!")

    elif secim == "8":
        print("Çıkış yapılıyor. İyi çalışmalar! 👋")
        break
        
    else:
        print("❌ Geçersiz seçim. Lütfen menüdeki numaralardan birini girin.")