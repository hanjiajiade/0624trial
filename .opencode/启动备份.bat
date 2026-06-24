# 快速启动 - 自动备份

## 3 步启动

### 步骤 1：打开 PowerShell
在 `E:\Alacritty` 目录下打开 PowerShell

### 步骤 2：运行启动命令
```powershell
.\.opencode\auto-backup.ps1 -Mode auto
```

### 步骤 3：开始对话
现在所有对话都会自动备份到 `E:\Alacritty\.opencode\backups\对话日志\`

---

## 常用命令

### 查看备份列表
```powershell
.\.opencode\auto-backup.ps1 -Mode list
```

### 查看统计信息
```powershell
.\.opencode\auto-backup.ps1 -Mode stats
```

### 手动备份
```powershell
.\.opencode\auto-backup.ps1 -Mode manual
```

### 停止备份
关闭运行此脚本的 PowerShell 窗口即可

---

## 备份位置
```
E:\Alacritty\.opencode\backups\对话日志\
```

文件格式：`对话_{chatId}_{日期时间}.md`

---

**守护进程已启动，对话将自动备份！** 🎉
