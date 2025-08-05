# OnnxOCR for Dify

[English](README.md) | [中文](README_zh.md)


## 简介

OnnxOCR 是一个 Dify 插件，使用 OnnxOCR API 从图片中提取文字。该插件在 Dify 工作流和应用中提供了一种简单高效的方式，将包含文字的图片转换为机器可读的文本格式。

## 特性

- **图片URL支持**: 处理来自网络URL的图片
- **高性能**: 采用基于ONNX优化的PaddleOCR后端的OnnxOCR技术
- **可配置API端点**: 使用您自己的OnnxOCR服务端点
- **双重输出格式**: 提供清洁文本和结构化JSON数据
- **强大错误处理**: 内置重试机制和全面错误报告
- **工作流集成**: 为Dify工作流提供结构化变量

## 参数

| 参数 | 类型 | 必需 | 默认值 | 描述 |
|-----------|------|----------|---------|-------------|
| `image_url` | string | 是 | - | 要处理的图片URL |
| `api_endpoint` | string | 否 | `http://127.0.0.1:5005` | OCR API端点URL |

## 输出变量

插件为工作流提供以下变量：

- `extracted_text` (string): 从图片中提取的清洁文本（按行分隔）
- `ocr_results` (object): 完整的OCR API响应，包含坐标和置信度分数
- `processing_time` (number): 处理图片所需的时间（秒）

## 工作流集成指南

### 基本集成步骤

1. **添加OnnxOCR节点**：在工作流中添加OnnxOCR工具
2. **配置参数**：设置图片URL和可选的API端点
3. **使用输出变量**：在后续节点中引用提取的文本

### 处理上传图片

如果您需要处理用户上传的图片，可以使用代码执行节点提取文件URL：

```python
def main(files: list) -> dict:
    image_urls = []
    
    if files:
        for file_obj in files:
            if isinstance(file_obj, dict) and file_obj.get('type') == 'image' and 'url' in file_obj:
                image_urls.append(file_obj['url'])
    
    return {
        'image_urls': image_urls
    }
```

**使用步骤：**
1. 添加**代码执行节点**，使用上述代码
2. 将文件上传作为输入传递给代码节点
3. 代码节点输出 `image_urls` (Array[string])
4. 使用**迭代节点**遍历URL数组
5. 在迭代中调用OnnxOCR节点处理每张图片


## 输出格式示例

### 文本输出（用户显示）
```
姓名
标题
附加文本
```

### JSON输出（工作流数据）
```json
{
  "processing_time": 0.456,
  "results": [
    {
      "text": "姓名",
      "confidence": 0.9999361634254456,
      "bounding_box": [[4.0, 8.0], [31.0, 8.0], [31.0, 24.0], [4.0, 24.0]]
    },
    {
      "text": "标题", 
      "confidence": 0.9998759031295776,
      "bounding_box": [[233.0, 7.0], [258.0, 7.0], [258.0, 23.0], [233.0, 23.0]]
    }
  ]
}
```

## 安装

### 步骤1：安装OnnxOCR服务

此插件需要运行OnnxOCR服务。您可以安装和设置原始OnnxOCR项目：

#### 选项1：使用原始OnnxOCR项目

1. **克隆仓库：**
   ```bash
   git clone https://github.com/jingsongliujing/OnnxOCR.git
   cd OnnxOCR
   ```

2. **安装依赖：**
   ```bash
   pip install -r requirements.txt
   ```

3. **运行服务：**
   ```bash
   python app.py
   ```

   服务将默认在 `http://127.0.0.1:5005` 启动。

#### 选项2：Docker安装

1. **构建Docker镜像：**
   ```bash
   git clone https://github.com/jingsongliujing/OnnxOCR.git
   cd OnnxOCR
   docker build -t onnxocr .
   ```

2. **运行Docker容器：**
   ```bash
   docker run -p 5005:5005 onnxocr
   ```

### 步骤2：安装Dify插件

1. 下载或克隆此插件仓库
2. 将插件上传到您的Dify实例
3. 如使用自定义OnnxOCR服务，请配置API端点
4. 开始在应用或工作流中使用该工具

## API要求

此插件需要在配置的端点运行并可访问OnnxOCR服务。服务应接受POST请求到 `/ocr`，格式如下：

**请求：**
```json
{
  "image": "base64_encoded_image_data"
}
```

**响应：**
```json
{
  "processing_time": 0.456,
  "results": [
    {
      "text": "extracted_text",
      "confidence": 0.99,
      "bounding_box": [[x1, y1], [x2, y2], [x3, y3], [x4, y4]]
    }
  ]
}
```

## 错误处理

插件包含全面的错误处理：
- 无效图片URL
- 网络连接问题
- API端点不可用
- 图片处理失败

所有错误都会报告描述性消息以帮助排除问题。

## 致谢

此插件基于优秀的 [OnnxOCR](https://github.com/jingsongliujing/OnnxOCR) 项目构建，由 [jingsongliujing](https://github.com/jingsongliujing) 开发。OnnxOCR使用ONNX Runtime和PaddleOCR模型提供高性能OCR解决方案，提供快速准确的文字识别能力。

**原始项目：** https://github.com/jingsongliujing/OnnxOCR

我们感谢OnnxOCR项目维护者和贡献者的出色工作，让OCR变得易用且高效。

## 支持的图片格式

插件支持底层OnnxOCR服务支持的所有图片格式：
- JPEG
- PNG 
- BMP
- GIF
- WebP
- TIFF

## 许可证

此插件按原样提供，用于Dify。有关OCR服务的许可信息，请参考原始 [OnnxOCR项目](https://github.com/jingsongliujing/OnnxOCR)。

## 贡献

欢迎为改进此插件做出贡献。请确保任何更改都保持与OnnxOCR API格式的兼容性。

## 支持

相关问题：
- **插件功能**：在此仓库中开启issue
- **OCR服务**：参考 [OnnxOCR项目](https://github.com/jingsongliujing/OnnxOCR)
- **Dify集成**：查看Dify文档