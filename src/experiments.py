import time
import pandas as pd
import matplotlib.pyplot as plt

from dataset import generate_knapsack_data
from algorithms import (
    dynamic_programming_knapsack,
    greedy_knapsack,
    genetic_algorithm_knapsack
)


def run_experiments():
    sizes = [100, 500, 1000, 5000, 10000]

    results = []

    for n in sizes:
        print(f"\nVeri boyutu çalıştırılıyor: N = {n}")

        weights, values, capacity = generate_knapsack_data(n)

        # Dinamik Programlama
        if n <= 1000:
            start_time = time.time()
            dp_value = dynamic_programming_knapsack(weights, values, capacity)
            dp_time = time.time() - start_time
        else:
            dp_value = None
            dp_time = None

        # Greedy
        start_time = time.time()
        greedy_value = greedy_knapsack(weights, values, capacity)
        greedy_time = time.time() - start_time

        # Genetik Algoritma
        start_time = time.time()
        ga_value = genetic_algorithm_knapsack(weights, values, capacity)
        ga_time = time.time() - start_time

        if dp_value is not None:
            greedy_gap = ((dp_value - greedy_value) / dp_value) * 100
            ga_gap = ((dp_value - ga_value) / dp_value) * 100
        else:
            greedy_gap = None
            ga_gap = None

        results.append({
            "N": n,
            "DP_Value": dp_value,
            "DP_Time": dp_time,
            "Greedy_Value": greedy_value,
            "Greedy_Time": greedy_time,
            "GA_Value": ga_value,
            "GA_Time": ga_time,
            "Greedy_Gap_Percent": greedy_gap,
            "GA_Gap_Percent": ga_gap
        })

    df = pd.DataFrame(results)

    df.to_csv("results/tables/results.csv", index=False)

    create_graphs(df)

    print("\nDeneyler tamamlandı.")
    print(df)


def create_graphs(df):
    plt.figure()
    plt.plot(df["N"], df["Greedy_Time"], marker="o", label="Greedy")
    plt.plot(df["N"], df["GA_Time"], marker="o", label="Genetic Algorithm")

    dp_df = df.dropna(subset=["DP_Time"])
    plt.plot(dp_df["N"], dp_df["DP_Time"], marker="o", label="Dynamic Programming")

    plt.xlabel("Veri Boyutu (N)")
    plt.ylabel("Çalışma Süresi (saniye)")
    plt.title("Algoritmaların Çalışma Süresi Karşılaştırması")
    plt.legend()
    plt.grid(True)
    plt.savefig("results/graphs/runtime_comparison.png")
    plt.close()

    plt.figure()
    plt.plot(df["N"], df["Greedy_Value"], marker="o", label="Greedy")
    plt.plot(df["N"], df["GA_Value"], marker="o", label="Genetic Algorithm")

    dp_df = df.dropna(subset=["DP_Value"])
    plt.plot(dp_df["N"], dp_df["DP_Value"], marker="o", label="Dynamic Programming")

    plt.xlabel("Veri Boyutu (N)")
    plt.ylabel("Toplam Değer")
    plt.title("Algoritmaların Bulduğu Toplam Değer Karşılaştırması")
    plt.legend()
    plt.grid(True)
    plt.savefig("results/graphs/value_comparison.png")
    plt.close()

    gap_df = df.dropna(subset=["Greedy_Gap_Percent", "GA_Gap_Percent"])

    plt.figure()
    plt.plot(gap_df["N"], gap_df["Greedy_Gap_Percent"], marker="o", label="Greedy Gap")
    plt.plot(gap_df["N"], gap_df["GA_Gap_Percent"], marker="o", label="GA Gap")

    plt.xlabel("Veri Boyutu (N)")
    plt.ylabel("Optimumdan Sapma (%)")
    plt.title("Optimumdan Sapma Oranı")
    plt.legend()
    plt.grid(True)
    plt.savefig("results/graphs/accuracy_gap.png")
    plt.close()
