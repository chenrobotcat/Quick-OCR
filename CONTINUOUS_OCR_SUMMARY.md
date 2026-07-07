# 持續運行的OCR工具總結

## 工具概述

`continuous_ocr.py` 是一個新的OCR工具，具有以下特點：
- 持續運行在終端中，等待用戶輸入文件路徑
- 默認使用Ollama Cloud的qwen3.5模型進行OCR（原qwen3-vl已棄用）
- 從環境變量獲取API密鑰
- 執行OCR後繼續等待下一個文件
- 支持Ctrl+C手動停止程序

## 文件列表

1. `continuous_ocr.py` - 主要的持續運行OCR工具腳本
2. `continuous_ocr.bat` - Windows批處理文件，簡化工具啟動
3. `CONTINUOUS_OCR_GUIDE.md` - 詳細使用指南
4. `CONTINUOUS_OCR_SUMMARY.md` - 使用總結文檔
5. `test_ollama_cloud.py` - 測試Ollama Cloud API連接的腳本
6. `debug_ollama_cloud.py` - 調試Ollama Cloud API響應格式的腳本
7. `test_streaming.py` - 測試流式響應處理的腳本
8. `requirements.txt` - 更新後的Python依賴包列表（添加了requests）

## 使用方法

### 1. 設置環境變量

在運行工具之前，必須設置OLLAMA_API_KEY環境變量：

**Windows (命令提示符):**
```
set OLLAMA_API_KEY=your_api_key_here
```

**Windows (PowerShell):**
```
$env:OLLAMA_API_KEY="your_api_key_here"
```

**Linux/macOS:**
```
export OLLAMA_API_KEY=your_api_key_here
```

### 2. 運行工具

**方法一：直接運行Python腳本**
```
python continuous_ocr.py
```

**方法二：使用批處理文件 (Windows)**
```
continuous_ocr.bat
```

### 3. 使用工具

1. 工具啟動後會顯示提示信息
2. 輸入圖片文件的路徑（相對路徑或絕對路徑）
3. 工具會自動執行OCR並顯示結果
4. 完成後會繼續等待下一個文件路徑
5. 輸入 'quit'、'exit' 或 'q' 退出程序
6. 或者按 Ctrl+C 退出程序

## 示例會話

```
Continuous OCR Tool
==================================================
This tool uses Ollama Cloud model for OCR.
To use this tool, you need to set the OLLAMA_API_KEY environment variable.
Press Ctrl+C to exit.

Enter the path to an image file (or 'quit' to exit): test_image.png
Encoding image test_image.png...
Performing OCR using Ollama Cloud qwen3.5 model...

Extracted Text (Ollama Cloud):
========================================
Hello World!
This is a test image for OCR.
EasyOCR should be able to read this text.

========================================

OCR completed successfully!

Enter the path to an image file (or 'quit' to exit): quit
Exiting...
```

## 技術實現細節

### 主要功能模塊

1. **環境變量處理**：
   - 自動從環境變量獲取OLLAMA_API_KEY
   - 提供清晰的錯誤提示

2. **圖像處理**：
   - 將圖像文件編碼為base64格式
   - 處理各種圖像格式

3. **Ollama Cloud API集成**：
   - 使用requests庫與Ollama Cloud API通信
   - 使用推薦的qwen3.5模型（原qwen3-vl已棄用）
   - 正確處理流式JSON響應
   - 處理API響應和錯誤

4. **用戶交互**：
   - 持續等待用戶輸入
   - 提供清晰的提示和反饋
   - 支持多種退出方式

### 錯誤處理

- API密鑰驗證
- 文件存在性檢查
- 網絡錯誤處理
- JSON解析錯誤處理
- 流式響應處理
- 通用異常處理

## 修復的問題

1. **模型名稱錯誤**：將棄用的`qwen3-vl`模型更新為推薦的`qwen3.5`模型
2. **API端點驗證**：添加了測試腳本驗證API連接
3. **流式響應處理**：正確處理Ollama Cloud API的流式JSON響應格式
4. **錯誤信息改進**：提供更清晰的錯誤提示

## 注意事項

1. 該工具需要有效的Ollama Cloud API密鑰，可從 https://ollama.com/settings/keys 獲取
2. 圖像文件會被編碼為base64並發送到雲端，請注意隱私和安全
3. 大文件可能需要較長時間處理
4. 每次OCR請求都會消耗API配額
5. qwen3-vl模型已於2026年6月16日棄用，現使用qwen3.5模型
6. 工具正確處理了Ollama Cloud API的流式響應格式