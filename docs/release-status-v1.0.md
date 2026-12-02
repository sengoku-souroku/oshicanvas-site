# OshiCanvas v1.0 公開確認記録

確認日：2026-12-02（JST）。アプリ本体・v1.1 branch・EAS Build／OTA・StoreKit・ASCの販売／価格設定は変更していない。ASCは既存認証によるGETのみ。認証情報、審査連絡先、非公開の審査メモ、売上情報は本リポジトリに保存しない。

## 現在の本体配信状態

| 項目 | 確認結果と証拠 |
| --- | --- |
| ユーザーの実機確認 | 2026-12-02、iPhone App Storeで「推しキャンバス」と「入手」を確認したとの報告。エージェント自身の実機確認とは区別 |
| ASC正式状態 | 2026-12-02 11:58 JSTのGETでappVersionState=READY_FOR_DISTRIBUTION、旧appStoreState=READY_FOR_SALE、downloadable=true |
| 日本の販売可否 | territoryAvailabilitiesでJPN available=true、contentStatuses=[AVAILABLE]、preOrderEnabled=false |
| App ID / Bundle ID | 6830176906 / com.kimoto.oshicanvas |
| ストア表示版 / Build | ASCと日本・米国の公開Lookupでversion=1.0。ASCの公開版に紐づくBuild=17、VALID。従来の開発呼称「v1.0.0 (17)」とストア表示版を区別 |
| 本体価格 | 日本は無料（0 JPY）、米国もFree（0 USD）。全地域の個別価格を今回照合したわけではない |
| 共通の製品導線 | https://apps.apple.com/app/id6830176906 （HTTP200、確認環境では米国製品ページへredirect） |
| 日本の正式製品ページ | https://apps.apple.com/jp/app/推しキャンバス/id6830176906 （HTTP200） |
| 英語の正式製品ページ | https://apps.apple.com/us/app/oshicanvas/id6830176906 （HTTP200） |

## 公開日・配信日時の区別

- **公開を確認した日**：2026-12-02（ユーザーの「入手」確認および今回の独立照合）。
- **公開LookupのcurrentVersionReleaseDate**：2026-12-02T00:06:05Z＝2026-12-02 09:06:05 JST。Appleが返す現行版の配信日時として記録する。
- **ASC日本のreleaseDateフィールド**：2026-12-01。公開LookupのreleaseDateも2026-12-01T08:00:00Z。販売設定の日付／初回日付フィールドと、現行版の配信日時は別の値。
- 「12月1日に全地域で入手可能だった」「本人が手動公開ボタンを押した正確な時刻」までは今回の証拠から断定しない。サイトは日付を断定せず「App Storeで配信中」と表示する。

## Proの販売状態（本体と別に照合）

| 項目 | 確認結果 |
| --- | --- |
| 商品 | OshiCanvas Pro Lifetime |
| Product ID | com.kimoto.oshicanvas.pro.lifetime |
| ASC商品ID | 6830185164 |
| 状態・種別 | APPROVED / NON_CONSUMABLE（非消耗型・買い切り）。サブスクリプションではない |
| 販売対象 | availableTerritoriesに日本を含む175地域。availableInNewTerritories=true。承認だけから販売対象を推測していない |
| 日本価格 | 有効なmanualPricesに終了日なし、関連price pointのcustomerPrice=1500、JPNの通貨JPY。日本の公開製品ページにもアプリ内購入・Pro・1,500円の表示あり |
| サイト表記 | 本体無料、任意の買い切りPro、日本のリリース記念価格1,500円。記念価格の終了日や終了後価格を創作しない。地域別の購入時価格はアプリ内表示を案内 |
| 未実施 | 実際の決済、公開版での新規購入・購入復元の再試験、全地域の価格照合。今回の販売設定確認を決済成功PASSへ広げない |

## 過去の履歴

- 2026-11-29：サイト初回公開準備時点では一般提供前・公開判断NO-GOだった。
- 2026-12-01：ユーザーから本体Build17とProを審査提出・双方審査待ちと報告。その時点の記録は削除しない。
- 2026-12-02：上記のASC正式状態・公開製品ページ・ユーザーの「入手」報告を照合し、サイトの審査待ち表記とダウンロード導線を更新する。サイト公開確認とアプリ公開確認を別々に行う。

## サイトの変更範囲と検証

日英トップの現在の公開案内、Heroの公式App Storeバッジ、末尾の製品リンク、日英Supportのダウンロード案内と価格表記、共通CSSのバッジ配置、回帰テスト、履歴資料を対象とする。Heroの既存画像・垂直表示・影、16 PNG／16 WebP／2 JPG、Privacy本文、AI利用条件、Free／Proの機能差は維持する。

ローカル静的検証・PC／iPhone相当幅のブラウザ確認を行い、専用branchのcommitをサイトmainへno-ff統合してGitHub Pagesへ反映する。公開後はPagesの成功、HTML／CSS／画像／バッジのHTTP200とGit内容一致を確認する。ブラウザの画面幅エミュレーションを実iPhone Safariの実機PASSへ読み替えない。

今回のASC・公開Lookup等の非公開の作業証拠はローカルの `C:/Users/kat/.local/share/oshicanvas/site-release-20261202/` に保管する。Notionは既存の開発ダッシュボードとRelease Roadmapを更新し、過去の審査待ち履歴とv1.1の未確認事項を保持する。
