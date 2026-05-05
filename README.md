# DeepSeek Balance

实时查看 DeepSeek API 余额的 Claude Code 插件。终端状态栏常驻显示，同时支持飞书机器人推送。

## 效果

- **终端**：Claude Code 状态栏常驻显示 `DeepSeek ¥51.54`
- **飞书**：每次对话后机器人自动推送余额消息

## 架构

```
每次工具调用后
    ↓
PostToolUse Hook → balance.py fetch → DeepSeek API → 缓存文件
                                                            ↓
                    StatusLine ← balance.py show ←─────────┘  → 终端状态栏
                    Stop Hook  → balance.py notify → lark-cli → 飞书机器人
```

## 安装

### 前置依赖

- Python 3.7+
- Claude Code
- （可选）[lark-cli](https://www.npmjs.com/package/lark-cli) — 飞书推送需要

### 步骤

1. 克隆仓库或复制 `balance.py` 到本地目录
2. 在 `~/.claude/settings.json` 中添加配置（见下方）
3. 重启 Claude Code

## 配置

在 `~/.claude/settings.json` 中添加以下三项：

```json
{
  "statusLine": {
    "type": "command",
    "command": "python \"<路径>/balance.py\" show"
  },
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "*",
        "hooks": [
          {
            "type": "command",
            "command": "python \"<路径>/balance.py\" fetch"
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python \"<路径>/balance.py\" notify"
          }
        ]
      }
    ]
  }
}
```

- `statusLine`：状态栏定时调用 `show`，读取缓存显示余额
- `PostToolUse`：每次工具调用后触发 `fetch`，从 DeepSeek API 拉取最新余额
- `Stop`：每轮对话结束后触发 `notify`，通过飞书机器人推送余额（无飞书需求可省略）

## 环境变量

脚本自动读取 Claude Code 中配置的 `ANTHROPIC_AUTH_TOKEN` 环境变量作为 API Key。无需额外配置。

## 使用

```bash
# 拉取余额（写入缓存）
python balance.py fetch

# 终端显示余额
python balance.py show

# 飞书推送余额
python balance.py notify
```

## 飞书集成

如需飞书推送功能：

1. 安装并登录 lark-cli：
   ```bash
   npm install -g lark-cli
   lark-cli auth login
   ```

2. 在 `balance.py` 的 `notify()` 函数中，将 `--user-id` 改为你的飞书 open_id

3. 配置 `Stop` hook（见上方配置章节）

## 缓存

余额数据缓存在 `~/.claude/cache/deepseek_balance.json`，有效期 600 秒。超时后缓存仍可用，状态栏会显示 `(?)` 标记。

## API

余额查询接口 `GET https://api.deepseek.com/user/balance`，免费调用，不消耗 API token。

## License

MIT
