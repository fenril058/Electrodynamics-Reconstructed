# Electrodynamics Reconstructed（仮）

電磁気学の再構成 — 幾何学・量子応答・回路理論

物理学の大学院生・研究者を対象に、古典電磁気学の幾何学的構造、物質の微視的な電磁応答、回路理論への縮約を一貫した体系として解説する公開教科書プロジェクト。三分冊・約620ページを初期目安とするが、章立て・分量・タイトルは暫定。

## 開始地点

- [企画と理論上の論点](docs/PROJECT_BRIEF.md)
- [全32章の構成案](docs/OUTLINE.md)
- [研究課題と検証計画](docs/RESEARCH.md)
- [文献調査の出発点](docs/REFERENCES.md)
- [執筆・AI協働規約](AGENTS.md)

現時点では企画段階。本文・数式・文献は著者による検証を経て公開する。過去の議論を整理した引継ぎ資料であり、確定済みの教科書本文でも新規性を確認した研究成果でもない。

教科書の完成と、著者自身の理解を深め新しい問いを発見することを同等に重視する。
[ロードマップ](docs/ROADMAP.md)で議論の出発点を確認し、著者と整理した内容を[研究ノート](notes/README.md)に残す。

ライセンスは著者が決めるまで未確定。

## 執筆環境

現在の各巻は日本語、数式、相互参照、引用を検査するための最小原稿。
Linux（x86_64・aarch64）と Apple Silicon Mac の Nix Flakes 環境では、次のコマンドで3巻をビルドして検査できる。

```sh
nix develop --no-update-lock-file -c just check
```

第1巻だけを生成する場合は末尾の `just check` を `just build 1` に変更する。
出力先は `build/volume1/volume1.pdf`。
既存の TeX 環境を使う場合や変更を監視する場合は[ビルド手順](docs/BUILD.md)を参照。

## 理論設計の検討資料

- [初期レビューと検証すべき問題](docs/THEORY_REVIEW.md)
- [未決定の規約と候補](docs/CONVENTIONS.md)
- [著者による決定の記録方法](docs/decisions/README.md)
- [探究する問いと章の依存関係](docs/ROADMAP.md)
