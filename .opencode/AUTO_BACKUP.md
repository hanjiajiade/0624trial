# 自动备份系统 - 使用说明

## 🚀 快速开始

### 1. 启动自动备份守护进程

打开 PowerShell，运行以下命令：

```powershell
.\.opencode\auto-backup.ps1 -Mode auto
```

后台守护进程会自动监听对话，每 10 秒检查一次并备份。

---

### 2. 手动备份

随时可以手动触发备份：

```powershell
.\.opencode\auto-backup.ps1 -Mode manual
```

---

### 3. 查看备份列表

```powershell
.\.opencode\auto-backup.ps1 -Mode list
```

---

### 4. 查看统计信息

```powershell
.\.opencode\auto-backup.ps1 -Mode stats
```

---

## 📁 文件结构

```
E:\Alacritty\.opencode/
├── auto-backup.ps1          # 主备份脚本
├── backup-settings.json     # 备份配置
├── backup-system.json       # 系统集成配置
├── BACKUP_GUIDE.md          # 备份指南
├── .backup-guard.json       # 守护进程状态
├── backup-log.txt           # 备份日志
└── backups/
    └── 对话日志/            # 备份文件目录
        ├── 对话_xxx_20260614_101500.md
        ├── 对话_xxx_20260614_102000.md
        └── ...
```

---

## 🔧 配置说明

编辑 `backup-settings.json` 修改配置：

```json
{
  "backupEnabled": true,        // 是否启用备份
  "backupPath": "E:\\...",       // 备份路径
  "backupFormat": "markdown",    // 备份格式
  "autoBackup": true,            // 是否自动备份
  "backupOnNewChat": true,       // 新对话时备份
  "backupOnEachMessage": false,  // 每条消息后备份
  "backupOnEndOfChat": true,     // 对话结束时备份
  "maxHistorySize": 1000         // 最大保留备份数
}
```

---

## 💡 使用技巧

### 1. 开机自动启动

创建计划任务或开机启动脚本：

```powershell
# 添加到启动文件夹
$source = "E:\Alacritty\.opencode\auto-backup.ps1"
$destination = "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\启动\OpenCode-Backup.lnk"
$WshShell = New-Object -ComObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut($destination)
$Shortcut.TargetPath = "powershell.exe"
$Shortcut.Arguments = "-NoProfile -ExecutionPolicy Bypass -File `"$source`" -Mode auto"
$Shortcut.WorkingDirectory = "E:\Alacritty\.opencode"
$Shortcut.Save()
```

---

### 2. 对话结束时自动备份

在对话中调用备份命令：

```
/backup
```

或

```
!backup
```

系统会自动触发备份脚本。

---

### 3. 定期清理

定期运行清理命令：

```powershell
.\.opencode\auto-backup.ps1 -Mode stats
```

查看备份占用空间，必要时手动删除。

---

## 🛠️ 常见问题

### Q: 备份不影响对话性能吗？
A: 不影响，备份是异步进行的，只在后台创建文件。

### Q: 如何停止自动备份？
A: 关闭运行备份脚本的 PowerShell 窗口即可。

### Q: 备份文件太大怎么办？
A: 在配置中设置 `maxHistorySize` 限制保留数量。

### Q: 如何查看备份内容？
A: 直接打开 `.md` 文件，支持任意 Markdown 编辑器。

---

## 🎯 下一步

1. 运行 `.opencode\auto-backup.ps1 -Mode auto` 启动守护进程
2. 正常进行对话
3. 使用 `.opencode\auto-backup.ps1 -Mode list` 查看备份
4. 定期使用 `stats` 命令检查备份情况

---

**备份已就绪，开始你的对话吧！** 🚀
