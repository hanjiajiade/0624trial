# 自动对话备份系统

param(
    [string]$Mode = "auto",
    [string]$ChatId = $(New-Guid),
    [string]$BackupDir = "E:\Alacritty\.opencode\backups\对话日志"
)

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  OpenCode 对话自动备份系统" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan

# 配置
$ConfigPath = "E:\Alacritty\.opencode\backup-settings.json"
$ScriptPath = "E:\Alacritty\.opencode\auto-backup.ps1"
$LogPath = "E:\Alacritty\.opencode\backup-log.txt"

# 读取配置
if (Test-Path $ConfigPath) {
    $Config = Get-Content $ConfigPath | ConvertFrom-Json
    $Enabled = $Config.backupEnabled
    $Format = $Config.backupFormat
    $MaxHistory = $Config.maxHistorySize
} else {
    $Enabled = $true
    $Format = "markdown"
    $MaxHistory = 1000
}

Write-Host ""
Write-Host "配置状态：$($if($Enabled){'✅ 已启用'}else{'❌ 已禁用'})" -ForegroundColor $(if($Enabled){"Green"}else{"Red"})
Write-Host "备份目录：$BackupDir" -ForegroundColor Gray
Write-Host "最大历史：$MaxHistory 条对话" -ForegroundColor Gray
Write-Host ""

# 创建备份目录
if (-not (Test-Path $BackupDir)) {
    New-Item -ItemType Directory -Path $BackupDir -Force | Out-Null
    Write-Host "📁 创建备份目录：$BackupDir" -ForegroundColor Yellow
}

# 记录日志
function Write-Log {
    param([string]$Message, [string]$Level = "INFO")
    $Timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $LogEntry = "[$Timestamp] [$Level] $Message"
    Add-Content -Path $LogPath -Value $LogEntry
    if ($Level -eq "ERROR") {
        Write-Host "❌ $Message" -ForegroundColor Red
    } elseif ($Level -eq "WARN") {
        Write-Host "⚠️  $Message" -ForegroundColor Yellow
    } else {
        Write-Host "ℹ️  $Message" -ForegroundColor Gray
    }
}

# 清理旧备份
function Cleanup-OldBackups {
    Write-Log "开始清理旧备份..."
    $Files = Get-ChildItem -Path $BackupDir -Filter "对话_*.md" | Sort-Object LastWriteTime -Descending
    
    if ($Files.Count -gt $MaxHistory) {
        $ToDelete = $Files | Select-Object -Skip $MaxHistory
        foreach ($File in $ToDelete) {
            Remove-Item -Path $File.FullName -Force
            Write-Log "删除旧备份：$($File.Name)" "INFO"
        }
        Write-Log "已删除 $($ToDelete.Count) 个旧备份文件"
    }
}

# 自动备份模式
if ($Mode -eq "auto" -or $Mode -eq "background") {
    Write-Host "🔄 自动备份模式启动..." -ForegroundColor Cyan
    
    # 创建守护进程文件
    $GuardFile = "E:\Alacritty\.opencode\.backup-guard.json"
    $GuardData = @{
        LastRun = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss")
        Status = "running"
        ChatId = $ChatId
    }
    $GuardData | ConvertTo-Json | Set-Content $GuardFile
    
    # 检查是否有新的对话文件
    $CurrentChat = "E:\Alacritty\.opencode\current-chat.tmp"
    
    while ($true) {
        if (Test-Path $CurrentChat) {
            $Content = Get-Content $CurrentChat -Raw
            $Data = $Content | ConvertFrom-Json
            
            # 生成备份文件
            $FileName = "对话_$($ChatId)_$(Get-Date -Format 'yyyyMMdd_HHmmss').md"
            $FilePath = Join-Path $BackupDir $FileName
            
            $Markdown = @"
# 对话日志
创建时间：$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
对话 ID: $($ChatId)

---

## 对话内容

$($Data.messages | ForEach-Object { "### [$($_.role)]`n`n$($_.content)`n" })

---

*备份时间：$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')*
"@
            
            $Markdown | Out-File -FilePath $FilePath -Encoding utf8 -Force
            Write-Log "备份完成：$($FileName)" "INFO"
            
            # 清空临时文件
            Remove-Item -Path $CurrentChat -Force
            
            # 清理旧备份
            Cleanup-OldBackups
        }
        
        Start-Sleep -Seconds 10
    }
}

# 手动备份模式
if ($Mode -eq "manual" -or $Mode -eq "once") {
    Write-Host "📦 手动备份模式..." -ForegroundColor Cyan
    
    # 读取当前对话
    $CurrentChat = "E:\Alacritty\.opencode\current-chat.tmp"
    
    if (-not (Test-Path $CurrentChat)) {
        Write-Log "未找到对话文件，请先在对话中调用备份接口" "ERROR"
        exit 1
    }
    
    # 生成备份
    $Content = Get-Content $CurrentChat -Raw
    $Data = $Content | ConvertFrom-Json
    
    $FileName = "对话_$($ChatId)_$(Get-Date -Format 'yyyyMMdd_HHmmss').md"
    $FilePath = Join-Path $BackupDir $FileName
    
    $Markdown = @"
# 对话日志
创建时间：$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
对话 ID: $($ChatId)

---

## 对话内容

$($Data.messages | ForEach-Object { "### [$($_.role)]`n`n$($_.content)`n" })

---

*备份时间：$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')*
"@
    
    $Markdown | Out-File -FilePath $FilePath -Encoding utf8 -Force
    Write-Log "备份完成：$FilePath"
    
    # 清空临时文件
    Remove-Item -Path $CurrentChat -Force
    
    # 清理旧备份
    Cleanup-OldBackups
    
    Write-Host ""
    Write-Host "✅ 备份成功！" -ForegroundColor Green
    Write-Host "文件位置：$FilePath" -ForegroundColor Cyan
}

# 查看备份列表
if ($Mode -eq "list") {
    Write-Host "📋 备份列表：" -ForegroundColor Cyan
    $Files = Get-ChildItem -Path $BackupDir -Filter "对话_*.md" | Sort-Object LastWriteTime -Descending
    
    if ($Files.Count -eq 0) {
        Write-Host "暂无备份文件" -ForegroundColor Yellow
    } else {
        foreach ($File in $Files | Select-Object -First 20) {
            $Size = [math]::Round($File.Length / 1KB, 2)
            Write-Host "$($File.Name) ($($File.LastWriteTime)) - ${Size}KB" -ForegroundColor Gray
        }
        if ($Files.Count -gt 20) {
            Write-Host " ... 还有 $($Files.Count - 20) 个文件" -ForegroundColor Yellow
        }
    }
}

# 显示统计信息
if ($Mode -eq "stats") {
    $TotalFiles = (Get-ChildItem -Path $BackupDir -Filter "对话_*.md").Count
    $TotalSize = (Get-ChildItem -Path $BackupDir -Filter "对话_*.md" | Measure-Object -Property Length -Sum).Sum
    $TotalSizeMB = [math]::Round($TotalSize / 1MB, 2)
    
    Write-Host "📊 备份统计：" -ForegroundColor Cyan
    Write-Host "  总备份数：$TotalFiles"
    Write-Host "  总大小：${TotalSizeMB}MB"
    
    $Oldest = (Get-ChildItem -Path $BackupDir -Filter "对话_*.md" | Sort-Object LastWriteTime).First().Name
    $Latest = (Get-ChildItem -Path $BackupDir -Filter "对话_*.md" | Sort-Object LastWriteTime -Descending).First().Name
    
    if ($Oldest -and $Latest) {
        Write-Host "  最早备份：$Oldest"
        Write-Host "  最新备份：$Latest"
    }
}

# 删除指定备份
if ($Mode -eq "delete" -and $args[0]) {
    $FileName = $args[0]
    $FilePath = Join-Path $BackupDir $FileName
    
    if (Test-Path $FilePath) {
        Remove-Item -Path $FilePath -Force
        Write-Log "已删除备份：$FileName"
        Write-Host "✅ 已删除：$FileName" -ForegroundColor Green
    } else {
        Write-Log "未找到备份文件：$FileName" "ERROR"
        Write-Host "❌ 未找到文件：$FileName" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
