import xml.etree.ElementTree as ET
import statistics

file = "Posts.xml"   # full dataset

# Storage
answers_per_question = {}
accepted_answers = set()
question_ids = set()

for event, elem in ET.iterparse(file, events=("end",)):
    if elem.tag == "row":
        post_type = elem.attrib.get("PostTypeId")
        post_id = elem.attrib.get("Id")

        if post_type == "1":  # Question
            qid = post_id
            question_ids.add(qid)

            # Track accepted answer
            accepted_id = elem.attrib.get("AcceptedAnswerId")
            if accepted_id:
                accepted_answers.add(qid)

        elif post_type == "2":  # Answer
            parent_id = elem.attrib.get("ParentId")
            if parent_id:
                answers_per_question[parent_id] = answers_per_question.get(parent_id, 0) + 1

    elem.clear()

# ------------------------------
# Stats
# ------------------------------
all_answers_counts = list(answers_per_question.values())

avg_answers = statistics.mean(all_answers_counts) if all_answers_counts else 0
unanswered = len(question_ids - set(answers_per_question.keys()))
with_accepted = len(accepted_answers)

print("\n=== Step 3.4: Answers per Question ===")
print(f"Total Questions: {len(question_ids)}")
print(f"Average Answers per Question: {avg_answers:.2f}")
print(f"Unanswered Questions: {unanswered}")
print(f"Questions with Accepted Answers: {with_accepted}")
