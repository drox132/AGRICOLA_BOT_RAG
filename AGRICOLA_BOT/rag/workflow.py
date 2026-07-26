from typing import Optional
from typing import TypedDict

from langgraph.graph import END
from langgraph.graph import START
from langgraph.graph import StateGraph


class AgentState(TypedDict):

    pregunta: str

    triaje: dict

    respuesta: Optional[str]

    citaciones: Optional[list]

    rag_exito: bool

    accion_final: str


class Workflow:

    def __init__(self):

        self.workflow = StateGraph(AgentState)

    def agregar_nodos(

        self,

        nodo_triaje,

        nodo_rag,

        nodo_info,

        decision_triaje,

        decision_rag,

    ):

        self.workflow.add_node("triaje", nodo_triaje)

        self.workflow.add_node("rag", nodo_rag)

        self.workflow.add_node("pedir_info", nodo_info)

        self.workflow.add_edge(START, "triaje")

        self.workflow.add_conditional_edges(

            "triaje",

            decision_triaje,

            {

                "rag": "rag",

                "info": "pedir_info",

            },

        )

        self.workflow.add_conditional_edges(

            "rag",

            decision_rag,

            {

                "ok": END,

                "info": "pedir_info",

            },

        )

        self.workflow.add_edge(

            "pedir_info",

            END,

        )

        return self.workflow.compile()