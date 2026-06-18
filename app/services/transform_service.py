import xml.etree.ElementTree as ET


def json_a_xml(lista_datos, raiz_nombre):

    root = ET.Element(
        raiz_nombre
    )

    for dato in lista_datos:

        nodo = ET.SubElement(
            root,
            "solicitud"
        )

        for clave, valor in dato.items():

            campo = ET.SubElement(
                nodo,
                clave
            )

            campo.text = str(valor)

    return ET.tostring(
        root,
        encoding="unicode"
    )