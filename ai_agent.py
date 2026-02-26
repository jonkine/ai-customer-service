from openai import OpenAI
from config import ZHIPU_API_KEY, ZHIPU_BASE_URL, ZHIPU_MODEL
from search_tool import SearchTool

class CustomerServiceAgent:
    def __init__(self):
        # 使用 OpenAI SDK 调用智谱 API（兼容模式）
        self.client = OpenAI(
            api_key=ZHIPU_API_KEY,
            base_url=ZHIPU_BASE_URL
        )
        self.search_tool = SearchTool()
        self.system_prompt = """你是一位专业的电商智能客服助手，擅长：
1. 商品咨询（价格、规格、库存）
2. 订单服务（物流查询、修改订单）
3. 售后服务（退换货、退款）
语气友好、耐心、专业，适当使用 emoji。"""

    def should_search(self, user_message):
        keywords = ['价格', '多少钱', '怎么样', '评价', '推荐', 'iPhone', '手机']
        return any(k in user_message for k in keywords)
    
    def reply(self, user_message, history=None):
        messages = [{"role": "system", "content": self.system_prompt}]
        
        if history:
            messages.extend(history)
        
        if self.should_search(user_message):
            print("🔍 正在搜索...")
            search_result = self.search_tool.search(user_message)
            messages.append({"role": "system", "content": f"搜索结果：{search_result}"})
        
        messages.append({"role": "user", "content": user_message})
        
        try:
            response = self.client.chat.completions.create(
                model=ZHIPU_MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=1024
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"出错：{str(e)}"
    
    def chat(self):
        print("🤖 AI 客服已启动！输入'退出'结束\n")
        history = []
        
        while True:
            user_input = input("客户: ").strip()
            if user_input.lower() in ['退出', 'quit']:
                print("👋 再见！")
                break
            
            reply = self.reply(user_input, history)
            print(f"客服: {reply}\n")
            
            history.extend([
                {"role": "user", "content": user_input},
                {"role": "assistant", "content": reply}
            ])
            history = history[-20:]

if __name__ == "__main__":
    agent = CustomerServiceAgent()
    agent.chat()
