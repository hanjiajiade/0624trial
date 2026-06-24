# 对话备份脚本 - 自动备份 OpenCode 对话

param(
    [string]$ChatId,
    [string]$MessagesJson,
    [string]$BackupDir = "E:\Alacritty\.opencode\backups\对话日志"
)

# 确保备份目录存在
if (-not (Test-Path $BackupDir)) {
    New-Item -ItemType Directory -Path $BackupDir -Force | Out-Null
}

# 生成文件名
$fileName = "对话_$($ChatId)_$(Get-Date -Format 'yyyyMMdd_HHmmss').md"
$filePath = Join-Path $BackupDir $fileName

# 解析消息
$messages = $MessagesJson | ConvertFrom-Json

# 构建内容
$content = @"
# 对话日志
创建时间：$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
对话 ID: $ChatId

---

## 对话内容

"@

foreach ($msg in $messages) {
    $content += "`n**[$($msg.role)]** `n`n $($msg.content) `n"
}

$content += "`n---`n`n*备份时间：$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')*"

# 保存到文件
$content | Out-File -FilePath $filePath -Encoding utf8 -Force

Write-Host "✅ 备份已保存：$filePath" -ForegroundColor Green
