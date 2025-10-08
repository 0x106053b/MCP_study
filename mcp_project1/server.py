from fastmcp import FastMCP
from typing import List, Dict
import os
import urllib.request
import dotenv
import json

dotenv.load_dotenv()


mcp = FastMCP(name = "dataLoader")

# 네이버 Local 데이터 API를 활용하여 '네이버 플레이스' 정보를 불러오는 Tool
@mcp.tool
def naver_local_data(query : str) -> List[Dict]:
    """Load up-to-date local information based on query"""
    encText = urllib.parse.quote(query)
    url = f"https://openapi.naver.com/v1/search/local.json?query={encText}&display=5" 
    request = urllib.request.Request(url)
    request.add_header("X-Naver-Client-Id", os.getenv("NAVER_CLIENT_ID"))
    request.add_header("X-Naver-Client-Secret", os.getenv("NAVER_CLIENT_SECRET"))
    response = urllib.request.urlopen(request)
    rescode = response.getcode()
    if (rescode == 200):
        response_body = response.read().decode("utf-8")
        response_body = json.loads(response_body)
        return response_body["items"]
    else:
        return None
    

if __name__ == "__main__":
    mcp.run()