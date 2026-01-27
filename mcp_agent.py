import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_ollama import ChatOllama
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import create_react_agent

from mcp_servers import MCP_SERVERS_CONFIG

async def main():
    model = ChatOllama(
        model='llama3.2',
        base_url='http://192.168.15.10:11434',  # Substitua pelo IP do seu host Windows
    )
    memory = MemorySaver()

    mpc_client = MultiServerMCPClient(MCP_SERVERS_CONFIG)
    all_tools = await mpc_client.get_tools()

    # Limita a 128 ferramentas (limite do Groq)
    tools = all_tools[:128]
    print(f"Total de ferramentas disponíveis: {len(all_tools)}")
    print(f"Ferramentas sendo usadas: {len(tools)}")

    system_message = '''
    Você é um analista de uma financeiro e deve utilizar
    suas ferramentas para responder o usuário.
    '''

    agent_executor = create_react_agent(
        model=model,
        tools=tools,
        prompt=system_message,
        checkpointer=memory,
    )

    config = {'configurable': {'thread_id': '1'}}

    while True:
        input_message = {
            'role': 'user',
            'content': input('Digite: '),
        }
        async for step in agent_executor.astream(
            {'messages': [input_message]}, config, stream_mode='values'
        ):
            step['messages'][-1].pretty_print()

asyncio.run(main())