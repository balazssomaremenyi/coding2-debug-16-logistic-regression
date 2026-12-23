"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "f3a613bc9b446a1e91af968b474da492"
GRADE_HASH = "d17fc928988a5ea62f2ef57c7722e3d43b3312e097e7ca7276e526e08b083884"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
