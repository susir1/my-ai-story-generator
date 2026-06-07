import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# 自动加载 .env 文件中的环境变量（本地开发用）
load_dotenv()

# 1. 网页的标题和说明
st.title("✨ 灵感火花：剧情与设定生成器")
st.markdown("不管是《尘白禁区》的海姆达尔部队日常，还是类似《诡秘之主》中魔女途径的同人设定，输入关键词，AI立刻为你扩写！")

# 2. 接收用户输入的输入框
user_input = st.text_input("请输入你想写的角色、世界观或剧情大纲：")

# 3. 从环境变量或 Streamlit Secrets 读取 API Key
# 本地开发：设环境变量或 .env 文件
# Streamlit Cloud：在 Settings → Secrets 中配置
def _get_api_key():
    """按优先级获取 API Key：环境变量 > Streamlit Secrets"""
    key = os.environ.get("DEEPSEEK_API_KEY")
    if key:
        return key
    # 只有在 Streamlit 正常运行时才尝试读取 secrets
    try:
        key = st.secrets.get("DEEPSEEK_API_KEY")
    except Exception:
        pass
    return key

API_KEY = _get_api_key()
if not API_KEY:
    st.error("未设置 DEEPSEEK_API_KEY，请参考 .env.example 文件进行配置。")
    st.stop()

# 4. 生成按钮
if st.button("开始生成"):
    if not user_input:
        st.warning("总得写点什么吧！")
    else:
        try:
            # 连接到 DeepSeek 的大模型
            client = OpenAI(api_key=API_KEY, base_url="https://api.deepseek.com")

            st.info("AI 正在疯狂码字中，请稍候...")

            # 设定 AI 的角色并发送请求
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system",
                     "content": "你是一个资深的轻小说作家和游戏剧情策划，文笔细腻，擅长创作各种同人故事或游戏设定。请用Markdown格式输出。"},
                    {"role": "user", "content": f"请根据以下提示写一段500字左右的剧情或设定：{user_input}"}
                ]
            )

            # 在网页上展示生成的文字
            st.success("生成完毕！")
            st.write(response.choices[0].message.content)

        except Exception as e:
            st.error(f"调用失败，出错了：{e}")
