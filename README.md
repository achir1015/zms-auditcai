# 資料助秘照顧服務員稽核動漫CAI https://achir1015.github.io/zms-auditcai/
<img width="1919" height="1079" alt="image" src="https://github.com/user-attachments/assets/fb48cf97-1951-4d14-84fb-682494a1f4fc" />

<img width="2720" height="1530" alt="image" src="https://github.com/user-attachments/assets/516e3d84-3b9f-47b1-b5b4-21288d1137fc" />
說明


https://github.com/user-attachments/assets/67b2de3f-0848-49fc-9a0f-d8307e460d5a


https://github.com/user-attachments/assets/00104149-c667-47cf-a6f9-fca6e365dc18



把「照顧服務員技術稽核」17 個單元的稽核表，改寫成醫院裡的小故事，配上寫實影片、教學圖、真人語音與測驗，讓照服員一邊看故事一邊學會每個稽核重點。

## 線上版

https://achir1015.github.io/zms-auditcai/

## 內容

- 每單元先看「單元簡報」：講師真人配音逐頁說明課程重點與學習方向（依稽核表與《照顧服務員訓練指引》撰寫），可切換台灣華語、美語、印尼語、越南語、泰語、日語、韓語，附字幕
- 17 個單元寫實故事影片（共約 59 分鐘），劇本以原稿「照服技術稽核」為準
- 每個稽核重點都有教學圖（擺位、方向、距離、角度）
- 角色固定、全程真人語音（IndexTTS）
- 單元測驗（單選、複選）與學習紀錄

## 下載

到 [Releases](https://github.com/achir1015/zms-auditcai/releases) 下載 Windows 安裝檔。

## 開發

- 電腦版：pywebview＋純 JavaScript＋MariaDB（埠 3858）
- 影片製作：tools/ai_film.py（Qwen-Image-Edit 關鍵畫面＋Wan2.2 動態＋FFmpeg 合成）
- 教學圖：tools/diagrams/uNN.py
- 單元簡報配音：tools/make_slides_voice.py（講稿 tools/slides/NN.json 與各語言翻譯；華語、美語、日語用 IndexTTS，印尼、越南、泰、韓語用微軟神經語音）

開發：吳玉柱 先生 與 Claude AI Opus 5.5
