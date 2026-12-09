import os

review = "One star. The vacuum roared, the mailman escaped again, and the cheese I earned with my bare paws went in the bin — this household is run by amateurs."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(review + "\n")
