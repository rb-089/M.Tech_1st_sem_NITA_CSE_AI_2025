import xml.etree.ElementTree as ET
from collections import Counter
import matplotlib.pyplot as plt

file = "Posts.xml"   # full dataset

tags_list = []
count_questions = 0
count_with_tags = 0

for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row" and elem.attrib.get("PostTypeId") == "1":  # Only questions
        count_questions += 1
        tags = elem.attrib.get("Tags", "")
        if tags:
            # Split on '|' and remove empty strings
            extracted = [t for t in tags.split("|") if t]
            tags_list.extend(extracted)
            count_with_tags += 1
    elem.clear()

print(f"✅ Total questions parsed: {count_questions}")
print(f"✅ Questions with tags: {count_with_tags}")

if not tags_list:
    print("⚠️ Still no tags extracted. Check format again.")
else:
    # Count frequencies
    tag_counts = Counter(tags_list)

    print("\nTop 10 Tags:")
    for tag, count in tag_counts.most_common(10):
        print(f"{tag}: {count}")

    # Top 20 distribution
    top_20 = tag_counts.most_common(20)
    top_20_tags = [t for t, _ in top_20]
    top_20_values = [c for _, c in top_20]

    # Add "Others"
    others_count = sum(tag_counts.values()) - sum(top_20_values)
    if others_count > 0:
        top_20_tags.append("Others")
        top_20_values.append(others_count)

    # Plot
    plt.figure(figsize=(12,6))
    plt.bar(top_20_tags, top_20_values, color="skyblue")
    plt.xticks(rotation=45, ha="right")
    plt.xlabel("Tags")
    plt.ylabel("Frequency")
    plt.title("Top 20 Tags Distribution (Super User Questions)")
    plt.tight_layout()
    plt.savefig("tags_distribution.png")
    plt.show()
