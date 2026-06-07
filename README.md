# ✨ 灵感火花：剧情与设定生成器

一个基于 Streamlit + DeepSeek API 的 AI 同人剧情/游戏设定生成器。

## 本地运行

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 配置 API Key
cp .env.example .env
# 编辑 .env 文件，填入你的 DeepSeek API Key

# 3. 启动应用
streamlit run app.py
```

## 部署到 Streamlit Cloud

在 Streamlit Cloud 的 Settings → Secrets 中添加：

```
DEEPSEEK_API_KEY = "你的Key"
```
