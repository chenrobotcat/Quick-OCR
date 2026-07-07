# Ollama OCR 功能使用指南

## 概述

OCR CLI工具現在支持使用Ollama上的多模態模型進行OCR。這個功能提供了另一種OCR方法，特別適用於複雜圖像或需要更高級文本理解的場景。

## 使用方法

### 基本用法

使用默認模型（qwen3-vl）進行OCR：
```
python ocr_cli.py --ollama test_image.png
```

### 指定模型

使用特定的Ollama模型進行OCR：
```
python ocr_cli.py --ollama --model llava test_image.png
```

## 安裝模型

工具會自動安裝指定的模型（如果尚未安裝）。您也可以手動安裝模型：

```
ollama pull qwen3-vl
ollama pull llava
ollama pull bakllava
```

## 支持的模型

任何Ollama中的多模態模型都可以使用，包括：
- qwen3-vl（默認）
- llava
- bakllava
- 其他兼容的多模態模型

## 注意事項

1. 確保Ollama服務正在運行
2. 首次使用時，模型下載可能需要一些時間
3. 多模態模型通常比傳統OCR工具需要更多計算資源
4. 對於簡單文本提取，傳統OCR方法可能更快更準確

## 故障排除

如果遇到問題，請嘗試：
1. 確認Ollama服務正在運行
2. 檢查模型是否正確安裝：`ollama list`
3. 嘗試手動運行模型：`ollama run qwen3-vl "hello"`