import os

from dotenv import load_dotenv

load_dotenv()

SMITHERY_API_KEY = os.getenv('SMITHERY_API_KEY')

MCP_SERVERS_CONFIG = {
    # POR SMITHERY
    # 'finance': {
    #     'url': f'https://server.smithery.ai/@imbenrabi/financial-modeling-prep-mcp-server?api_key={SMITHERY_API_KEY}',
    #     'transport': 'streamable_http',
    # },
    # POR HTTP
    # 'yfinance': {
    #     'url': 'http://localhost:8001/mcp',
    #     'transport': 'streamable_http',
    # },
    # POR STDIO
    'yfinance': {
        'command': 'python',
        'args': ['/home/pasklan/mcp/mcp_server/main.py'],
        'transport': 'stdio',
    },
}
