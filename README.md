# Knapsack Algorithm Analysis

Bu proje, Algoritma Analizi ve Tasarımı dersi kapsamında hazırlanmıştır. Projede 0/1 Knapsack problemi üzerinde Dinamik Programlama, Greedy Algoritması ve Genetik Algoritma karşılaştırılmıştır.

## Projenin Amacı

Amaç, NP-Hard problemlerden biri olan Knapsack problemini farklı algoritmalarla çözerek algoritmaların çalışma süresi, bulunan çözüm değeri ve optimumdan sapma oranı açısından performanslarını analiz etmektir.

## Kullanılan Algoritmalar

- Dynamic Programming
- Greedy Algorithm
- Genetic Algorithm

## Deneysel Veri Setleri

Deneylerde sentetik veri setleri kullanılmıştır. Farklı veri boyutları için testler yapılmıştır:

- N = 100
- N = 500
- N = 1000
- N = 5000
- N = 10000

## Proje Yapısı

```text
knapsack-algorithm-analysis/
│
├── src/
│   ├── main.py
│   ├── algorithms.py
│   ├── dataset.py
│   └── experiments.py
│
├── results/
│   ├── tables/
│   │   └── results.csv
│   └── graphs/
│       ├── runtime_comparison.png
│       ├── value_comparison.png
│       └── accuracy_gap.png
│
├── README.md
└── requirements.txt

Kurulum
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
Çalıştırma
python src/main.py
Çıktılar
Program çalıştırıldığında sonuçlar results/tables/results.csv dosyasına kaydedilir. Grafikler ise results/graphs/ klasörü altında oluşturulur.
Sonuç
Bu çalışma, kesin çözüm veren Dinamik Programlama yaklaşımı ile sezgisel Greedy ve Genetik Algoritma yaklaşımlarını karşılaştırarak büyük ölçekli Knapsack problemlerinde algoritma seçiminin önemini göstermektedir.
