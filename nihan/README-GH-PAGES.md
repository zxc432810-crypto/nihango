# 部署到 GitHub Pages（快速步驟）

下面的指示會把專案中的 `docs/` 資料夾部署到 GitHub Pages（自動發佈到 `gh-pages` 分支）。你可以把這個資料夾當成靜態網站來源。

步驟：

1. 在 GitHub 建立一個新的 repository（例如 `nihango`）。不要勾選初始化 README（或可勾選但注意合併）。
2. 在本機專案目錄執行（Windows PowerShell）：

```powershell
cd C:\Users\yong\Desktop\python_exe
git init
git add .
git commit -m "Initial commit: add docs and deploy workflow"
git branch -M main
git remote add origin https://github.com/<你的使用者名稱>/<repo>.git
git push -u origin main
```

3. 在 GitHub repository 頁面，進入 Settings → Pages，確認來源（Source）若顯示 `gh-pages` 分支或 `main`，等待 Actions 第一次執行完成。

4. 每次你推送到 `main`（或按需手動觸發 Workflow），GitHub Actions 會把 `docs/` 的內容發佈到 `gh-pages` 分支，稍候你會在 `https://<你的使用者名稱>.github.io/<repo>/` 看到網站。

備註：
- 如果你想使用自訂網域或 HTTPS，請在 GitHub Pages 設定中依指示設定。
- Workflow 使用內建的 `GITHUB_TOKEN`，所以通常不需要額外建立 Personal Access Token（PAT）。
