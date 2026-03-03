# AI 对话聊天网站

基于 LangChain 和 Flask 构建的 AI 对话聊天网站，支持多种模型选择和实时对话功能。

## 功能特性

- 支持多种 AI 模型选择
- 实时对话交互
- 美观的聊天界面
- 响应式设计，支持移动端
- 简单易用的 API 接口

## 技术栈

- **后端**: Python, Flask, LangChain
- **前端**: HTML, CSS, JavaScript
- **依赖管理**: pip

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动后端服务

```bash
python app.py
```

服务将在 `http://localhost:5000` 启动。

### 3. 访问前端界面

打开浏览器，访问 `http://localhost:5000/index.html` 即可开始使用。

## API 接口

### 获取模型列表

- **URL**: `/api/models`
- **方法**: GET
- **返回**: 可用模型列表

### 对话接口

- **URL**: `/api/chat`
- **方法**: POST
- **请求体**:
  ```json
  {
    "model": "ollama_cloud_gemini-3-flash",
    "message": "你好！"
  }
  ```
- **返回**:
  ```json
  {
    "model": "ollama_cloud_gemini-3-flash",
    "response": "你好！我是 AI 助手，有什么可以帮助你的吗？"
  }
  ```

## 支持的模型

- Gemini 3 Flash
- Gemini 3 Pro
- Kimi K2.5
- Qwen3-VL
- DeepSeek V3.2
- GLM 4.7
- Minimax M2.1
- Trinity

## 项目结构

```
chatai/
├── app.py             # 后端 Flask 应用
├── model_config.py    # 模型配置
├── index.html         # 前端界面
├── requirements.txt   # 依赖项
└── README.md          # 项目说明
```

## 注意事项

- 确保网络连接正常，因为模型可能需要在线访问
- 部分模型可能需要 API 密钥，请在实际使用中配置
- 建议在虚拟环境中运行，避免依赖冲突

## 贡献

欢迎提交 Issue 和 Pull Request 来改进这个项目！

## 许可证

MIT License