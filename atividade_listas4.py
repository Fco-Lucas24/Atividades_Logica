import statistics

L = ["caçamba","betoneira","caminhão","britadeira","enxada"]

media_geometrica = statistics.mean([len(palavra) for palavra in L])

print(f"A média geometrica é {media_geometrica}")