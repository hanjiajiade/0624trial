# 对话备份功能

## 自动备份配置

已开启实时备份功能，对话将自动保存到：
`E:\Alacritty\.opencode\backups\对话日志\`

## 备份规则

- ✅ **新对话开始时**：自动创建备份文件
- ✅ **对话结束时**：自动保存完整对话
- ✅ **格式**：Markdown 文件
- ✅ **命名规则**：`对话_{chatId}_{日期时间}.md`

## 备份脚本位置

- 备份脚本：`.opencode\backup-conversations.ps1`
- 配置：`.opencode\backup-settings.json`

## 手动备份命令

```powershell
# 备份当前对话
.\.opencode\backup-conversations.ps1 -ChatId "chat_123" -MessagesJson '[{"role":"user","content":"..."},{"role":"assistant","content":"..."}]'
```

## 查看备份

备份文件会保存在 `E:\Alacritty\.opencode\backups\对话日志\` 目录下，可以用任意文本编辑器打开。

## 注意事项

1. 备份不会影响对话性能
2. 自动创建备份目录
3. 支持无限历史（可配置最大数量）
4. 文件编码：UTF-8
