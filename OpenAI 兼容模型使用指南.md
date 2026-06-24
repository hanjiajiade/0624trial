# OpenCode Agent 使用第三方 OpenAI 兼容模型完整指南

## 🎯 适用人群

- **新手小白**：没有任何 AI 开发经验
- **想要省钱的用户**：第三方便宜或免费的 OpenAI 兼容模型
- **想要体验新模型的用户**：试用各种最新模型

---

## 📋 目录

1. [什么是 OpenAI 兼容模型？](#什么是-openai-兼容模型)
2. [为什么使用第三方平台？](#为什么使用第三方平台)
3. [推荐的第三方平台](#推荐的第三方平台)
4. [获取 API Key](#获取-api-key)
5. [配置 OpenCode Agent](#配置-opencode-agent)
6. [常见错误处理](#常见错误处理)
7. [实战案例](#实战案例)

---

## 什么是 OpenAI 兼容模型？

### 通俗解释

想象一下：
- **OpenAI** 发明了"英语"（API 接口）
- **第三方平台** 学会了用同样的"英语"交流
- **你** 只需要学会说一次"英语"，就能和所有平台对话

### 技术说明

OpenAI 兼容模型指的是：**使用与 OpenAI API 相同的接口规范**，但由其他公司提供的 AI 模型服务。

这意味着：
- ✅ 代码不用改
- ✅ 配置很简单
- ✅ 可以自由选择平台

---

## 为什么使用第三方平台？

| 优势 | 说明 |
|------|------|
| 💰 **更便宜** | 价格通常是 OpenAI 的 1/5 ~ 1/10 |
| 🚀 **更新更快** | 最新模型（如 Qwen3.5）第一时间上线 |
| 🇨🇳 **更稳定** | 国内节点，速度快，不卡顿 |
| 🆓 **有免费额度** | 新用户可以免费试用 |
| 🔒 **数据隐私** | 数据不出国，更安全 |

---

## 推荐的第三方平台

### 1️⃣ 讯飞星辰（已配置示例）

**特点**：
- 科大讯飞出品，国内大厂
- 免费额度充足
- Qwen3.5 等最新模型第一时间上线

**配置信息**：
```
baseURL: https://maas-api.cn-huabei-1.xf-yun.com/v2
模型 ID: xopqwen35v35b (Qwen3.5-35B-A3B)
```

**官网**：https://cloud.xfyun.cn/services/maas

---

### 2️⃣ 硅基流动（SiliconFlow）

**特点**：
- 免费额度：每月 200 万 tokens
- 支持所有主流模型
- 速度快，稳定

**配置信息**：
```
baseURL: https://api.siliconflow.cn/v1
```

**官网**：https://siliconflow.cn

---

### 3️⃣ 智谱 AI（Zhipu）

**特点**：
- 智谱清言同一家
- 免费额度：每天一定额度
- GLM 系列模型独家

**配置信息**：
```
baseURL: https://open.bigmodel.cn/api/paas/v4
```

**官网**：https://www.zhipu.ai

---

### 4️⃣ 月之暗面（Moonshot）

**特点**：
- Kimi 智能助手背后
- 长上下文支持（200K tokens）
- 免费试用

**配置信息**：
```
baseURL: https://api.moonshot.cn/v1
```

**官网**：https://www.moonshot.cn

---

## 获取 API Key（详细步骤）

### 以讯飞星辰为例

#### 步骤 1：注册账号

1. 打开官网：https://cloud.xfyun.cn/
2. 点击"免费注册"
3. 用手机验证码注册

#### 步骤 2：实名认证

1. 登录后点击头像 → "账号管理"
2. 选择"实名认证"
3. 上传身份证或营业执照

#### 步骤 3：开通服务

1. 进入"用户中心" → "服务管理"
2. 找到"模型服务 API (MAAS)"
3. 点击"开通服务"

#### 步骤 4：获取 API Key

1. 进入"用户中心" → "API Key 管理"
2. 点击"创建新的 API Key"
3. 复制生成的 Key（类似：`xxxxx:yyyyy`）

#### 步骤 5：充值（可选）

- 新用户通常有免费额度
- 如需更多，进入"费用中心" → "充值"

---

## 配置 OpenCode Agent

### 方法一：直接修改配置文件（推荐新手）

#### 1. 找到配置文件

在你的项目根目录找到 `opencode.json` 文件

#### 2. 备份原文件

```bash
copy opencode.json opencode.json.backup
```

#### 3. 打开配置文件

用记事本或代码编辑器打开 `opencode.json`

#### 4. 替换为以下配置

```json
{
  "$schema": "https://opencode.ai/config.json",
  "model": "xopqwen35v35b",
  "provider": {
    "xfyun": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "讯飞星辰 Maas",
      "options": {
        "baseURL": "https://maas-api.cn-huabei-1.xf-yun.com/v2",
        "apiKey": "YOUR_API_KEY_HERE"
      },
      "models": {
        "xopqwen35v35b": {
          "name": "Qwen3.5-35B-A3B"
        }
      }
    }
  }
}
```

#### 5. 修改关键信息

将 `"apiKey": "YOUR_API_KEY_HERE"` 替换为你实际获取的 API Key

#### 6. 保存文件

按 `Ctrl + S` 保存

#### 7. 重启 OpenCode

关闭并重新打开终端，配置自动生效

---

### 方法二：使用配置模板

#### 讯飞星辰模板

```json
{
  "model": "xopqwen35v35b",
  "provider": {
    "xfyun": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "讯飞星辰 Maas",
      "options": {
        "baseURL": "https://maas-api.cn-huabei-1.xf-yun.com/v2",
        "apiKey": "你的 API_KEY"
      },
      "models": {
        "xopqwen35v35b": {
          "name": "Qwen3.5-35B-A3B"
        },
        "xopqwen35-72b": {
          "name": "Qwen3.5-72B"
        }
      }
    }
  }
}
```

#### 硅基流动模板

```json
{
  "model": "Qwen/Qwen2.5-72B-Instruct",
  "provider": {
    "siliconflow": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "硅基流动",
      "options": {
        "baseURL": "https://api.siliconflow.cn/v1",
        "apiKey": "你的 API_KEY"
      },
      "models": {
        "Qwen/Qwen2.5-72B-Instruct": {
          "name": "Qwen2.5-72B-Instruct"
        },
        "THUDM/glm-4-9b-chat": {
          "name": "GLM-4-9B"
        }
      }
    }
  }
}
```

#### 智谱 AI 模板

```json
{
  "model": "glm-4-plus",
  "provider": {
    "zhipu": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "智谱 AI",
      "options": {
        "baseURL": "https://open.bigmodel.cn/api/paas/v4",
        "apiKey": "你的 API_KEY"
      },
      "models": {
        "glm-4-plus": {
          "name": "GLM-4-Plus"
        },
        "glm-4": {
          "name": "GLM-4"
        },
        "glm-4-airx": {
          "name": "GLM-4-AirX"
        }
      }
    }
  }
}
```

---

## 配置文件详解

### 完整配置结构

```json
{
  "$schema": "https://opencode.ai/config.json",  // 配置规范（不用改）
  
  "model": "模型 ID",  // 指定要使用的模型
  
  "provider": {
    "平台标识": {  // 可以是任意名字，如 xfyun、siliconflow
      "npm": "@ai-sdk/openai-compatible",  // SDK 包名（所有 OpenAI 兼容平台都用这个）
      
      "name": "平台名称",  // 显示名称，方便识别
      
      "options": {
        "baseURL": "API 地址",  // 平台 API 端点
        "apiKey": "你的密钥"  // 你的 API Key
      },
      
      "models": {
        "模型 ID": {
          "name": "显示名称"  // 模型在界面上显示的名字
        }
      }
    }
  }
}
```

### 各字段说明

| 字段 | 必填 | 说明 | 示例 |
|------|------|------|------|
| `model` | ✅ | 当前使用的模型 ID | `"xopqwen35v35b"` |
| `provider` | ✅ | 平台配置对象 | 见下方 |
| `platform 标识` | ✅ | 你给平台起的名字 | `"xfyun"` |
| `npm` | ✅ | 使用的 SDK 包 | `"@ai-sdk/openai-compatible"` |
| `name` | ⭕ | 平台显示名称 | `"讯飞星辰 Maas"` |
| `options.baseURL` | ✅ | API 地址 | `"https://..."` |
| `options.apiKey` | ✅ | 你的 API 密钥 | `"xxxxx:yyyyy"` |
| `models` | ⭕ | 模型映射表 | 见下方 |

---

## 常见错误处理

### ❌ 错误 1：API Key 无效

**错误信息**：
```
Unauthorized: Invalid API Key
```

**解决方法**：
1. 检查 API Key 是否复制完整
2. 确认没有多余空格
3. 检查 API Key 是否过期

---

### ❌ 错误 2：无法连接到 API

**错误信息**：
```
Error: Network timeout
```

**解决方法**：
1. 检查网络连接
2. 确认 baseURL 地址正确
3. 尝试更换 DNS（114.114.114.114）

---

### ❌ 错误 3：模型不存在

**错误信息**：
```
Model not found: xxx
```

**解决方法**：
1. 检查 `model` 字段是否写错
2. 确认该模型在平台支持列表中
3. 查看平台的模型文档

---

### ❌ 错误 4：JSON 格式错误

**错误信息**：
```
Invalid JSON configuration
```

**解决方法**：
1. 使用在线 JSON 校验工具：https://jsonlint.com/
2. 检查是否有遗漏的逗号
3. 检查引号是否配对

---

## 实战案例

### 案例 1：配置讯飞星辰使用 Qwen3.5

**目标**：使用讯飞星辰的 Qwen3.5-35B 模型

**步骤**：
1. 在讯飞星辰注册账号
2. 获取 API Key
3. 复制下面的配置：

```json
{
  "model": "xopqwen35v35b",
  "provider": {
    "xfyun": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "讯飞星辰",
      "options": {
        "baseURL": "https://maas-api.cn-huabei-1.xf-yun.com/v2",
        "apiKey": "984b96c5fd0781e4081e2d1709be6cd0:ZjkwZWFlMTVlN2FkYzg4MTIzMzFmYTkz"
      },
      "models": {
        "xopqwen35v35b": {
          "name": "Qwen3.5-35B"
        }
      }
    }
  }
}
```

4. 保存并重启动 OpenCode

---

### 案例 2：多平台切换

**目标**：同时配置多个平台，方便切换

**配置**：

```json
{
  "model": "xopqwen35v35b",
  "providers": [
    {
      "id": "xfyun",
      "name": "讯飞星辰",
      "npm": "@ai-sdk/openai-compatible",
      "options": {
        "baseURL": "https://maas-api.cn-huabei-1.xf-yun.com/v2",
        "apiKey": "讯飞星辰的 API Key"
      }
    },
    {
      "id": "siliconflow",
      "name": "硅基流动",
      "npm": "@ai-sdk/openai-compatible",
      "options": {
        "baseURL": "https://api.siliconflow.cn/v1",
        "apiKey": "硅基流动的 API Key"
      }
    }
  ]
}
```

---

## 成本计算

### 讯飞星辰价格参考

| 模型 | 输入价格 | 输出价格 |
|------|---------|---------|
| Qwen3.5-35B | ¥1.0/百万 tokens | ¥2.0/百万 tokens |
| Qwen3.5-72B | ¥3.0/百万 tokens | ¥6.0/百万 tokens |

### OpenAI GPT-4 价格对比

| 模型 | 输入价格 | 输出价格 |
|------|---------|---------|
| GPT-4 | ¥45/百万 tokens | ¥90/百万 tokens |

**结论**：讯飞星辰价格仅为 OpenAI 的 **1/15 ~ 1/30**！

---

## 常见问题 FAQ

### Q1: 为什么显示"Mimo"？

**A**: 这是之前配置的错误显示名称。修改 `models` 中的 `name` 字段即可：

```json
"models": {
  "xopqwen35v35b": {
    "name": "Qwen3.5-35B-A3B"  // 改为正确的名称
  }
}
```

---

### Q2: 可以同时使用多个平台吗？

**A**: 目前配置只支持一个主平台。需要切换时，修改配置文件中的 `provider` 部分。

---

### Q3: API Key 安全吗？

**A**: 
- ✅ 配置只存储在本地
- ✅ 不会上传到任何服务器
- ✅ 建议不要提交到 Git（添加到 `.gitignore`）

---

### Q4: 免费额度用完了怎么办？

**A**: 
1. 每个平台都有免费额度
2. 可以组合使用多个平台
3. 充值价格也很便宜

---

### Q5: 如何测试配置是否成功？

**A**: 在 OpenCode 中直接发送一条消息，如果收到回复就说明配置成功！

---

## 快速开始清单

- [ ] 注册一个第三方平台账号
- [ ] 获取 API Key
- [ ] 备份原配置文件
- [ ] 修改 `opencode.json`
- [ ] 替换 API Key
- [ ] 保存并重启
- [ ] 发送消息测试

---

## 相关资源

- [讯飞星辰官网](https://cloud.xfyun.cn/services/maas)
- [硅基流动官网](https://siliconflow.cn)
- [智谱 AI 官网](https://www.zhipu.ai)
- [OpenCode 官方文档](https://opencode.ai)

---

## 更新日志

- **2024-06-14**: 初版创建，包含讯飞星辰完整配置

---

## 联系支持

如有问题，欢迎反馈：
- GitHub Issues
- 官方 Discord
- 社区论坛

---

**祝你配置顺利！** 🚀
