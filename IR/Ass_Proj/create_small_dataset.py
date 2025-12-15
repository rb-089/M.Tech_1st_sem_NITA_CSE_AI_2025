import xml.etree.ElementTree as ET

input_file = "Posts.xml"      # your original 1.57 GB file
output_file = "Posts_small.xml"

count = 0
limit = 2000   # number of rows you want in sample

with open(output_file, "w", encoding="utf-8") as out:
    out.write('<?xml version="1.0" encoding="utf-8"?>\n<posts>\n')
    for event, elem in ET.iterparse(input_file, events=("end",)):
        if elem.tag == "row":
            out.write(ET.tostring(elem, encoding="unicode"))
            count += 1
            elem.clear()
        if count >= limit:
            break
    out.write("</posts>")

print(f"✅ Sample file created: {output_file} with {count} rows")
