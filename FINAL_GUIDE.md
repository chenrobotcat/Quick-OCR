# OCR CLI 工具完整使用指南

## 功能概述

本工具提供兩種OCR方法：
1. **EasyOCR** - 傳統的OCR引擎，速度快，準確度高
2. **Ollama多模態LLM** - 使用AI模型進行OCR，適用於複雜圖像

## 安裝步驟

1. 確保系統已安裝Python 3.6或更高版本
2. 安裝必要的Python包：
   ```
   pip install easyocr click
   ```

3. （可選）安裝Ollama以使用多模態模型：
   - 從 https://ollama.com/ 下載並安裝Ollama
   - 工具會自動安裝所需的模型

## 使用方法

### 使用EasyOCR（默認方法）

```
python ocr_cli.py image.png
```

高級選項：
```
# 指定語言
python ocr_cli.py --lang ch_sim chinese_image.png

# 獲取詳細輸出
python ocr_cli.py --detail 1 image.png

# 禁用GPU
python ocr_cli.py --gpu False image.png
```

### 使用Ollama多模態模型

```
# 使用默認模型(qwen3-vl)
python ocr_cli.py --ollama image.png

# 使用指定模型
python ocr_cli.py --ollama --model llava image.png
```

## 支持的語言

EasyOCR支持超過80種語言：
- English (`en`)
- Chinese - Simplified (`ch_sim`)
- Chinese - Traditional (`ch_tra`)
- French (`fr`)
- Spanish (`es`)
- German (`de`)
- Japanese (`ja`)
- Korean (`ko`)
- 等等...

## 支持的Ollama模型

任何Ollama中的多模態模型都可以使用：
- `qwen3-vl`（默認）
- `llava`
- `bakllava`
- 其他兼容的多模態模型

## 故障排除

### 常見問題

1. **Ollama連接錯誤**：
   - 確保Ollama服務正在運行
   - 在Windows上，檢查系統托盤中的Ollama圖標

2. **模型下載失敗**：
   - 檢查網絡連接
   - 手動安裝模型：`ollama pull qwen3-vl`

3. **Unicode編碼錯誤**：
   - 這是一個已知問題，我們正在改進錯誤處理

4. **OCR結果為空或不準確**：
   - 對於簡單文本，建議使用EasyOCR方法
   - 對於複雜圖像，可以嘗試不同的Ollama模型

### 測試Ollama是否正常工作

您可以運行以下命令來測試Ollama：

```
ollama run qwen3-vl "What is 2+2?"
```

如果這返回了正確的答案，則Ollama正常工作。

## 性能建議

1. **簡單文本提取**：使用EasyOCR方法（默認）
2. **複雜圖像或手寫文本**：嘗試Ollama方法
3. **批量處理**：EasyOCR通常更快
4. **GPU加速**：確保已安裝CUDA以獲得最佳性能

## 聯繫信息

如有問題或建議，請聯繫開發團隊。