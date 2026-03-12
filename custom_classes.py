# custom_classes.py

class MediaItem: # Kütüphanedeki genel bir öğeyi temsil eden temel sınıf
    def __init__(self, title, author): # Sınıf başlatıcı metot
        self.title = title # Öğenin başlığını atar
        self.author = author # Öğenin yazarını/yaratıcısını atar
        self.is_available = True # Öğenin kütüphanede olup olmadığını tutar, varsayılan True

    def checkout(self): # Öğeyi ödünç alma metodu
        if self.is_available: # Eğer öğe müsaitse
            self.is_available = False # Durumunu 'ödünç alındı' (False) olarak güncelle
            return "Successful checkout" # Başarılı mesajı döndür
        return "Already out" # Eğer müsait değilse, zaten dışarıda mesajı döndür

    def return_item(self): # Öğeyi iade etme metodu
        self.is_available = True # Durumunu tekrar müsait (True) olarak güncelle

    def __str__(self): # Sınıfın string olarak nasıl yazdırılacağını belirleyen metot
        status = "Available" if self.is_available else "Checked Out" # Duruma göre metin belirle
        return f"{self.title} by {self.author} [{status}]" # İstenen formatta string döndür

class Book(MediaItem): # MediaItem sınıfından miras alan Book (Kitap) alt sınıfı
    def __init__(self, title, author, page_count): # Kitap için başlatıcı metot
        super().__init__(title, author) # Üst sınıfın (MediaItem) başlatıcısını çağır
        self.page_count = page_count # Kitaba özel sayfa sayısı özelliğini atar

    def __str__(self): # Book sınıfı için string metodunu geçersiz kıl (override)
        status = "Available" if self.is_available else "Checked Out" # Durumu belirle
        return f"{self.title} by {self.author}, {self.page_count} pages [{status}]" # Sayfa sayısını da içerecek şekilde döndür

class DVD(MediaItem): # MediaItem sınıfından miras alan DVD alt sınıfı
    def __init__(self, title, author, duration): # DVD için başlatıcı metot
        super().__init__(title, author) # Üst sınıfın başlatıcısını çağır
        self.duration = duration # DVD'ye özel süre özelliğini atar

    def checkout(self): # DVD için ödünç alma metodunu geçersiz kıl (override)
        print("Handle with care: Do not scratch the disc.") # İstenen uyarı mesajını yazdır
        return super().checkout() # Orijinal checkout mantığını korumak için üst sınıfın metodunu çağır

class LibraryCollection: # Kütüphane öğelerini tutacak kapsayıcı sınıf
    def __init__(self): # Başlatıcı metot
        self.items = [] # Öğeleri tutmak için boş bir liste oluştur

    def add_item(self, item): # Koleksiyona öğe ekleme metodu
        self.items.append(item) # Gelen öğeyi (item) listeye ekle

    def list_available(self): # Müsait olan öğelerin başlıklarını listeleyen metot
        # is_available özelliği True olan öğelerin title'larını bir liste olarak döndür
        return [item.title for item in self.items if item.is_available]