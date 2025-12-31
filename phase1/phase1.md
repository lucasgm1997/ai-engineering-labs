# Fase 1: O Agente "Function Caller" (A Base)

O conceito mais fundamental da AI Engineering moderna não é o chat, é o uso de ferramentas (Tool Calling). O modelo deve saber quando falar e quando executar código.

## O Projeto

Um CLI que responde perguntas gerais, mas se você pedir algo matemático ou sobre o clima, ele executa uma função Python real.

## O que você vai aprender

- Como definir "Tools" (funções Python decoradas com @tool do LangChain)
- Como fazer o "binding" dessas tools no modelo (OpenAI ou Gemini)
- Como o LLM retorna um output estruturado para chamar a função

## Tech Stack

- Python
- LangChain Core

## Desafio

Crie uma ferramenta `get_current_weather(city: str)` e uma `multiply(a: int, b: int)`. Faça o bot responder: "Quanto é 50 vezes 3 em Paris?" (Ele deve chamar ambas as tools ou sequenciar o pensamento).
