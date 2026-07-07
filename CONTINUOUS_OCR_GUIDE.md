# 持續運行的OCR工具使用指南

## 概述

`continuous_ocr.py` 是一個可以在終端中持續運行的OCR工具，它會等待您輸入文件路徑並使用Ollama Cloud的模型進行OCR。

## 功能特點

1. 持續運行，等待用戶輸入文件路徑
2. 默認使用Ollama Cloud的qwen3.5模型（原qwen3-vl已棄用）
3. 從環境變量獲取API密鑰
4. 執行OCR後繼續等待下一個文件
5. 支持Ctrl+C手動停止程序

## 安裝步驟

1. 確保系統已安裝Python 3.6或更高版本
2. 安裝必要的Python包：
   ```
   pip install -r requirements.txt
   ```

## 設置環境變量

在運行工具之前，您需要設置OLLAMA_API_KEY環境變量：

### Windows (命令提示符)
```
set OLLAMA_API_KEY=your_api_key_here
```

### Windows (PowerShell)
```
$env:OLLAMA_API_KEY="your_api_key_here"
```

### Linux/macOS
```
export OLLAMA_API_KEY=your_api_key_here
```

## 使用方法

### 命令行運行
```
python continuous_ocr.py
```

### 使用批處理文件 (Windows)
```
continuous_ocr.bat
```

## 操作說明

1. 運行工具後，您會看到提示信息
2. 輸入圖片文件的完整路徑或相對路徑
3. 工具會自動執行OCR並顯示結果
4. 完成後會繼續等待下一個文件路徑
5. 輸入 'quit'、'exit' 或 'q' 退出程序
6. 或者按 Ctrl+C 退出程序

## 示例

```
Continuous OCR Tool
==================================================
This tool uses Ollama Cloud model for OCR.
To use this tool, you need to set the OLLAMA_API_KEY environment variable.
Press Ctrl+C to exit.

Enter the path to an image file (or 'quit' to exit): C:\images\document.png
Encoding image C:\images\document.png...
Performing OCR using Ollama Cloud qwen3.5 model...

Extracted Text (Ollama Cloud):
========================================
This is a sample document.
It contains some text that will be extracted by OCR.

========================================

OCR completed successfully!

Enter the path to an image file (or 'quit' to exit): quit
Exiting...
```

## 故障排除

### 常見問題

1. **API密鑰錯誤**：
   - 確保已正確設置OLLAMA_API_KEY環境變量
   - 檢查API密鑰是否有效
   - 訪問 https://ollama.com/settings/keys 獲取或創建API密鑰

2. **文件未找到錯誤**：
   - 確保輸入的文件路徑正確
   - 檢查文件是否存在且可訪問
   - 注意路徑中的空格，可能需要用引號括起來

3. **網絡錯誤**：
   - 檢查網絡連接
   - 確保可以訪問Ollama Cloud服務
   - 防火牆或代理可能阻止連接

4. **模型錯誤**：
   - qwen3-vl模型已棄用，現使用qwen3.5模型
   - 如果遇到其他模型錯誤，請檢查Ollama Cloud文檔

5. **OCR結果不準確**：
   - 確保圖像清晰且文本可讀
   - 嘗試使用更高分辨率的圖像
   - 複雜佈局可能需要手動後處理

## 注意事項

1. 該工具會將圖像文件編碼為base64格式發送，大文件可能需要較長時間處理
2. 每次OCR請求都會消耗API配額，請注意使用量
3. 圖像文件會被發送到Ollama Cloud，請注意隱私和安全
4. 工具會顯示處理進度和結果，請耐心等待