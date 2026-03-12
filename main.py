# main.py

# custom_classes dosyasından oluşturduğumuz kalıpları (sınıfları) içeri aktarıyoruz.
from custom_classes import Book, DVD, LibraryCollection 

print("=== 1. ÖĞELERİN OLUŞTURULMASI VE BAŞLANGIÇ DURUMLARI ===")
# Book sınıfından 'my_book' adında bir nesne (instance) oluşturuyoruz.
my_book = Book("1984", "George Orwell", 328) 
# DVD sınıfından 'my_dvd' adında bir nesne oluşturuyoruz.
my_dvd = DVD("The Matrix", "Wachowskis", 136) 

# Her iki öğenin de başlangıçta "Available" (Müsait) olduğunu doğrulamak için yazdırıyoruz.
print(my_book) # Beklenen Çıktı: 1984 by George Orwell, 328 pages [Available]
print(my_dvd) # Beklenen Çıktı: The Matrix by Wachowskis [Available]


print("\n=== 2. BAŞARILI ÖDÜNÇ ALMA (CHECKOUT) TESTLERİ ===")
# Kitabı ödünç alıyoruz. is_available False olacak ve başarı mesajı dönecek.
print(f"Kitap İşlemi: {my_book.checkout()}") 
# DVD'yi ödünç alıyoruz. Önce kendi içindeki uyarıyı yazdıracak, sonra başarı mesajı dönecek.
print(f"DVD İşlemi: {my_dvd.checkout()}") 

# İşlemlerden sonra durumların "Checked Out" olarak değiştiğini teyit etmek için yazdırıyoruz.
print(my_book) # Beklenen Çıktı: ... [Checked Out]


print("\n=== 3. HATALI/ZATEN DIŞARIDA OLAN ÖĞEYİ ALMA TESTİ (EDGE CASE) ===")
# Zaten ödünç alınmış olan (is_available = False) kitabı tekrar ödünç almaya çalışıyoruz.
print(f"Tekrar Kitap Alma Denemesi: {my_book.checkout()}") # Beklenen: "Already out"
# Aynı işlemi DVD için deniyoruz. DVD sınıfı önce uyarıyı verir, sonra üst sınıfın "Already out" mesajını döndürür.
print(f"Tekrar DVD Alma Denemesi: {my_dvd.checkout()}") # Beklenen: Uyarı + "Already out"


print("\n=== 4. İADE ETME (RETURN) TESTİ ===")
# Ödünç aldığımız kitabı kütüphaneye geri iade ediyoruz (is_available tekrar True oluyor).
my_book.return_item() 
# Kitabın durumunun başarıyla "Available" a döndüğünü teyit ediyoruz.
print(f"İade Sonrası Kitap: {my_book}") 


print("\n=== 5. KÜTÜPHANE KOLEKSİYONU (YÖNETİCİ) TESTLERİ ===")
# Öğeleri bir arada tutacak boş bir kütüphane koleksiyonu nesnesi oluşturuyoruz.
my_library = LibraryCollection() 

# Koleksiyona elimizdeki öğeleri sırayla ekliyoruz.
my_library.add_item(my_book) # 1984 kitabını ekledik (Şu an MÜSAİT - iade etmiştik).
my_library.add_item(my_dvd)  # Matrix DVD'sini ekledik (Şu an DIŞARIDA).

# Değişkene atamadan, havada (inline) yeni bir kitap nesnesi yaratıp doğrudan listeye ekliyoruz.
my_library.add_item(Book("Dune", "Frank Herbert", 412)) # Yeni eklendiği için MÜSAİT.
# Havada yeni bir DVD daha ekliyoruz.
my_library.add_item(DVD("Inception", "Christopher Nolan", 148)) # Yeni eklendiği için MÜSAİT.

print("\n--- İlk Liste Kontrolü ---")
print("Şu an rafta olan (müsait) ürünler:")
# Beklenen Çıktı: ['1984', 'Dune', 'Inception'] (Matrix dışarıda olduğu için listede olmamalı)
print(my_library.list_available()) 


print("\n=== 6. DİNAMİK LİSTE GÜNCELLEME TESTİ ===")
# Koleksiyon içindeki Inception DVD'sini (4. sıradaki/indeks 3) bulup onu ödünç alıyoruz.
print("Inception DVD'si ödünç alınıyor...")
my_library.items[3].checkout() 

# Koleksiyon içindeki Matrix DVD'sini (2. sıradaki/indeks 1) bulup kütüphaneye iade ediyoruz.
print("Matrix DVD'si iade ediliyor...")
my_library.items[1].return_item() 

print("\n--- Son Liste Kontrolü ---")
print("Değişikliklerden sonra rafta olan (müsait) ürünler:")
# Beklenen Çıktı: ['1984', 'The Matrix', 'Dune'] (Inception çıktı, Matrix geri geldi)
print(my_library.list_available())