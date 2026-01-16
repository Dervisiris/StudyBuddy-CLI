# 📚 STUDYBUDDY – Intelligent Flashcard App

**StudyBuddy**, öğrencilerin daha verimli öğrenmesini sağlamak için geliştirilmiş, terminal tabanlı bir flashcard uygulamasıdır.
Uygulama, **Spaced Repetition System (SRS)** ve **SM-2 Algoritması** kullanarak tekrarları akıllıca planlar.

> 🚀 **Pure Python** ile geliştirilmiştir.
> ❌ SQL yok
> ❌ Harici kütüphane yok

---

## ✨ Özellikler

* 🔐 **Kullanıcı Sistemi**

  * Güvenli kayıt ve giriş
  * SHA-256 ile şifreleme

* 📂 **Deste (Deck) Yönetimi**

  * Deste oluşturma
  * Deste listeleme
  * Deste silme

* 📝 **Kart Yönetimi**

  * Her desteye soru/cevap kartları ekleme

* 🧠 **Akıllı Çalışma Sistemi**

  * 0–5 arası performans puanına göre tekrar planlama
  * SM-2 algoritması ile kişiselleştirilmiş öğrenme

* 💾 **Veri Saklama**

  * Tüm veriler yerel **JSON** dosyalarında tutulur
  * `data/` klasörü altında saklanır

---

## 📁 Dosya Yapısı

```text
.
├── main.py            # Ana menü ve uygulama giriş noktası
├── auth.py            # Kullanıcı kayıt & giriş işlemleri
├── storage.py         # JSON dosya okuma/yazma işlemleri
├── deck_service.py    # Deste oluşturma ve listeleme
├── card_service.py    # Kart ekleme işlemleri
├── review_service.py  # SM-2 algoritması ve tekrar mantığı
├── tests.py           # Otomatik testler
└── data/              # JSON veritabanı dosyaları
```

---

## ⚙️ Kurulum ve Çalıştırma

### 1️⃣ Python Kurulumu

Sisteminizde **Python 3.x** kurulu olduğundan emin olun.

### 2️⃣ Uygulamayı Çalıştırma

Proje klasöründe terminali açın ve şu komutu çalıştırın:

```bash
python main.py
```

---

## 🧪 Nasıl Kullanılır?

1. Yeni bir kullanıcı kaydı oluşturun.
2. Kullanıcı bilgilerinizle giriş yapın.
3. Bir **Deste (Deck)** oluşturun.
4. Desteye **Kartlar (Question / Answer)** ekleyin.
5. **Study Now** seçeneği ile bugün çalışılması gereken kartları tekrar edin.

---

## 🧪 Testleri Çalıştırma

Sistemin (Auth, Storage, Logic) doğru çalıştığını doğrulamak için:

```bash
python tests.py
```

---

## ℹ️ Proje Bilgileri

* 👤 **Yazar:** Dervis Iris
* 🎓 **Bölüm:** Computer Engineering – Python 101
* 📅 **Tarih:** January 2026

---

> ⭐ Eğer bu projeyi beğendiysen yıldız bırakmayı unutma!
