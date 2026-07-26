import json

from pydantic import BaseModel, Field

from typing import Literal

from typing import List

from langchain_core.messages import SystemMessage
from langchain_core.messages import HumanMessage

from rag.config import llm

from rag.prompts import PROMPT_TRIAJE


class TriajeOut(BaseModel):

    decision: Literal["AUTO_RESOLVER", "PEDIR_INFO"]

    urgencia: Literal["BAJA", "MEDIA", "ALTA"]

    campos_faltantes: List[str] = Field(default_factory=list)


def ejecutar_triaje(pregunta):

    respuesta = llm.invoke(

        [

            SystemMessage(content=PROMPT_TRIAJE),

            HumanMessage(content=pregunta)

        ]

    )

    texto = respuesta.content

    texto = texto.replace("```json", "")

    texto = texto.replace("```", "")

    texto = texto.strip()

    try:

        salida = TriajeOut.model_validate_json(texto)

        return salida.model_dump()

    except Exception:

        return {

            "decision": "PEDIR_INFO",

            "urgencia": "MEDIA",

            "campos_faltantes": [

                "No fue posible interpretar la respuesta del modelo."

            ],

        }