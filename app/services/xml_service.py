import xml.etree.ElementTree as ET


def xml_a_json(xml_data):

    root = ET.fromstring(xml_data)

    datos = {}

    for hijo in root:

        datos[hijo.tag] = hijo.text

    return datos