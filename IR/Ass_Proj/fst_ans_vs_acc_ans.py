import xml.etree.ElementTree as ET
from collections import defaultdict

file = "Posts.xml"

# Store questions with accepted answer
accepted_answer_map = {}   # {question_id: accepted_answer_id}
answers_map = defaultdict(list)  # {question_id: [(answer_id, score, creation_date)]}

for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row":
        post_type = elem.attrib.get("PostTypeId")

        if post_type == "1":  # Question
            qid = elem.attrib.get("Id")
            accepted_id = elem.attrib.get("AcceptedAnswerId")
            if accepted_id:
                accepted_answer_map[qid] = accepted_id

        elif post_type == "2":  # Answer
            aid = elem.attrib.get("Id")
            parent_id = elem.attrib.get("ParentId")
            score = int(elem.attrib.get("Score", "0"))
            creation = elem.attrib.get("CreationDate", "")
            if parent_id:
                answers_map[parent_id].append((aid, score, creation))

    elem.clear()

# ------------------------------
# Analysis
# ------------------------------
accepted_as_first = 0
total_with_accepted = 0
higher_score_exists = 0

for qid, accepted_id in accepted_answer_map.items():
    if qid in answers_map:
        total_with_accepted += 1
        answers = sorted(answers_map[qid], key=lambda x: x[2])  # sort by creation date
        first_answer = answers[0][0]

        # Check if accepted = first
        if accepted_id == first_answer:
            accepted_as_first += 1

        # Compare scores
        accepted_score = next((s for (aid, s, _) in answers if aid == accepted_id), 0)
        if any(s > accepted_score for (aid, s, _) in answers if aid != accepted_id):
            higher_score_exists += 1

# ------------------------------
# Results
# ------------------------------
print("\n=== Step 3.6: Accepted Answer Analysis ===")
print(f"Total Questions with Accepted Answers: {total_with_accepted}")
print(f"Accepted Answer was First Answer: {accepted_as_first} ({(accepted_as_first/total_with_accepted)*100:.2f}%)")
print(f"Accepted Answer NOT highest scored: {higher_score_exists} ({(higher_score_exists/total_with_accepted)*100:.2f}%)")
