# CLAUDE.md

## 项目概述

灵感火花：剧情与设定生成器 — 基于 Streamlit + DeepSeek API 的 Web 应用。用户输入关键词（角色、世界观、剧情大纲），AI 生成约 500 字中文同人剧情或游戏设定。支持上传 `.txt` 参考文件约束创作方向，输出为打字机流式效果。

- **GitHub 仓库**: `susir1/my-ai-story-generator`
- **已部署**: Streamlit Cloud

## 文件结构

| 文件 | 说明 |
|---|---|
| `app.py` | 主程序，Streamlit 应用（核心业务代码） |
| `test_deepseek_api.py` | DeepSeek API 连通性测试脚本（requests 直连，不依赖 Streamlit） |
| `requirements.txt` | 依赖：`streamlit`, `openai`, `python-dotenv`（**绝不引入新依赖**） |
| `.env.example` | API Key 配置模板 |
| `.env` | 真实 API Key（被 .gitignore 忽略，不提交） |
| `.gitignore` | 忽略 `.env`, `.venv/`, `__pycache__/`, `.idea/` 等 |
| `README.md` | 使用说明 |
| `上传示例.txt` | 一个示例参考文件（男主龙傲天 × 女主龙傲雪），用于测试上传功能 |

### 注意：不要递归扫描全项目

`.venv/` 有 13000+ 个文件，`.git/` 也有很多。查文件时**始终排除这两个目录**，使用：
```powershell
Get-ChildItem -Path . -File -Exclude ".venv", ".git"
```
或限定 Glob 范围（如 `*.py` 而非 `**/*.py`），避免输出被淹没。

## 运行方式

```bash
# 本地运行（用 streamlit 命令，不是 python）
streamlit run app.py

# 安装依赖
pip install -r requirements.txt
```

PyCharm Run Configuration: Module name = `streamlit`, Parameters = `run app.py`.

```bash
# 运行 API 连通性测试
python test_deepseek_api.py
```

## 功能模块

### 1. 侧边栏文件上传（`session_state` 管理）

- `st.sidebar.file_uploader` 仅接受 `.txt` 格式
- 上传内容存入 `st.session_state.reference_text`
- 新文件 → 替换旧内容；清空文件 → 置 `None`

### 2. 动态 System Prompt（Token 控制）

- **无参考资料**: 使用默认 Prompt（轻小说作家 + Markdown 输出）
- **有参考资料**: System Prompt 替换为 `"严格基于以下参考资料...\n\n{文本}"`
- **关键约束**: 只替换 System Prompt，不向 messages 历史追加，防止上下文滚雪球

### 3. 流式输出（打字机效果）

- `stream_generator(response)` 生成器遍历 `chunk.choices[0].delta.content`
- 必须判空（结束标记块 `delta.content` 为 `None`）
- 前端通过 `st.write_stream()` 渲染打字机效果
- API 调用设置 `stream=True`

## 测试

### `test_deepseek_api.py` — API 连通性测试

独立的测试脚本，使用 `requests` 库直连 DeepSeek API，不依赖 Streamlit。

- **断言 1**: HTTP 状态码是否为 200
- **断言 2**: AI 回复是否包含预期关键词"你好"
- **异常捕获**: timeout、网络错误、JSON 解析失败等全部兜底
- **API Key**: 沿用 `app.py` 的安全方案 — `load_dotenv()` + `os.environ.get()`，绝不硬编码

```bash
python test_deepseek_api.py
# 预期输出：
# ✅ 断言1通过：HTTP 200
# ✅ 断言2通过：你好
```

## 技术架构

### API 调用
- **SDK**: `openai` 包（OpenAI 兼容接口）
- **Base URL**: `https://api.deepseek.com`
- **Model**: `deepseek-chat`
- **流式**: `stream=True` + `st.write_stream()`

### API Key 读取机制

```python
def _get_api_key():
    """按优先级获取 API Key：环境变量 > Streamlit Secrets"""
    key = os.environ.get("DEEPSEEK_API_KEY")
    if key:
        return key
    try:
        key = st.secrets.get("DEEPSEEK_API_KEY")
    except Exception:
        pass
    return key
```

- **本地**: `load_dotenv()` 从 `.env` 加载 → `os.environ.get()`
- **Streamlit Cloud**: Settings → Secrets 中配置 → `st.secrets.get()`
- **`try/except` 是必要的**: 直接用 `python app.py` 时 `st.secrets` 会崩溃

## 安全注意事项

- **永远不要在代码中硬编码 API Key**
- 旧 Key 已吊销，当前 Key 保存在 `.env` 文件中（不公开）
- GitHub 历史已用 `git push --force` 清理过旧 Key 的 commit
- `.env` 已在 `.gitignore` 中，不会被提交

## Git 历史

最近提交:
```
<待提交> 新增 test_deepseek_api.py：API 连通性测试脚本
dca625b 更新 app.py 并添加上传示例文件
ced7d52 初始化：AI 剧情与设定生成器
```
