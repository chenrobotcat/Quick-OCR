# OCR CLI 工具使用指南

## 概述

本工具是一個命令行界面（CLI）應用程序，可以對任何圖片進行光學字符識別（OCR），並將提取的文本直接顯示在終端中。

## 安裝步驟

1. 確保系統已安裝Python 3.6或更高版本
2. 安裝必要的Python包：
   ```
   pip install easyocr click
   ```

### Ollama安裝（可選）

要使用Ollama功能：
1. 從[https://ollama.com/](https://ollama.com/)安裝Ollama
2. 工具會自動安裝指定的模型（如果尚未安裝）

## 使用方法

### 基本用法
```
python ocr_cli.py <圖片路徑>
```

例如：
```
python ocr_cli.py test_image.png
```

### 高級選項

1. 指定語言：
   ```
   python ocr_cli.py --lang ch_sim chinese_image.png
   ```

2. 獲取詳細輸出（包含坐標和置信度）：
   ```
   python ocr_cli.py --detail 1 image.png
   ```

3. 禁用GPU（僅使用CPU）：
   ```
   python ocr_cli.py --gpu False image.png
   ```

### 使用Ollama進行OCR

1. 使用默認模型（qwen3-vl）：
   ```
   python ocr_cli.py --ollama image.png
   ```

2. 使用指定模型：
   ```
   python ocr_cli.py --ollama --model llava image.png
   ```

## 支持的語言

本工具支持超過80種語言，包括：
- 英語 (en)
- 簡體中文 (ch_sim)
- 繁體中文 (ch_tra)
- 法語 (fr)
- 西班牙語 (es)
- 德語 (de)
- 日語 (ja)
- 韓語 (ko)
- 等等...

## 支持的Ollama模型

工具支持任何Ollama中的多模態模型，常見模型包括：
- qwen3-vl（默認）
- llava
- bakllava

## 故障排除

1. 如果遇到CUDA內存不足錯誤，請嘗試使用CPU：
   ```
   python ocr_cli.py --gpu False image.png
   ```

2. 如果沒有檢測到文本，請確保圖像清晰且具有可讀文本。

3. 如果遇到Ollama連接錯誤，請確保：
   - Ollama服務正在運行
   - 指定的模型已安裝或可下載

4. 首次運行時，工具會自動下載所需的模型文件，這可能需要幾分鐘時間。

## 文件列表

- `ocr_cli.py` - 主要的OCR工具腳本
- `requirements.txt` - Python依賴包列表
- `README.md` - 詳細說明文檔
- `USAGE_EXAMPLES.md` - 使用示例
- `LICENSE` - MIT許可證
- `ocr.bat` - Windows批處理文件（簡化使用）
- `SUMMARY.md` - 使用指南

## 聯繫信息

如有問題或建議，請聯繫開發團隊。