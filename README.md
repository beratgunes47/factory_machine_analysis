# Makine Arıza Analizi (Machine Failure Analysis)

Bu proje, bir fabrikanın üretim makinelerine ait **makine arıza veri setinin** analizini amaçlamaktadır. 
Python kullanılarak veri keşfi, özet istatistikler, korelasyon ve görselleştirmeler yapılmıştır.

---

## Veri Seti

- Veri seti: **AI4I 2020 Predictive Maintenance Dataset**
- Kayıt sayısı: 10.000
- Değişken sayısı: 14
- İçerik:
  - Hava sıcaklığı (Air temperature [K])
  - İşlem sıcaklığı (Process temperature [K])
  - Dönme hızı (Rotational speed [rpm])
  - Tork (Torque [Nm])
  - Takım aşınması (Tool wear [min])
  - Makine arızası (Machine failure) ve detaylı arıza tipleri (TWF, HDF, PWF, OSF, RNF)
  - Ürün türü (Type)
  - Ürün ID (Product ID)
- Eksik veri yok.

---

## Yapılan Analizler ve Bulgular

### 1. Genel İstatistikler
- Sensör ve makine değerlerinin özet istatistikleri çıkarıldı (`df.describe()`).
- Maksimum, minimum, ortalama, standart sapma gibi değerler gözlemlendi.

### 2. Makine Arıza Analizi
- **Toplam arıza sayısı:** 339  
- **Makine arıza oranı:** %3,39  
- **Ürün türüne göre arızalar:**
  - H: 21
  - L: 235
  - M: 83  

> Arıza oranının düşük olması, üretim hattının genellikle stabil çalıştığını gösteriyor.

### 3. Korelasyon Analizi
- Sayısal değişkenler arasında **makine arızalarıyla ilişkiler** incelendi.
- Korelasyon heatmap ile görselleştirildi.
- Bulgular:
  - Bazı sensör ölçümleri (ör. Tool wear, Process temperature) makine arızalarıyla **pozitif korelasyon** gösteriyor.
  - Bu değişkenler arıza tahmin modelleri için önemli olabilir.

### 4. Arızalı ve Arızasız Makine Karşılaştırması
- Arızalı ve arızasız makinelerin ortalama sensör değerleri karşılaştırıldı.
- Bulgular:
  - Arızalı makinelerde özellikle **dönme hızı ve takım aşınması** değerleri biraz daha yüksek.
  - Bu, arıza sebeplerinin sensör değerleriyle ilişkili olduğunu gösteriyor.

### 5. Görselleştirmeler
- **Heatmap:** Değişkenler arasındaki korelasyonu gösterir.  
- **Bar grafikleri:** Ürün türüne göre arıza dağılımı.

---

## Kullanılan Teknolojiler

- **Python** – Veri işleme ve analiz  
- **Pandas** – Veri manipülasyonu ve özet istatistik  
- **Matplotlib & Seaborn** – Görselleştirme  
- **VS Code / Jupyter Notebook** – Kod geliştirme  

---

## Projenin Amacı

- Veri analizi ve veri bilimi pratiği yapmak  
- Makine arızaları ve sensör değerleri arasındaki ilişkileri keşfetmek  
- Python ile veri görselleştirme yetkinliği kazanmak  
