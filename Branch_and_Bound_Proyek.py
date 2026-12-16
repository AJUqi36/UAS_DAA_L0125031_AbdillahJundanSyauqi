def branch_and_bound(graph):
    # 1. Solusi awal menggunakan Welsh-Powell
    urutan = sorted(
        graph,
        key=lambda v: len(graph[v]),
        reverse=True
    )

    warna = {}

    for v in urutan:
        warna_terpakai = {
            warna[u] for u in graph[v] if u in warna
        }

        c = 0
        while c in warna_terpakai:
            c += 1

        warna[v] = c

    upper_bound = max(warna.values()) + 1

    # 2. Mencari clique sebagai lower bound
    clique = []

    for v in urutan:
        if all(u in graph[v] for u in clique):
            clique.append(v)

    lower_bound = len(clique)

    # 3. Pemeriksaan batas
    simpul_dibangkitkan = 1

    if lower_bound >= upper_bound:
        return {
            "warna": warna,
            "jumlah_warna": upper_bound,
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
            "clique": clique,
            "simpul": simpul_dibangkitkan
        }


graph = {
    "A": {"B", "C"},
    "B": {"A", "C"},
    "C": {"A", "B", "D"},
    "D": {"C", "E"},
    "E": {"D"}
}

hasil = branch_and_bound(graph)

print("Pewarnaan:", hasil["warna"])
print("Jumlah warna:", hasil["jumlah_warna"])
print("Lower bound:", hasil["lower_bound"])
print("Upper bound:", hasil["upper_bound"])
print("Clique:", hasil["clique"])
print("Simpul dibangkitkan:", hasil["simpul"])
