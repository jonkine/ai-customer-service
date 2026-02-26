import requests
from config import SERPER_API_KEY

class SearchTool:
    def __init__(self):
        self.api_key = SERPER_API_KEY
        self.url = "https://google.serper.dev/search"
    
    def search(self, query, num_results=5):
        if not self.api_key:
            return "搜索功能未配置"
        
        headers = {
            'X-API-KEY': self.api_key,
            'Content-Type': 'application/json'
        }
        
        payload = {
            'q': query,
            'num': num_results
        }
        
        try:
            response = requests.post(
                self.url, 
                headers=headers, 
                json=payload,
                timeout=10
            )
            data = response.json()
            
            results = []
            
            if 'answerBox' in data:
                answer = data['answerBox'].get('answer', '') or data['answerBox'].get('snippet', '')
                if answer:
                    results.append(f"直接答案: {answer}")
            
            for item in data.get('organic', [])[:num_results]:
                title = item.get('title', '')
                snippet = item.get('snippet', '')
                results.append(f"{title}\n{snippet}")
            
            return "\n\n".join(results) if results else "未找到相关结果"
            
        except Exception as e:
            return f"搜索出错: {str(e)}"
