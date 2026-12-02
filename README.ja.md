# operational-art-skills

![目標を作戦の連なりに。サイバーセキュリティと事業のための7つのスキル](docs/banner.png)

[English](README.md) | 日本語

作戦術をサイバーセキュリティと事業に当てはめる Claude のスキル集です。目標を作戦の連なりに落とし込む、計画の前に問題を枠組みにする、主導権を取り保つ、防御を組み立てる、相手のキャンペーンを読む、任せる、細部まで計画して判断する、の七つを扱います。

スキルは次の出典に基づき、それぞれを区別して書いています。

- 米陸軍の現行ドクトリン（2026年12月時点で確認）: ADP 3-0 *Operations*（2025年）、ADP 5-0 *The Operations Process*、ADP 6-0 *Command and Control*（2026年7月）、ADP 3-90 *Offense and Defense*、ADP 3-37 *Protection*（2026年）、ADP 2-0 *Intelligence*（2026年）、ADP 3-13 *Information*、FM 3-0 *Operations*（2025年）、FM 5-0 *Planning and Orders Production*（2024年、2025年の Change 1 を含む）、FM 3-12 *Cyberspace and Electromagnetic Warfare Operations*（2025年）
- 統合ドクトリン: JP 5-0 *Joint Planning*（2020年12月）。作戦デザイン、重心分析、レッドチームに使っています
- *Handbook of Military Sciences*（Springer、2026年、CC BY 4.0）。作戦術と軍のサイバー作戦に対する学術的な批判として使っています
- 孫子『兵法』Lionel Giles 英訳（1910年）
- 宮本武蔵『五輪書』。国立国会図書館デジタルコレクションの1931年の刊本で照合しました
- 旧陸軍の『戦闘綱要草案』（1926年）、『戦闘綱要』（1929年）、『作戦要務令』（1938年）の「指揮の要訣」と、その変遷とボイドとの比較を論じた樋口俊作の論考2本（2023年）。日本の組織でミッション・コマンドを使うときのために使っています

Handbook 全体を扱う [military-sciences-skills](https://github.com/01rabbit/military-sciences-skills) の姉妹リポジトリです。あちらは出典を Handbook 一つに絞り、こちらは作戦を軸にドクトリン、古典、Handbook を組み合わせています。

## スキル

| スキル | 使う場面 |
|---|---|
| [campaign-design](skills-ja/campaign-design/SKILL.md) | セキュリティ戦略や事業目標を、作戦術の要素を使って数か月から数年の作戦の連なりに落とし込む |
| [operational-design-and-reframing](skills-ja/operational-design-and-reframing/SKILL.md) | 計画の前に環境と問題を枠組みにし、作戦構想を書き、計画の落とし穴を避け、進み具合を測り、何が起きたら枠組みを組み直すかを先に決める |
| [initiative-and-tempo](skills-ja/initiative-and-tempo/SKILL.md) | 主導権をどう取り保ち、どれだけ速く動くかを決める（インシデント対応のテンポ、不完全な情報での判断、成功の生かし方、移行、予備） |
| [defense-in-depth](skills-ja/defense-in-depth/SKILL.md) | 防御の特性と型、防護の原則、ミッションスレッド防御、脅威ハンティング、日米のアクティブディフェンスの法的な限界をもとに、防御を設計・点検する |
| [adversary-campaign-analysis](skills-ja/adversary-campaign-analysis/SKILL.md) | ドクトリンの脅威の手法と撃破メカニズムで、攻撃者や競合のキャンペーンを全体として読む（CTI、脅威モデリング、レッドチームの計画） |
| [mission-command](skills-ja/mission-command/SKILL.md) | 意図を書き、ミッション型の命令を出し、統制の度合いを決め、情報の要求を判断に結びつけ、自分の指揮統制を守り、システムが劣化したときの指揮を計画する |
| [planning-and-decision](skills-ja/planning-and-decision/SKILL.md) | デザインの後の詳細な計画を立てる。事実と前提、行動方針とウォーゲーム、リスクの判断、判断点と判断支援、ランニング・エスティメート、リハーサル、実行中の判断、評価計画を扱う |

## スキルの書き方

各スキルは、出典が述べていることと、それをセキュリティや事業にどう当てはめるかを分けて書いています。出典に基づく記述には必ず引用を付けています。

| 出典 | 引用の形 |
|---|---|
| 陸軍ドクトリン | （ADP 3-0, 4-17）＝文書名、段落番号 |
| 統合ドクトリン | （JP 5-0, IV-25）＝文書名、ページ |
| Handbook of Military Sciences | （第3章） |
| 孫子 | （Sunzi VI.28）＝Giles 訳の第VI篇第28節 |
| 五輪書 | （五輪書・火之巻「枕をおさふる事」）＝巻と項目 |
| 旧陸軍の典令範 | （戦闘綱要草案 第六）（戦闘綱要草案 綱領第五）＝典範名と条 |
| 樋口の論考 | （樋口 2023a）（樋口 2023b） |

サイバーセキュリティと事業への当てはめには、英語版では "Application (by analogy)"、日本語版では「当てはめ（類推）」と明記しています。これはこのリポジトリによる類推で、出典の主張ではありません。古典はドクトリンと並べる語彙として使い、格言として飾ることはしていません。Handbook 自身も、孫子の格言が戦場でどこまで役に立つかを疑問視しています（第3章）。

### 扱う範囲

攻撃の概念は、相手を理解するためと、自分の環境を認可のもとで試すための道具として扱っています。脆弱性を突く技術や、所有していないシステムへの行為は書いていません。アクティブディフェンスについては、自分のネットワークの外での対処行動は、命じられたときに国のサイバー部隊が行うものとする FM 3-12 に従っています。ハックバックを民間の防御者ができることの外に置くのはドクトリンではなく法律です。日本では、2025年に成立した能動的サイバー防御の法律が、これらの権限を警察と自衛隊に与えています。

## 検証

スキルを改訂する前に、[docs/sources.json](docs/sources.json) にある文書はすべて、前付けから索引まで通読しました。そのうえで、スキル中のすべての引用を、引用先の段落と前後の段落に照らして確かめています。

長い内容は各スキルの `references/` に置いています。下の検証は SKILL.md とあわせてこれらのファイルも対象にしています。


`scripts/check.py` はスキルの形式を確かめ、各スキルの英語版と日本語版が同じ出典の集合を引用しているかを照合します。プルリクエストのたびに実行されます。

`scripts/verify_sources.py` は、手元に置いた出典の原文とすべての引用を突き合わせます。ドクトリンの段落と孫子の節が実在するか、五輪書の項目が見つかるか、ドクトリン・孫子・Handbook の言葉として引いた文がそのまま原文にあるかを調べます。原文はリポジトリに含めていないので、この検証は手元で実行します。

```sh
python3 scripts/verify_sources.py 原文テキストのフォルダ
```

陸軍ドクトリンは armypubs.army.mil から、JP 5-0 は米海兵隊の公開サイトから取得し、いずれも `pdftotext -layout` でテキストにしました。文書が改訂されると段落番号が変わることがあります。どのバージョンを読んだかは [docs/sources.json](docs/sources.json) に記録しています。

## インストール

### claude.ai

[Releases](../../releases) から使いたいスキルの zip をダウンロードし、Claude の設定のスキルの項目からアップロードしてください。`<skill-name>.zip` が英語版、`<skill-name>-ja.zip` が日本語版です。どちらも同じスキル名で入るので、スキルごとにどちらか一方を選んでください。自分で zip を作るには次を実行します。

```sh
python3 scripts/package.py
```

### Claude Code

```sh
cp -r skills/* ~/.claude/skills/                # 英語版をすべてのプロジェクトで使う
cp -r skills-ja/* ~/.claude/skills/             # 日本語版をすべてのプロジェクトで使う
```

## リポジトリの構成

```
skills/<skill-name>/SKILL.md      スキル（英語版）
skills-ja/<skill-name>/SKILL.md   同じスキル（日本語版）
skills*/<skill-name>/references/  各スキルが参照する詳しい内容
docs/sources.json                 出典、読んだバージョン、引用の形
docs/coverage.md                  出典とスキルの対応表（自動生成）
scripts/check.py                  形式の検証と、英日の引用の照合
scripts/verify_sources.py         手元の原文との引用・引用文の照合
scripts/package.py                dist/*.zip を作る
```

## ライセンスと出典

スキルは CC BY 4.0 で公開しています（[LICENSE](LICENSE)）。出典ごとのライセンスと必要な表示は [NOTICE.md](NOTICE.md) を参照してください。
