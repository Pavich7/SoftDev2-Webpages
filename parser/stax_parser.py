import xml.etree.ElementTree as ET

for event, elem in ET.iterparse('about.xml'):
    if elem.text and elem.text.strip():
        print(elem.text.strip())