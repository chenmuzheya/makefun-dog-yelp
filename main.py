"""Write the dog's one-star household review to /output/entry.txt.

Output is exactly one line: the review text followed by a trailing newline.
"""

import os

review = "One star. The vacuum roared, the mailman escaped again, and the cheese I earned with my bare paws went in the bin — this household is run by amateurs."

assert "\n" not in review, "review must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(review + "\n")
