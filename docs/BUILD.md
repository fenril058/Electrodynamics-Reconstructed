# 原稿のビルド

## 初回の準備

Nix の `nix-command` と `flakes` を有効にし、リポジトリのルートで実行する。
初回は依存関係の取得にネットワーク接続を要する。

```sh
nix develop --no-update-lock-file
just check
```

シェルに入らずに第2巻だけを検査する場合は `nix develop --no-update-lock-file -c just verify 2` を使う。
依存関係を更新する場合に限り `nix flake update nixpkgs` を実行し、全巻をクリーンビルドして lock ファイルの差分を確認する。

Nix を使わない場合は Bash、just、latexmk、LuaLaTeX、jlreq、LuaTeX-ja、原ノ味フォント、amsmath、amssymb、csquotes、BibLaTeX、対応する Biber を用意する。
検査には Poppler の pdfinfo と grep も使う。
この場合、依存関係の版は各自の環境に依存する。

## 操作

| コマンド | 動作 |
|---|---|
| `just all` | 全巻をビルド |
| `just build 2` | 第2巻をビルド |
| `just watch 2` | 第2巻の変更を監視して再ビルド（終了は Ctrl+C） |
| `just verify 2` | 第2巻をビルドして検査 |
| `just check` | 全巻をビルドして検査 |
| `just clean` | build 配下の volume1〜volume3 を削除 |

巻番号には 1、2、3 のいずれかを指定する。
第2巻なら入力は `tex/volume2/main.tex`、出力は `build/volume2/volume2.pdf` となる。
再実行と Biber の起動は latexmk が管理する。
just を使わない場合もルートから次のように実行できる。

```sh
latexmk -norc -r .latexmkrc -outdir=build/volume2 -jobname=volume2 tex/volume2/main.tex
```

## 執筆と検査

共通のパッケージ設定は `tex/common/preamble.tex` に置く。
各巻の執筆を始める際に `sample.tex` の読み込みをその巻の章ファイルの読み込みに置き換える。
入力パスはリポジトリのルートを基準にする。
書誌は `bibliography/references.bib` を共有し、引用番号と文献一覧は巻ごとに生成する。
現在の引用は組版確認用の README だけである。
論文の登録前に[文献管理の方針](REFERENCES.md)を確認する。

検査では PDF のページ数、空でない bbl、最終ログの未解決参照・引用、重複ラベル、欠落文字などを確認する。
Overfull の警告は表示のみとする。
失敗時には該当巻の log と blg を確認する。
組版の目視確認と文献の内容確認は別途行う。

GitHub Actions は main への push、プルリクエスト、手動実行で各巻を独立に検査し、成功した巻の PDF を Artifact に保存する。
公開リポジトリの実行結果に含まれるため、未公開資料を原稿に含めない。
リリースは自動作成しない。
ローカルと CI の比較では、まずページ数、抽出テキスト、引用と数式の位置を確認する。
PDF のバイト単位の一致は保証しない。

## 再現性と回帰テスト

Nix の対象は Linux（x86_64、aarch64）と Apple Silicon Mac である。
`nix flake check --no-build --all-systems` は対象環境ごとの定義を評価する。
各環境での実ビルドは別途必要になる。

just は個人の latexmk 設定を読み込まず、TEXMFHOME と TEXMFCONFIG を build 配下に向ける。
フォントキャッシュや他の環境変数はホストに依存し得る。
latexmk を直接実行する場合は TeX の個人設定にも注意する。

Biber の WARN と ERROR は書誌の欠落を見逃さないよう検査失敗とする。
`bash tests/bibliography.sh` は一時コピーで正常な引用の成功と重複キーの検出を確認する。
CI のビルド失敗時には生成済みの log と blg を診断用 Artifact に7日間保存する。
