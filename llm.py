import os
from decimal import Decimal
from typing import Callable, cast
import json

import pandas as pd
from dotenv import load_dotenv
from openrouter import OpenRouter

from openrouter.components import (
    ChatFunctionToolFunctionTypedDict,
    ChatMessagesTypedDict,
)

from metrics import (
    receita_media_por_cliente,
    ticket_medio,
    taxa_cancelamento,
    pedidos_concluidos,
    receita_por_mes,
    produtos_vendidos,
    total_pedidos,
    receita_total,
    clientes_unicos,
    vendas_por_produto,
)

DEFAULT_MODEL = "~openai/gpt-mini-latest"
MAX_TOOL_ROUNDS = 3

TOOLS: list[ChatFunctionToolFunctionTypedDict] = [
    {
        "type": "function",
        "function": {
            "name": "sales_summary",
            "description": "Retorna os principais indicadores consolidados das vendas.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "monthly_revenue",
            "description": "Retorna a receita de pedidos concluídos agrupada por mês.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "cancellation_fee",
            "description": "Retorna a taxa de cancelamento dos pedidos, em percentual.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]

def execute_tool(name: str, df: pd.DataFrame) -> dict[str, object]:
    tools: dict[str, Callable[[], dict[str, object]]] = {
        "sales_summary": lambda: {
            "pedidos_concluidos": len(pedidos_concluidos(df)),
            "receita_total": float(receita_total(df)),
            "total_pedidos": total_pedidos(df),
            "produtos_vendidos": produtos_vendidos(df),
            "clientes_unicos": clientes_unicos(df),
            "ticket_medio": float(ticket_medio(df)),
            "taxa_cancelamento": taxa_cancelamento(df),
            
        },
        "monthly_revenue": lambda: {
            "receita_por_mes": receita_por_mes(df).to_dict(orient="records")
        },
        "taxa_cancelamento": lambda: {"taxa_cancelamento": taxa_cancelamento(df)},
    }
    tool = tools.get(name)
    return tool() if tool else {"error": f"Ferramenta desconhecida: {name}"}


def run_agent(client: OpenRouter, question: str, df: pd.DataFrame) -> str:
    messages: list[ChatMessagesTypedDict] = [
        {
            "role": "system",
            "content": (
                "Você é um agente de análise de vendas. Responda em português do Brasil, "
                "sem inventar dados. Use as ferramentas quando precisar de dados; elas são "
                "a única fonte permitida."
            ),
        },
        {"role": "user", "content": question},
    ]

    for _ in range(MAX_TOOL_ROUNDS):
        response = client.chat.send(
            model=os.getenv("OPENROUTER_MODEL", DEFAULT_MODEL),
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )
        message = response.choices[0].message
        tool_calls = message.tool_calls or []
        if not tool_calls:
            return (
                message.content
                if isinstance(message.content, str)
                else "O modelo não retornou uma resposta válida."
            )

        messages.append(
            cast(
                ChatMessagesTypedDict,
                cast(object, message.model_dump(exclude_none=True)),
            )
        )
        for tool_call in tool_calls:
            try:
                json.loads(tool_call.function.arguments)
            except json.JSONDecodeError:
                result = {"error": "Argumentos inválidos para a ferramenta."}
            else:
                result = execute_tool(tool_call.function.name, df)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(
                        result, ensure_ascii=False, default=_json_default
                    ),
                }
            )
    return "Não foi possível concluir a análise no número permitido de consultas."


def build_data_context(df: pd.DataFrame) -> dict[str, object]:
    receita_mes = receita_por_mes(df).to_dict(orient="records")
    produtos = vendas_por_produto(df).to_dict(orient="records")

    return {
        "pedidos_concluidos": len(pedidos_concluidos(df)),
        "receita_total": float(receita_total(df)),
        "total_pedidos": total_pedidos(df),
        "produtos_vendidos": produtos_vendidos(df),
        "clientes_unicos": clientes_unicos(df),
        "ticket_medio": float(ticket_medio(df)),
        "taxa_cancelamento": taxa_cancelamento(df),
        "receita_por_mes": receita_mes,
        "vendas_por_produto": produtos,
        "receita_media_por_cliente": float(receita_media_por_cliente(df)),
        
    }

def run_agent(client: OpenRouter, question: str, df: pd.DataFrame) -> str:
    messages: list[ChatMessagesTypedDict] = [
        {
            "role": "system",
            "content": (
                "Você é um agente de análise de vendas. Responda em português do Brasil, "
                "sem inventar dados. Use as ferramentas quando precisar de dados; elas são "
                "a única fonte permitida."
            ),
        },
        {"role": "user", "content": question},
    ]

    for _ in range(MAX_TOOL_ROUNDS):
        response = client.chat.send(
            model=os.getenv("OPENROUTER_MODEL", DEFAULT_MODEL),
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )
        message = response.choices[0].message
        tool_calls = message.tool_calls or []
        if not tool_calls:
            return (
                message.content
                if isinstance(message.content, str)
                else "O modelo não retornou uma resposta válida."
            )

        messages.append(
            cast(
                ChatMessagesTypedDict,
                cast(object, message.model_dump(exclude_none=True)),
            )
        )
        for tool_call in tool_calls:
            try:
                json.loads(tool_call.function.arguments)
            except json.JSONDecodeError:
                result = {"error": "Argumentos inválidos para a ferramenta."}
            else:
                result = execute_tool(tool_call.function.name, df)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(
                        result, ensure_ascii=False, default=_json_default
                    ),
                }
            )
    return "Não foi possível concluir a análise no número permitido de consultas."

def build_prompt(question: str, data_context: dict[str, object]) -> str:
    data = json.dumps(data_context, ensure_ascii=False, default=_json_default)
    return f"""You are a sales data assistant.
            Answer in Brazilian Portuguese, clearly and without inventing data.
            Use only the calculated data below. If it is not enough to answer, say that you do not know based on the provided data.

            Question: {question}
            Calculated data: {data}"""

def ask_openrouter(question, df) -> str:
    _ = load_dotenv()
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return "Defina OPENROUTER_API_KEY para conversar com os dados."

    try:
        with OpenRouter(api_key=api_key) as client:
            response =client.chat.send(
                model=os.getenv("OPENROUTER_MODEL", DEFAULT_MODEL),
                messages=[
                    {
                        "role":"user",
                        "content": build_prompt(question, build_data_context(df)),
                    }
                ],
            )
        content = response.choices[0].message.content
        if isinstance(content,str):
            return content
        return "O modelo nao retornou uma resposta valida. Tente Novamente"
    except Exception as exc:
        print(exc)
        return "Não foi possível conectar ao OpenRouter. Tente novamente."

def _json_default(value: object) -> str:
    if isinstance(value, Decimal):
        return str(value)
    raise TypeError(f"Unsupported value: {type(value).__name__}")