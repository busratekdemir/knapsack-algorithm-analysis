import random


def generate_knapsack_data(n, max_weight=100, max_value=100, seed=42):
    """
    Rastgele Knapsack veri seti oluşturur.

    Parametreler:
    n: Eşya sayısı
    max_weight: Bir eşyanın alabileceği maksimum ağırlık
    max_value: Bir eşyanın alabileceği maksimum değer
    seed: Aynı sonuçları tekrar üretmek için sabit değer

    Çıktı:
    weights: Eşyaların ağırlıkları
    values: Eşyaların değerleri
    capacity: Çantanın kapasitesi
    """

    random.seed(seed + n)

    weights = [random.randint(1, max_weight) for _ in range(n)]
    values = [random.randint(1, max_value) for _ in range(n)]

    total_weight = sum(weights)
    capacity = int(total_weight * 0.4)

    return weights, values, capacity
