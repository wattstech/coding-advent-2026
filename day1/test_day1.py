import heapq
import math 

ids = [
57,
57,
55,
57,
76,
78,
57,
45,
43,
78,
43,
76,
43,
78,
57,
45,
57,
76,
43,
43,
76
]

ids_and_counts = {}

for item_id in ids:
    ids_and_counts[item_id] = ids.count(item_id)bottom_3 = heapq.nsmallest(3, ids_and_counts, key=ids_and_counts.get)

top_3 = heapq.nlargest(3, ids_and_counts, key=ids_and_counts.get)

answer = math.prod(top_3)

print(answer)
