# 資料助秘照顧服務員稽核動漫CAI

把「照顧服務員技術稽核」17 個單元的稽核表，改寫成醫院裡的小故事，配上寫實影片、教學圖、真人語音與測驗，讓照服員一邊看故事一邊學會每個稽核重點。

## 線上版

https://achir1015.github.io/zms-auditcai/

## 內容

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

開發：吳玉柱 先生 與 Claude AI Opus 5.5
