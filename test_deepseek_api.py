import os, requests  # os：读取操作系统的环境变量；requests：发送 HTTP 请求
from dotenv import load_dotenv  # 从 .env 文件里加载秘密配置（API Key）

load_dotenv()  # 把 .env 文件里的 DEEPSEEK_API_KEY 加载到环境变量中
API_KEY = os.environ.get("DEEPSEEK_API_KEY")  # 安全读取 Key，代码里不出现真实值
if not API_KEY:  # 没读到 Key 就直接退出，避免发一个无效请求
    print("❌ 未配置 DEEPSEEK_API_KEY，请在 .env 文件中设置"); exit(1)

# 拼装请求：URL（接口地址）、headers（身份认证）、body（对话内容）
url = "https://api.deepseek.com/chat/completions"  # DeepSeek 官方聊天接口
headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}  # 带上 Key 证明身份
body = {"model": "deepseek-chat", "messages": [{"role": "user", "content": "请只回复你好"}]}  # 给 AI 的一句话指令

try:  # 用 try 兜底，无论网络抽风还是接口报错，脚本都不会直接崩掉
    resp = requests.post(url, headers=headers, json=body, timeout=30)  # 发送 POST 请求，等最多 30 秒
    # 断言 1：HTTP 状态码 200 代表请求成功（非 200 说明 Key 错了、网络挂了等）
    print("✅ 断言1通过：HTTP 200" if resp.status_code == 200 else f"❌ 断言1失败：HTTP {resp.status_code}")

    reply = resp.json()["choices"][0]["message"]["content"]  # 从返回的 JSON 里一层层取出 AI 的回复文本
    # 断言 2：检查 AI 回复里是否包含我们要求的关键词"你好"
    print(f"✅ 断言2通过：{reply}" if "你好" in reply else f"❌ 断言2失败：{reply}")
except Exception as e:  # 一网打尽：超时、断网、返回格式异常等等
    print(f"❌ 请求失败：{e}")
