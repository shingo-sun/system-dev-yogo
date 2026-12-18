# 簡易図（2026-11-26）：大事な語だけに、型に当てはめた小さな図を付ける。
# 書き方: flow:A|*B|C（*は強調）  cmp:左見出し|左説明|右見出し|右説明  lay:上|…|下（「名前~補足」）
#        cyc:A|B|C(|D)  tree:親|子1|子2(|子3|子4)   ラベル中の / は改行
from html import escape as E
W = 400
SPEC = {
# 全体像・企画
'ペイン':'cmp:一覧のペイン|左にメールの一覧|詳細のペイン|右に選んだメールの中身',
'テクノロジーカット':'cmp:テクノロジーカット|クラウド・AI・セキュリティ…|インダストリーカット|製造・金融・小売…',
'スロップ':'cmp:スロップ|大量・手軽・誰も確かめない|よい成果物|人が確かめて手直しする',
'自己選択バイアス':'cmp:答えた人|満足・不満が強い人が多い|全体|ふつうの人も多い',
'スクランブル':'flow:山田 太郎/090-1234|*並べ替え・/置き換え|田中 花子/080-9876',
'アスタリスク':'cmp:*.txt|「何でもよい」の印|必須 *|入力が必須の印',
'クロール':'flow:ページを/読む|*リンクを/たどる|集めて/索引に',
'ライトバック':'cmp:ライトバック|先にキャッシュ、後で保存|ライトスルー|両方に同時に書く',
'バリデーション':'flow:入力|*チェック|OKなら保存/NGなら案内',
'CS・IS':'cmp:IS|見込み客を育てて商談へ|CS|契約後の活用と継続を支援',
'What-if分析':'flow:条件を/変える|*結果を/計算|案を/比べる',
'ウォーターフォール':'flow:要件/定義|設計|実装|テスト|リリース',
'アジャイル':'cyc:計画|作る|見せる|直す',
'スクラム':'cyc:計画|スプリント|レビュー|ふりかえり',
'DevOps':'cyc:開発|テスト|リリース|運用',
'スパイラルモデル':'cyc:計画|試作|評価|次の周へ',
'PDCAサイクル':'cyc:Plan/計画|Do/実行|Check/評価|Act/改善',
'上流工程・下流工程':'cmp:上流|企画・要件定義・設計|下流|実装・テスト・運用',
'クライアント・サーバー':'flow:クライアント/（端末）|依頼と返事|サーバー',
'IaaS':'lay:アプリ~自社|OS~自社|機器~事業者',
'PaaS':'lay:アプリ~自社|OS~事業者|機器~事業者',
'SaaS':'lay:アプリ~事業者|OS~事業者|機器~事業者',
'オンプレミス':'cmp:オンプレミス|自社で機器を持つ|クラウド|必要な分だけ借りる',
'内製・外注':'cmp:内製|社内で作る|外注|社外に頼む',
'請負契約':'cmp:請負|完成に責任|準委任|作業に責任',
'準委任契約':'cmp:準委任|作業に責任|請負|完成に責任',
'要件定義':'flow:聞く|整理する|文書に|合意する',
'要求と要件':'flow:要求/やりたいこと|*要件/作ること',
'機能要件':'cmp:機能要件|何ができるか|非機能要件|どれだけよく',
'非機能要件':'cmp:非機能要件|速さ・安全など|機能要件|何ができるか',
'As-Is・To-Be':'flow:As-Is/今の姿|差を埋める|To-Be/あるべき姿',
'PoC':'flow:仮説|小さく試す|*続けるか/判断',
'MVP':'flow:最小限で/出す|反応を/見る|改善する',
# 設計
'API':'flow:アプリ|*API|別の/システム',
'3層アーキテクチャ':'lay:画面~プレゼンテーション層|処理~アプリケーション層|データ~データ層',
'ER図':'flow:顧客|注文|商品',
'マイクロサービス':'cmp:モノリス|1つの大きな塊|マイクロサービス|小さく分ける',
'モノリス':'cmp:モノリス|1つの大きな塊|マイクロサービス|小さく分ける',
'疎結合':'cmp:密結合|つながりが強い|疎結合|つながりが弱い',
'凝集度・結合度':'cmp:凝集度|高いほどよい|結合度|低いほどよい',
'状態遷移図':'flow:受付|支払済|発送済|完了',
'画面遷移図':'flow:ログイン|一覧|詳細|編集',
'業務フロー':'flow:受注|出荷|請求|入金',
'外部設計・内部設計':'cmp:外部設計|利用者から見える所|内部設計|中の作り',
'バッチ処理':'cmp:バッチ処理|まとめて後で|オンライン処理|その場ですぐ',
'オンライン処理':'cmp:オンライン処理|その場ですぐ|バッチ処理|まとめて後で',
'参照系・更新系':'cmp:参照系|読むだけ・速さ|更新系|書き換え・正確さ',
# 実装
'Git':'flow:変更|ステージ|コミット|プッシュ',
'ブランチ・マージ':'flow:main|ブランチで/作業|*マージ',
'プルリクエスト':'flow:ブランチ|*プル/リクエスト|レビュー|マージ',
'コミット':'flow:ファイルを/変更|*コミット|履歴に残る',
'プッシュ':'flow:ローカル|*push|リモート',
'プル':'flow:リモート|*pull|ローカル',
'クローン':'flow:リモート|*まるごと/複製|ローカル',
'フォーク':'flow:元の/リポジトリ|*複製|自分の/リポジトリ',
'コンフリクト':'flow:Aさんの/変更|*同じ行|Bさんの/変更',
'CI/CD':'flow:コミット|テスト|ビルド|デプロイ',
'コンポーネント':'tree:画面|ヘッダー|カード|ボタン',
'React':'flow:データが/変わる|差分を/計算|必要な所/だけ描く',
'SPA':'cmp:SPA|1枚を書き換え|従来のWeb|毎回読み込み',
'SSR':'flow:サーバーで/組み立て|HTML|すぐ表示',
'ステート':'flow:操作|*ステート/が変わる|画面が/更新',
'Props':'flow:親の部品|*Props|子の部品',
'仮想DOM':'flow:新しい木|比べる|*差分だけ/反映',
'ライブラリ':'cmp:ライブラリ|自分が呼ぶ|フレームワーク|枠が呼ぶ',
'フレームワーク':'cmp:フレームワーク|枠が呼ぶ|ライブラリ|自分が呼ぶ',
'コンパイル':'flow:ソース/コード|*コンパイラ|実行できる/形',
'インタプリタ':'flow:ソース/コード|*1行ずつ/解釈|実行',
'ビルド':'flow:ソース|*変換・/まとめ|成果物',
'デバッグ':'cyc:再現|原因を探す|直す|確かめる',
'TDD':'cyc:失敗する/テスト|通す|整える',
'リファクタリング':'cmp:前|ごちゃごちゃ|後|すっきり（動きは同じ）',
'非同期処理':'cmp:同期|終わるまで待つ|非同期|待たずに次へ',
'スタック・キュー':'cmp:スタック|後から入れたものが先|キュー|先に入れたものが先',
'クラス':'flow:*クラス/（設計図）|作る|インスタンス/（実体）',
'継承':'tree:客|会員客|法人客',
'インスタンス':'flow:ひな形|作る|*インスタンス',
# テスト
'単体テスト':'flow:*単体|結合|システム|受入',
'結合テスト':'flow:単体|*結合|システム|受入',
'システムテスト':'flow:単体|結合|*システム|受入',
'受入テスト':'flow:単体|結合|システム|*受入',
'ブラックボックステスト':'cmp:ブラックボックス|中を見ない|ホワイトボックス|中を見る',
'ホワイトボックステスト':'cmp:ホワイトボックス|中を見る|ブラックボックス|中を見ない',
'回帰テスト':'flow:直す|*前のテストを/もう一度|壊れて/いないか',
'負荷テスト':'flow:大量の/依頼|システム|*限界を/測る',
'E2Eテスト':'flow:画面の操作|API|データベース',
'モック・スタブ':'flow:テスト対象|*代役/（スタブ）',
'境界値分析':'flow:17歳|*18歳/（境目）|19歳',
'シフトレフト':'flow:*設計|実装|テスト',
'品質ゲート':'flow:テスト合格|承認あり|*マージ可',
# 運用
'デプロイ':'flow:ビルド|*本番へ/配置|公開',
'ロールバック':'flow:新しい版|問題が/起きた|*前の版へ',
'ローリングデプロイ':'flow:1台目|2台目|3台目',
'ロールアウト':'flow:1%|10%|100%',
'冗長化':'tree:利用者|本番機|予備機',
'フェイルオーバー':'flow:本番機が/故障|*自動で/切り替え|予備機',
'ホットスタンバイ・コールドスタンバイ':'cmp:ホット|予備も動かす・速い|コールド|予備は止める・安い',
'監視':'flow:サーバー|*監視|通知',
'インシデント':'flow:発生|検知|復旧|原因分析',
'バックアップ':'flow:本番の/データ|*写しを/取る|別の場所',
'RTO・RPO':'flow:最後の/バックアップ|障害|復旧',
'SPOF':'flow:利用者|*1台だけ|止まると/全部停止',
'ヘルスチェック':'flow:ロード/バランサー|*問いかけ|サーバー',
'オートスケーリング':'flow:アクセス増|*台数を/自動で増|減れば/台数減',
'スケールアップ・スケールアウト':'cmp:アップ|1台を強くする|アウト|台数を増やす',
'移行':'flow:旧システム|*データ/移行|新システム',
'カットオーバー':'flow:旧システム|*切り替え|新システム',
'切り戻し':'flow:新システム|問題|*旧システム/へ戻す',
'並行稼働':'flow:同じ入力|旧と新で/処理|*結果を/比べる',
'変更管理':'flow:申請|影響確認|承認|実施',
'問題管理':'flow:インシデント|*根本原因|恒久対策',
'エスカレーション':'flow:担当者|リーダー|責任者',
'ダウンタイム':'flow:稼働|*停止/（ダウン）|復旧',
# データベース
'外部キー':'flow:注文の表|*顧客ID|顧客の表',
'正規化':'cmp:前|1つの表に重複|後|表を分けて重複なし',
'トランザクション':'flow:引き落とし|入金|*まとめて/確定',
'ACID':'tree:ACID|原子性|一貫性|独立性|永続性',
'インデックス':'cmp:なし|全件を順に探す|あり|目次で速く探す',
'SQL':'flow:SQL|*DBMS|結果',
'ETL':'flow:取り出す|変える|入れる',
'データウェアハウス':'flow:各システム|ETL|*DWH|分析',
'データレイク':'cmp:データレイク|そのまま貯める|DWH|整えて貯める',
'マイグレーション':'flow:版1|版2|版3',
'ロールフォワード':'flow:バックアップ|*更新記録を/当てる|最新の状態',
'排他制御':'flow:Aが更新中|*ロック|Bは待つ',
'デッドロック':'cyc:Aが待つ|Bの資源|Bが待つ|Aの資源',
# ネットワーク
'DNS':'flow:ドメイン名|*DNS|IPアドレス',
'HTTP・HTTPS':'flow:ブラウザ|依頼と返事|Webサーバー',
'TCP/IP':'lay:アプリケーション層|トランスポート層|インターネット層|リンク層',
'OSI参照モデル':'lay:アプリケーション|プレゼンテーション|セッション|トランスポート|ネットワーク|データリンク|物理',
'NAT':'flow:社内/（プライベート）|*NAT|インターネット/（グローバル）',
'ルーター':'flow:ネットワークA|*ルーター|ネットワークB',
'プロキシ':'flow:社内|*プロキシ|インターネット',
'CDN':'flow:利用者|*近くの/CDN|元のサーバー',
'ロードバランサー':'tree:ロードバランサー|サーバー1|サーバー2|サーバー3',
'VPN':'flow:自宅|*暗号化した/トンネル|社内',
'トンネル':'flow:外|*包んで運ぶ|中',
'ファイアウォール':'flow:インターネット|*ファイア/ウォール|社内',
'WAF':'flow:攻撃|*WAF|Webアプリ',
'Cookie・セッション':'flow:ログイン|*Cookie/（ID）|サーバーが/覚える',
'グローバルIPアドレス・プライベートIPアドレス':'cmp:グローバル|世界で1つ|プライベート|社内だけで使う',
'動的IPアドレス・固定IPアドレス':'cmp:動的|つなぐたび変わる|固定|ずっと同じ',
'UDP':'cmp:TCP|確かめて送る|UDP|確かめず速く',
'IPv6':'cmp:IPv4|約43億個|IPv6|ほぼ無限',
# セキュリティ
'暗号化':'flow:平文|*暗号化|暗号文|復号|平文',
'公開鍵暗号':'flow:公開鍵で/暗号化|暗号文|*秘密鍵で/復号',
'共通鍵暗号方式':'flow:鍵Kで/暗号化|暗号文|*同じ鍵Kで/復号',
'認証':'cmp:認証|あなたは誰？|認可|何をしてよい？',
'認可':'cmp:認可|何をしてよい？|認証|あなたは誰？',
'多要素認証':'tree:本人確認|知っている/（パスワード）|持っている/（スマホ）|体/（指紋）',
'シングルサインオン':'tree:1回のログイン|メール|勤怠|経費',
'ゼロトラスト':'cmp:境界型|中は信頼する|ゼロトラスト|毎回確かめる',
'SQLインジェクション':'flow:悪い入力|*SQLに/混ざる|データ流出',
'クロスサイトスクリプティング':'flow:罠の/スクリプト|*ページに/表示|利用者の/画面で実行',
'クロスサイトリクエストフォージェリ':'flow:罠のページ|*勝手な依頼|ログイン中の/サービス',
'中間者攻撃':'flow:利用者|*攻撃者|サーバー',
'DoS攻撃・DDoS攻撃':'flow:多数の機器|*大量の通信|サービス停止',
'フィッシング':'flow:偽のメール|偽のサイト|*パスワード/を盗む',
'ランサムウェア':'flow:侵入|*データを/暗号化|身代金を/要求',
'ハッシュ関数':'flow:データ|*ハッシュ/関数|決まった長さの値',
'デジタル署名':'flow:秘密鍵で/署名|データ＋署名|*公開鍵で/確かめる',
'PKI':'flow:*認証局|電子証明書|サーバー',
'IAP':'flow:社外の/利用者|*IAP/本人確認|社内アプリ',
'OAuth 2.0':'flow:利用者が/許可|*アクセス/トークン|アプリが/APIを使う',
'ホワイトリスト':'cmp:ホワイトリスト|載ったものだけ通す|ブラックリスト|載ったものだけ止める',
'RBAC':'flow:人|*役割|権限',
'踏み台サーバー':'flow:社外|*踏み台|社内サーバー',
'データマスキング':'flow:090-1234-5678|*マスキング|090-****-5678',
# クラウド
'コンテナ':'cmp:仮想マシン|OSごと用意|コンテナ|アプリと部品だけ',
'仮想マシン':'cmp:仮想マシン|OSごと用意|コンテナ|アプリと部品だけ',
'仮想化':'tree:1台の機械|仮想マシン1|仮想マシン2|仮想マシン3',
'サーバーレス':'flow:イベント|*関数が動く|終われば止まる',
'Kubernetes':'tree:Kubernetes|コンテナ|コンテナ|コンテナ',
'IaC':'flow:構成を/コードで書く|*ツール|サーバー群',
'リージョン・アベイラビリティゾーン':'tree:リージョン|AZ1|AZ2|AZ3',
'責任共有モデル':'lay:データ・設定~利用者|アプリ・OS~契約による|機器・建物~事業者',
'VPC':'tree:VPC|パブリック/サブネット|プライベート/サブネット',
'Docker':'flow:Dockerfile|*イメージ|コンテナ',
'コンテナイメージ':'flow:Dockerfile|*イメージ|コンテナ',
'レジストリ':'flow:イメージを/作る|*レジストリ|本番で/取り出す',
# AI
'機械学習':'flow:データ|学習|*モデル|予測',
'学習・推論':'cmp:学習|AIを作る|推論|AIを使う',
'教師あり学習':'cmp:教師あり|正解つきで学ぶ|教師なし|正解なしで学ぶ',
'教師なし学習':'cmp:教師なし|正解なしで学ぶ|教師あり|正解つきで学ぶ',
'生成AI':'flow:指示/（プロンプト）|*生成AI|文章・画像',
'RAG':'flow:質問|*資料を/探す|LLMが回答',
'ファインチューニング':'flow:基盤モデル|*追加データ/で学習|専用モデル',
'埋め込み':'flow:文章|*埋め込み|数字の並び',
'AIエージェント':'cyc:考える|道具を使う|結果を見る',
'ツール呼び出し':'flow:LLM|*道具を/選ぶ|結果を/返す',
'MCP':'tree:AIアプリ|ファイル|DB|業務サービス',
'プロンプトインジェクション':'flow:隠れた指示|AIが読む|*意図しない/動き',
'過学習':'cmp:ちょうどよい|新しいデータも当たる|過学習|練習だけ当たる',
'エバル':'flow:問題集|AIが回答|*自動で採点',
# UI・UX
'ワイヤーフレーム':'flow:*ワイヤー/フレーム|モックアップ|プロトタイプ',
'モックアップ':'flow:ワイヤー/フレーム|*モックアップ|プロトタイプ',
'プロトタイプ':'flow:ワイヤー/フレーム|モックアップ|*プロトタイプ',
'デザイントークン':'flow:プリミティブ/blue-500|*セマンティック/primary|部品',
'ユーザビリティテスト':'flow:課題を出す|*操作を/観察|改善',
'デザイン思考':'flow:共感|定義|発想|試作|テスト',
'レスポンシブデザイン':'cmp:パソコン|横に並べる|スマホ|縦に並べる',
# PM
'WBS':'tree:プロジェクト|設計|実装|テスト',
'クリティカルパス':'flow:作業A/3日|作業B/5日|作業C/2日',
'リスク対応':'tree:リスク対応|回避|低減|移転|受容',
}
INK = '#2b2f36'
def lines(s): return s.split('/')
def label(x, y, s, fs, color=INK, bold=False):
    ls = lines(s); lh = fs * 1.15; y0 = y - (len(ls) - 1) * lh / 2
    fl = '' if color == INK else f' fill="{color}"'
    return ''.join(f'<text x="{x:.1f}" y="{y0 + i * lh:.1f}" font-size="{fs:.1f}"{fl}{" font-weight=\"700\"" if bold else ""}>{E(l)}</text>' for i, l in enumerate(ls))
def fs_for(s, w, mx=12):
    n = max(len(l) for l in lines(s)); return max(6.0, min(mx, (w - 6) / max(n, 1)))
def box(x, y, w, h, s, hl=False, fs=None):
    fs = fs or fs_for(s, w)
    st = 'h' if hl else 'n'
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" class="{st}"/>' + label(x + w / 2, y + h / 2, s, fs, '#fff' if hl else INK, hl)
ARW = '<defs><marker id="a{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="f"/></marker></defs>'
def arrow(x1, y1, x2, y2, k): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="l" marker-end="url(#a{k})"/>'
def flow(items, k):
    n = len(items); g = 16; w = min(110, (W - g * (n - 1)) / n); x0 = (W - (w * n + g * (n - 1))) / 2; H = 46; h = 38; y = 4
    fs = min(fs_for(s.lstrip('*'), w) for s in items)
    out = [ARW.format(k=k)]
    for i, s in enumerate(items):
        x = x0 + i * (w + g); out.append(box(x, y, w, h, s.lstrip('*'), s.startswith('*'), fs))
        if i < n - 1: out.append(arrow(x + w + 1, y + h / 2, x + w + g - 1, y + h / 2, k))
    return H, ''.join(out)
def cmp(a, k):
    lt, ln, rt, rn = a; H = 50; w = 170; out = []
    for i, (t, d) in enumerate(((lt, ln), (rt, rn))):
        x = i * (W - w)
        out.append(f'<rect x="{x}" y="2" width="{w}" height="44" rx="5" class="n"/>')
        out.append(f'<rect x="{x}" y="2" width="{w}" height="19" rx="5" class="f"/><rect x="{x}" y="14" width="{w}" height="7" class="f"/>')
        out.append(label(x + w / 2, 11.5, t, fs_for(t, w, 12), '#fff', True))
        out.append(label(x + w / 2, 34, d, fs_for(d, w, 12)))
    out.append(label(W / 2, 24, '⇔', 16, '#5a6475'))
    return H, ''.join(out)
def lay(items, k):
    n = len(items); rh = 18 if n <= 4 else 15; H = n * rh + 2; out = []; LW = 300; LX = (W - LW) / 2
    for i, s in enumerate(items):
        name, _, note = s.partition('~'); y = 2 + i * rh
        out.append(f'<rect x="{LX}" y="{y}" width="{LW}" height="{rh - 2}" rx="3" class="{"n" if i % 2 else "w"}"/>')
        fs = min(11.5, rh * .66)
        if note:
            out.append(label(LX + LW * .32, y + (rh - 2) / 2, name, fs, INK, True)); out.append(label(LX + LW * .78, y + (rh - 2) / 2, note, fs * .95, '#5a6475'))
        else:
            out.append(label(W / 2, y + (rh - 2) / 2, name, fs, INK, True))
    return H, ''.join(out)
def cyc(items, k):
    import math
    n = len(items); H = 66; cx, cy, rx, ry = W / 2, 33, 120, 21; bw, bh = 100, 24; out = [ARW.format(k=k)]
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" class="d"/>')
    pts = [(cx + rx * math.cos(-math.pi / 2 + 2 * math.pi * i / n), cy + ry * math.sin(-math.pi / 2 + 2 * math.pi * i / n)) for i in range(n)]
    if n == 4: pts = [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]
    fs = min(fs_for(s, bw) for s in items)
    for i, (x, y) in enumerate(pts):
        out.append(box(max(0, min(W - bw, x - bw / 2)), max(0, min(H - bh, y - bh / 2)), bw, bh, items[i], i == 0, fs))
    return H, ''.join(out)
def tree(a, k):
    root, kids = a[0], a[1:]; n = len(kids); H = 62; g = 12; w = min(110, (W - g * (n - 1)) / n); x0 = (W - (w * n + g * (n - 1))) / 2; rw = 150
    out = [box((W - rw) / 2, 2, rw, 22, root, True, fs_for(root, rw, 12))]
    fs = min(fs_for(s, w, 12) for s in kids)
    for i, s in enumerate(kids):
        x = x0 + i * (w + g)
        out.append(f'<path d="M{W / 2:.1f} 24 V30 H{x + w / 2:.1f} V36" class="k"/>')
        out.append(box(x, 36, w, 26, s, False, fs))
    return H, ''.join(out)
def brk(name):
    if len(name) > 7 and '・' in name: return name.replace('・', '・/', 1)
    if len(name) > 6 and not name.isascii() and ' ' not in name:
        m = len(name) // 2
        return name[:m] + '/' + name[m:]
    return name
def fs_w(s, w, mx):
    # 英字は日本語の文字の約半分の幅で数える
    n = max(sum(.56 if c.isascii() else 1 for c in l) for l in lines(s)); return max(6.0, min(mx, (w - 8) / max(n, 1)))
def rmap(a, k):
    # 関係図：この語（左）から、関連する語（右）へ
    a = [x.replace('/', '∕') for x in a]   # 語の名前の「/」は改行にしない
    root, rels = a[0], a[1:5]; H = 40; rw = 118; g = 10; out = [ARW.format(k=k)]
    out.append(box(0, 4, rw, 32, brk(root), True, fs_w(brk(root), rw, 12)))
    n = len(rels); x1 = rw + 26; w = (W - x1 - g * (n - 1)) / n
    out.append(arrow(rw + 2, 20, x1 - 4, 20, k))
    for i, r in enumerate(rels):
        out.append(f'<rect x="{x1 + i * (w + g):.1f}" y="6" width="{w:.1f}" height="28" rx="14" class="w"/>' + label(x1 + i * (w + g) + w / 2, 20, brk(r), min(11, fs_w(brk(r), w, 11))))
    return H, ''.join(out)
def svg(term, k, rels=None):
    sp = SPEC.get(term)
    if not sp and rels: sp = 'rmap:' + '|'.join([term] + list(rels))
    if not sp: return ''
    t, _, body = sp.partition(':'); a = body.split('|')
    H, inner = {'flow': flow, 'cmp': cmp, 'lay': lay, 'cyc': cyc, 'tree': tree, 'rmap': rmap}[t](a, k)
    return f'<svg class="dgs" viewBox="-2 -2 {W + 4} {H + 4}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{E(term)}の図">{inner}</svg>'

def spec(term, rels=None):
    sp = SPEC.get(term)
    if not sp and rels:
        sp = 'rmap:' + '|'.join(x.replace('/', '∕') for x in [term] + list(rels)[:4])
    return sp or ''
