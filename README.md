# 推しキャンバス / OshiCanvas 公開サイト

iPhone向け記録アプリの紹介・Support・Privacy Policyを運用する独立したGitHub Pagesリポジトリ。HTML/CSSのみで、フレームワーク、ビルド工程、JavaScript、外部フォント、広告、独自アクセス解析は使わない。既存のデザインと公開方法を維持する。

2026-11-29：v1.0.0初回公開予定仕様へ日英の文章を更新。推し別テーマ・自由な記録帳・対応端末の基本AI3機能を紹介し、旧「画像入力はPro必須」「3カテゴリーのみ」の説明を解消した。アプリ側のAI紹介監査 `0e2a285` を参照。**サイト公開とアプリ公開は別。アプリ本体はNO-GOを維持し、一般提供は未開始。**

## 構成・URL

| 用途 | 日本語（既存の固定URL） | English |
| --- | --- | --- |
| Top / Marketing | https://sengoku-souroku.github.io/oshicanvas-site/ | https://sengoku-souroku.github.io/oshicanvas-site/en/ |
| Support | https://sengoku-souroku.github.io/oshicanvas-site/support/ | https://sengoku-souroku.github.io/oshicanvas-site/en/support/ |
| Privacy Policy | https://sengoku-souroku.github.io/oshicanvas-site/privacy/ | https://sengoku-souroku.github.io/oshicanvas-site/en/privacy/ |

各ページから同じ種類の別言語ページへ移動できる。既存3 URLを維持し、英語掲載には英語URLも利用可能。アプリ設定やASC入力は本サイト更新で変更しない。

`index.html`、`support/index.html`、`privacy/index.html` と `en/` の同等3ページを、共通の `styles.css` で表示する。`.nojekyll` を維持する。図はCSSの説明用イラストで、アプリの実画面ではない。

## 仕様・Privacyの根拠

- Freeは推し1件・記録帳3冊、基本AI3機能・基本OCR・外観・バックアップ。基本AIはiOS26+のApple Intelligence対応・有効・モデル準備済み環境、日本語/英語を前提とする。Pro購入だけでは非対応端末でAIを使えない。
- Proは買い切り。推し/記録帳の上限解除・専用項目・最大5枚のHero画像。地域別価格は購入画面で確認する。未完成の画像AI精度を保証しない。
- 提案→確認/編集→明示保存を区別。基本OCRにApple Intelligenceは不要。Proの追加画像補助と非公開の診断画像AIは別で、後者を宣伝しない。
- 記録/写真/AIの端末内処理と、Expo Updates、Apple購入、OS準備、任意の共有/バックアップの通信を分ける。「データ収集なし」「完全オフライン」としない。
- 更新SDKのランダムなインストールID・更新失敗ID・起動エラー送信をアプリのソースで確認。[Expo Update申告ガイド](https://docs.expo.dev/eas-update/store-privacy-declarations/)と[ExpoのPrivacy説明](https://expo.dev/privacy-explained)を照合した。独自アカウント・広告SDK・IDを氏名等へ対応付けて送る経路はないが、無条件の匿名性は保証しない。
- サイトに独自追跡はないが、[GitHub Pagesは配信時のIPを記録する](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection)。メールの送受信・運営者のメール保持期間を実測したとは扱わない。

Expo分の想定App Privacy申告はDevice ID＝App Functionality + Analytics、Crash Data＝App Functionality、どちらもユーザーとの関連付けなし・トラッキングなし。**ASCの保存済み回答・公開ラベルは未確認**で、本サイト更新は申告完了を意味しない。問い合わせ運用等も含めた最終回答は運営者が確認する。今回ASC操作は行わない。

## 検証

```powershell
python tests/check_site.py
git diff --check
```

6ページの構造・内部リンク/アンカー/言語導線・HTTPS/mailto・ローカルCSS・スクリプト禁止・Free/AI/更新通信の整合・project siteパスのHTTPを確認する。メール送信やASC操作は行わない。静的ファイルをそのまま配信するため別のビルドは不要。

ブラウザでは320/390/430pxのiPhone相当幅とデスクトップ幅で本文・ナビゲーション・目次・フッター、横スクロールを確認する。エミュレーションは実iPhone Safariの実機確認ではない。公開後は6ページとCSSを匿名GETし、HTTP200と原稿一致を確認する。

## 既存の公開手順

1. `origin` が `sengoku-souroku/oshicanvas-site`、作業ツリーがclean、`main` と `origin/main` が一致することを確認して専用branchで編集する。
2. 差分・公開履歴・検証・モバイル表示を確認して、サイトだけローカルcommitする。
3. サイト公開の明示承認がある場合に限り、cleanな `main` へ `git merge --no-ff <branch>`、`git push origin main`。force pushしない。アプリrepoはpush/mergeしない。
4. 既存のPages設定 **Deploy from a branch → main → /(root)** を維持。新サイト・公開先は作らない。
5. Pages build/deployment成功と公開URLのHTTP/内容一致を確認する。push成功だけで公開成功とはしない。

commit/mergeには `OshiCanvas <oshicanvas@gmail.com>` を使い、global Git設定・過去の履歴は変更しない。アプリのソース・実ユーザーデータ・認証情報・審査個人連絡先は公開しない。サイトに運営者個人名を掲載しないという既存方針を維持する。
