# ✨ 灵感火花：剧情与设定生成器

基于 Streamlit + DeepSeek API 的 AI 同人剧情 / 游戏设定生成器。输入关键词，AI 为你扩写约 500 字中文内容，支持打字机流式输出。

## 项目结构

```
├── app.py                 # 主程序（Streamlit 应用）
├── test_deepseek_api.py   # API 连通性测试脚本
├── requirements.txt       # 项目依赖
├── .env.example           # API Key 配置模板
├── 上传示例.txt            # 测试用参考文件（龙傲天 × 龙傲雪）
└── README.md
```

## 功能

- 🎯 **关键词生成**：输入角色、世界观或剧情大纲，AI 自动扩写
- 📂 **参考资料上传**：支持上传 `.txt` 文件，AI 将严格基于你的设定创作
- ⌨️ **打字机效果**：流式输出，逐字显示，沉浸感拉满
- 🎨 **Markdown 格式**：生成的剧情 / 设定自带排版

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

## 运行测试

```bash
# 测试 DeepSeek API 是否连通
python test_deepseek_api.py

# 预期输出：
# ✅ 断言1通过：HTTP 200
# ✅ 断言2通过：你好
```

## 部署到 Streamlit Cloud

在 Streamlit Cloud 的 Settings → Secrets 中添加：

```
DEEPSEEK_API_KEY = "你的Key"
```

> **安全提醒**：API Key 写在 `.env` 文件中，该文件已被 `.gitignore` 忽略，不会被提交到 Git。切勿在代码中硬编码 Key。
