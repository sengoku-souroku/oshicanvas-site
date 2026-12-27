# OshiCanvas 旧サイト（転送専用）

正規の公式サイトは https://oshicanvas.oritsugu.com/ 。編集する場所は `oritsugu/oshicanvas-site` だけで、このリポジトリには文章を書かない。

ここは https://sengoku-souroku.github.io/oshicanvas-site/ 配下の旧URLを、正規サイトの同じページへ移動させるためだけに残す。

- 公開済みアプリ（v1.0.0〜v1.2.0）とv1.3.0は、旧URLの `support/` と `privacy/` を開く。App Store Connectにも旧URLを登録している。**旧ページとリポジトリを削除・非公開・名称変更しない。** アプリとApp Store Connectを正規URLへ変えた後も、古い版の利用者のために残す。
- 移動先は `tools/build_redirects.py` が生成する。`python tools/build_redirects.py` で作り、`python tests/check_redirects.py` で確かめる。
- 正規サイトのページ名や見出しの `id` を変えるときは、旧URLからの移動も確かめる。
- `assets/` と `styles.css` は、画像などへの直接のリンクが切れないように残している。
- 以前のページと生成ツールはGitの履歴（`ae4769a` 以前）にある。`docs/` は当時の公開記録。

公開（`main` へのmergeとpush）には、利用者の承認が要る。正規サイトの公開を確認してから、このサイトを公開する。
