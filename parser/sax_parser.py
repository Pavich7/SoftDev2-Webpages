import xml.sax

class SimpleHandler(xml.sax.ContentHandler):
    def characters(self, content):
        if content.strip():
            print(content.strip())

xml.sax.parse('about.xml', SimpleHandler())