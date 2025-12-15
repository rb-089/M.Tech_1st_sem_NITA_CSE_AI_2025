import xml.etree.ElementTree as ET
import re
import string
from collections import Counter
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import nltk
from nltk.corpus import stopwords

# Download stopwords (first run only)
nltk.download("stopwords")

file = "Posts.xml"   # full dataset

# ------------------------------
# 1. Extract Questions (stream parsing)
# ------------------------------
questions_text = []

for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row" and elem.attrib.get("PostTypeId") == "1":  # Only questions
        title = elem.attrib.get("Title", "")
        body = elem.attrib.get("Body", "")
        # Remove HTML tags
        body = re.sub(r"<.*?>", " ", body)
        questions_text.append(title + " " + body)
    elem.clear()  # free memory

all_text = " ".join(questions_text)

# ------------------------------
# 2. Preprocessing
# ------------------------------
def preprocess(text, remove_stopwords=False):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)  # remove URLs
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()
    if remove_stopwords:
        stop_words = set(stopwords.words("english"))
        words = [w for w in words if w not in stop_words]
    return words

words_with_sw = preprocess(all_text, remove_stopwords=False)
words_no_sw = preprocess(all_text, remove_stopwords=True)

# ------------------------------
# 3. Word Clouds
# ------------------------------
def generate_wordcloud(words, title, filename):
    wc = WordCloud(width=800, height=400, background_color="white").generate(" ".join(words))
    plt.figure(figsize=(10,5))
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.title(title, fontsize=16)
    plt.savefig(filename)
    plt.show()

generate_wordcloud(words_with_sw, "Word Cloud (with Stopwords)", "wordcloud_with_stopwords.png")
generate_wordcloud(words_no_sw, "Word Cloud (without Stopwords)", "wordcloud_without_stopwords.png")

# ------------------------------
# 4. Zipf’s Law
# ------------------------------
word_counts = Counter(words_no_sw)
sorted_counts = sorted(word_counts.values(), reverse=True)

plt.figure(figsize=(8,6))
plt.loglog(range(1, len(sorted_counts)+1), sorted_counts)
plt.xlabel("Rank (log scale)")
plt.ylabel("Frequency (log scale)")
plt.title("Zipf’s Law on Super User Questions")
plt.savefig("zipf_plot.png")
plt.show()
