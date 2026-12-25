# 單字本

記下不會的英文單字或片語，自動補上 KK 音標、詞性、中文意思、詞形變化和例句，
用 8 格間歇式記憶法複習。可加到手機桌面，多人各自登入，手機電腦同步。

網址：https://jii0323mm.github.io/vocab/

## 架構

- 前端：這個 repo（GitHub Pages），`index.html` 單檔
- 後台：Google Apps Script 網頁應用程式「單字本後台」
- 資料：Google 試算表「單字本後台」
  - `Users`：帳號（密碼加鹽雜湊）
  - `Log`：所有操作紀錄
  - 每個使用者一個分頁，一列一個單字
- 查字：Gemini，金鑰放在 Apps Script 的指令碼屬性 `GEMINI_KEY`，不在這個 repo

## 複習規則

8 格：1 天、3 天、7 天、14 天、1 個月、3 個月、半年、1 年。
新字放第 1 格；答對往後一格，答錯往前一格；第 8 格答對就留在第 8 格，每年再考。
已經有的字又查一次，也會往前一格。

## 文法

內容寫在 `tools/grammar.txt`，改完跑 `python3 tools/build_grammar.py` 產生 `grammar.json`。
加題目請加在該主題最後面（進度用「主題代號-第幾題」記錄）。
## 多益題型

題庫寫在 `tools/toeic.txt`，改完跑 `python3 tools/build_toeic.py` 產生 `toeic.json`。題目全部自編。
每種題型各有一個程度分數（1～3，代號 `lv題型-1`），第一次作答才會調整，出題挑最接近程度的。

每個人的文法和多益作答進度存在後台 `Users` 分頁的 `grammar` 欄。

## 改後台

改 Apps Script 後要「部署 → 管理部署作業 → 編輯 → 版本選新版本 → 部署」，
網址不變，前端不用動。
