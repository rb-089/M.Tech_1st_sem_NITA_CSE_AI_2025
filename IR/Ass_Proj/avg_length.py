import xml.etree.ElementTree as ET
import re
import statistics
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
from nltk.tokenize import sent_tokenize, word_tokenize
import matplotlib.pyplot as plt

file = "Posts.xml"   # full dataset

# Storage
question_word_counts = []
question_sentence_counts = []
answer_word_counts = []
answer_sentence_counts = []

for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row":
        post_type = elem.attrib.get("PostTypeId")
        body = elem.attrib.get("Body", "")
        title = elem.attrib.get("Title", "")

        # Clean HTML tags
        body_clean = re.sub(r"<.*?>", " ", body)

        if post_type == "1":  # Question
            title_words = word_tokenize(title)
            body_words = word_tokenize(body_clean)
            body_sentences = sent_tokenize(body_clean)

            question_word_counts.append(len(title_words) + len(body_words))
            question_sentence_counts.append(len(body_sentences))

        elif post_type == "2":  # Answer
            body_words = word_tokenize(body_clean)
            body_sentences = sent_tokenize(body_clean)

            answer_word_counts.append(len(body_words))
            answer_sentence_counts.append(len(body_sentences))

    elem.clear()

# ------------------------------
# Compute Averages
# ------------------------------
def safe_avg(lst):
    return statistics.mean(lst) if lst else 0

print("\n=== Average Length Analysis ===")
print(f"Average words per Question (title+body): {safe_avg(question_word_counts):.2f}")
print(f"Average sentences per Question body: {safe_avg(question_sentence_counts):.2f}")
print(f"Average words per Answer: {safe_avg(answer_word_counts):.2f}")
print(f"Average sentences per Answer: {safe_avg(answer_sentence_counts):.2f}")

# ------------------------------
# Histograms
# ------------------------------
plt.figure(figsize=(10,6))
plt.hist(question_word_counts, bins=50, color="skyblue", edgecolor="black")
plt.xlabel("Words per Question (title+body)")
plt.ylabel("Frequency")
plt.title("Distribution of Question Lengths (in words)")
plt.xlim(0, 500)  # limit to focus on most cases
plt.tight_layout()
plt.savefig("question_length_hist.png")
plt.show()

plt.figure(figsize=(10,6))
plt.hist(answer_word_counts, bins=50, color="lightgreen", edgecolor="black")
plt.xlabel("Words per Answer")
plt.ylabel("Frequency")
plt.title("Distribution of Answer Lengths (in words)")
plt.xlim(0, 500)
plt.tight_layout()
plt.savefig("answer_length_hist.png")
plt.show()
