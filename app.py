import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# 自动加载 .env 文件中的环境变量（本地开发用）
load_dotenv()

# ============================================================
# 任务 1：侧边栏文件上传与状态管理
# ============================================================
st.sidebar.title("📂 参考资料")

uploaded_file = st.sidebar.file_uploader(
    "上传 .txt 参考文件（可选）",
    type=["txt"],
    help="上传后 AI 将严格基于你的参考资料进行创作。清空文件则恢复默认模式。",
)

# 初始化 session_state
if "reference_text" not in st.session_state:
    st.session_state.reference_text = None

if uploaded_file is not None:
    # 读取文件内容，替换 session_state 中的旧内容
    content = uploaded_file.getvalue().decode("utf-8")
    st.session_state.reference_text = content
    st.sidebar.success(f"✅ 已加载参考资料（{len(content)} 字）")
else:
    # 用户清空 / 删除文件 → 清空参考资料
    st.session_state.reference_text = None


# ============================================================
# 任务 3：流式输出生成器
# ============================================================
def stream_generator(response):
    """遍历 DeepSeek 流式响应，逐块 yield token。
    必须检查 delta.content 以避免结束标记等空块导致崩溃。"""
    for chunk in response:
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content


# ============================================================
# API Key 获取
# ============================================================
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


# ============================================================
# 1. 网页的标题和说明
# ============================================================
st.title("✨ 灵感火花：剧情与设定生成器")
st.markdown("不管是《尘白禁区》的海姆达尔部队日常，还是类似《诡秘之主》中魔女途径的同人设定，输入关键词，AI立刻为你扩写！")

# 2. 接收用户输入的输入框
user_input = st.text_input("请输入你想写的角色、世界观或剧情大纲：")

# 3. 检查 API Key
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

            # ============================================================
            # 任务 2：动态 System Prompt（只替换不追加，防止 Token 滚雪球）
            # ============================================================
            if st.session_state.reference_text:
                system_content = (
                    "你是资深轻小说作家和游戏剧情策划。"
                    "请严格基于以下参考资料回答或生成设定：\n\n"
                    f"{st.session_state.reference_text}"
                )
            else:
                system_content = (
                    "你是一个资深的轻小说作家和游戏剧情策划，文笔细腻，"
                    "擅长创作各种同人故事或游戏设定。请用Markdown格式输出。"
                )

            messages = [
                {"role": "system", "content": system_content},
                {"role": "user", "content": f"请根据以下提示写一段500字左右的剧情或设定：{user_input}"}
            ]

            # ---- 流式调用 ----
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=messages,
                stream=True,
            )

            # ---- 打字机效果输出 ----
            st.success("生成完毕！")
            st.write_stream(stream_generator(response))

        except Exception as e:
            st.error(f"调用失败，出错了：{e}")
