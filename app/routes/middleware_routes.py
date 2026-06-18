from fastapi import APIRouter
from fastapi.responses import Response
from fastapi import Request

from app.services.xml_service import (
    xml_a_json
)

import requests

from app.services.transform_service import (
    json_a_xml
)

router = APIRouter()

API_JSON = "https://api-json-tutorias.onrender.com"

@router.get("/middleware/solicitudes/xml")
def solicitudes_xml():

    response = requests.get(
        f"{API_JSON}/solicitudes"
    )

    solicitudes = response.json()

    xml = json_a_xml(
        solicitudes,
        "solicitudes"
    )

    return Response(
        content=xml,
        media_type="application/xml"
    )

@router.post("/middleware/solicitudes")
async def crear_solicitud_xml(
    request: Request
):

    xml_data = await request.body()

    datos = xml_a_json(
        xml_data
    )

    datos["estudiante_id"] = int(
        datos["estudiante_id"]
    )
    
    datos["tutor_id"] = int(
        datos["tutor_id"]
    )

    response = requests.post(
        f"{API_JSON}/solicitudes",
        json=datos
    )

    return response.json()

@router.get("/middleware/prueba")
def prueba():

    xml = """
    <solicitud>
        <estudiante_id>1</estudiante_id>
        <pregunta>Que es Docker</pregunta>
    </solicitud>
    """

    datos = xml_a_json(xml)

    return datos

@router.get("/middleware/test-post")
def test_post():

    xml = """
    <solicitud>
        <estudiante_id>1</estudiante_id>
        <pregunta>Que es FastAPI</pregunta>
    </solicitud>
    """

    datos = xml_a_json(xml)

    datos["estudiante_id"] = int(
        datos["estudiante_id"]
    )

    response = requests.post(
        f"{API_JSON}/solicitudes",
        json=datos
    )

    return {
        "status_code": response.status_code,
        "texto": response.text
    }

@router.post("/middleware/respuestas")
def crear_respuesta(
    datos: dict
):

    response = requests.post(
        f"{API_JSON}/respuestas",
        json=datos
    )

    return {
        "status_code": response.status_code,
        "texto": response.text
    }

@router.get("/middleware/debug")
def debug():

    response = requests.get(
        f"{API_JSON}/solicitudes"
    )

    return {
        "status_code": response.status_code,
        "texto": response.text
    }

@router.get("/middleware/solicitudes/pendientes/xml")
def solicitudes_pendientes():

    response = requests.get(
        f"{API_JSON}/solicitudes"
    )

    solicitudes = response.json()

    pendientes = [
        s for s in solicitudes
        if s["estado"] == "PENDIENTE"
    ]

    xml = json_a_xml(
        pendientes,
        "solicitudes"
    )

    return Response(
        content=xml,
        media_type="application/xml"
    )

@router.get("/middleware/respuestas/xml")
def respuestas_xml():

    response = requests.get(
        f"{API_JSON}/respuestas"
    )

    respuestas = response.json()

    xml = json_a_xml(
        respuestas,
        "respuestas"
    )

    return Response(
        content=xml,
        media_type="application/xml"
    )

@router.get("/middleware/estudiantes/xml")
def estudiantes_xml():

    response = requests.get(
        f"{API_JSON}/estudiantes"
    )

    estudiantes = response.json()

    xml = json_a_xml(
        estudiantes,
        "estudiantes"
    )

    return Response(
        content=xml,
        media_type="application/xml"
    )

@router.get("/middleware/estudiantes/xml/{id}")
def estudiante_por_id(
    id: int
):

    response = requests.get(
        f"{API_JSON}/estudiantes/{id}"
    )

    estudiante = response.json()

    xml = json_a_xml(
        [estudiante],
        "estudiantes"
    )

    return Response(
        content=xml,
        media_type="application/xml"
    )

@router.post("/middleware/estudiantes")
async def crear_estudiante(
    request: Request
):

    xml_data = await request.body()

    datos = xml_a_json(
        xml_data
    )

    datos["programa_id"] = int(
        datos["programa_id"]
    )

    response = requests.post(
        f"{API_JSON}/estudiantes",
        json=datos
    )

    return response.json()

@router.put("/middleware/estudiantes/{id}")
async def actualizar_estudiante(
    id: int,
    request: Request
):

    xml_data = await request.body()

    datos = xml_a_json(
        xml_data
    )

    datos["programa_id"] = int(
        datos["programa_id"]
    )

    response = requests.put(
        f"{API_JSON}/estudiantes/{id}",
        json=datos
    )

    return response.json()

@router.delete("/middleware/estudiantes/{id}")
def eliminar_estudiante(
    id: int
):

    response = requests.delete(
        f"{API_JSON}/estudiantes/{id}"
    )

    return response.json()

@router.post("/middleware/login-tutor")
async def login_tutor(
    request: Request
):

    xml_data = await request.body()

    datos = xml_a_json(
        xml_data
    )

    response = requests.post(
        f"{API_JSON}/login/tutor",
        json=datos
    )

    return {
        "status": response.status_code,
        "texto": response.text
    }