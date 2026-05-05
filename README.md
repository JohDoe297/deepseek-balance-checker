# DeepSeek API 余额查看插件

实时查看 DeepSeek API 余额的 Claude Code 插件。

## 安装

1. 将 `balance.py` 放到合适的目录
2. 在 Claude Code 中配置以下权限（`.claude/settings.local.json`）：

```json
{
  "permissions": {
    "allow": [
      "Bash(rm -f ~/.claude/cache/deepseek_balance.json)",
      "Bash(python \"<path>\\\\balance.py\" show)",
      "Bash(echo \"exit: $?\")"
    ]
  }
}
```

3. 设置环境变量 `ANTHROPIC_AUTH_TOKEN` 为你的 DeepSeek API Key

## 使用

- 获取余额：`python balance.py fetch`
- 查看余额：`python balance.py show`

缓存有效期 600 秒。
