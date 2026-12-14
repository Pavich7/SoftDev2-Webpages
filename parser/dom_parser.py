import xml.etree.ElementTree as ET

root = ET.parse('about.xml').getroot()

print(root.find('name').text)
print(root.find('details/hobby').text)
print(root.find('details/movie').text)
print(root.find('details/music').text)