import datetime

print("=== Mood Analyzer ===\n")

ratings = []

try:
    with open("my_days.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(f"Line: {line.strip()}")
            if "Rating:" in line:
                parts = line.split("Rating:")
                print(f"Parts: {parts}")
                if len(parts) == 2:
                    rating_part = parts[1].strip()
                    print(f"Rating part: '{rating_part}'")
                    rating_str = rating_part.split("/")[0].strip()
                    print(f"Rating string: '{rating_str}'")
                    ratings.append(int(rating_str))
except FileNotFoundError:
    print("File 'my_days.txt' not found!")
    print("Run time_keeper.py first.")

print(f"\n=== Results ===")
if ratings:
    print(f"Days recorded: {len(ratings)}")
    print(f"Average rating: {sum(ratings) / len(ratings):.1f} / 10")
    print(f"Highest rating: {max(ratings)} / 10")
    print(f"Lowest rating: {min(ratings)} / 10")
else:
    print("No ratings found.")