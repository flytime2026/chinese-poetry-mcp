# 🏮 Chinese Poetry MCP Server

中文诗词 MCP 服务器 — 23 首经典唐诗宋词，可作为 AI 助手（Claude、Dify、CowAgent、FastGPT）的工具使用。

## ✨ 功能

| 工具 | 说明 |
|------|------|
| `search_poems(keyword, author, tag, dynasty)` | 按关键词、作者、标签、朝代搜索诗词 |
| `get_poem(poem_id, title)` | 获取完整诗词文本 |
| `random_poem()` | 随机展示一首诗 |
| `list_authors()` | 列出所有诗人及其作品数 |
| `list_tags()` | 列出所有主题标签 |
| `poem_of_the_day()` | 每日一首精选诗词 |

## 🚀 快速开始

```bash
pip install mcp
python server.py
```

### 在 Claude Desktop 中使用

编辑 `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "chinese-poetry": {
      "command": "python",
      "args": ["/path/to/server.py"]
    }
  }
}
```

## 📚 收录诗人

李白、杜甫、白居易、王维、苏轼、杜牧、王之涣、孟浩然、柳宗元、孟郊、李绅、张九龄、张继、刘禹锡、王翰、王昌龄

## 📄 License

MIT
