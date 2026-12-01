# Mednafen の Saturn 開発運用

Mednafen フォークの Linux 向けビルドと、フレーム指定の入力再生・録画、マスター SH-2 の GDB 操作を管理する公開リポジトリです。本体の既定ブランチ `akiyan` は、公式ソースを取り込んだ `main` の上に独自差分を1コミット載せます。 [本体フォーク](https://github.com/akiyan/mednafen/tree/akiyan)

- [フォークの変更点](mednafen_akiyan_fork.md)
- [上流への追従とパッチの更新](docs/upstream-sync.md)

## ビルド

C/C++ コンパイラ、make、pkg-config、SDL2 と zlib の開発パッケージを用意します。FLAC の開発パッケージがある環境では、FLAC を含むディスクイメージも扱えます。GDB を使う場合は SH-2 対応の `gdb-multiarch` を用意します。

```sh
git clone --branch akiyan https://github.com/akiyan/mednafen.git
git clone https://github.com/akiyan/mednafen-ops.git
JOBS=8 ./mednafen-ops/build.sh mednafen
```

既定のバイナリは `mednafen-ops/.local/build/src/mednafen` にできます。`--mednafen` または環境変数 `MEDNAFEN_BIN` でパスを指定できます。ビルド時の第2引数で出力先を指定できます。

## 再生と録画

```sh
python3 mednafen-ops/saturn.py replay /path/to/disc.cue work/scene-check \
  --bios /path/to/firmware.bin --frames 7200 --input /path/to/input.txt --save-state
python3 mednafen-ops/saturn.py replay /path/to/disc.cue work/scene-record \
  --bios /path/to/firmware.bin --frames 600 --from-state work/scene-check/final.mc --record
```

各実行は新しい出力ディレクトリに設定とセーブを作り、PNG と実行ログを保存します。`--record` は映像と音声を `saturn.mov` に保存し、`--save-state` は `final.mc` を保存します。ディスクと BIOS はローカルにあるパスを指定します。

入力ファイルの各行に開始フレーム、何フレーム押し続けるか、ボタン名を書きます。最初のフレームは 0 で、セーブステートから始めた場合も 0 から数えます。行間ではボタンを離します。同時押しは `DOWN+A` のように書きます。 [本体の入出力仕様](https://github.com/akiyan/mednafen/blob/akiyan/Documentation/saturn-automation.md)

## GDB

```sh
python3 mednafen-ops/saturn.py gdb /path/to/disc.cue work/sh2-debug \
  --bios /path/to/firmware.bin --commands /path/to/inspect.gdb --batch
```

対話操作は `--batch` を外して起動します。GDB からマスター SH-2 のレジスタと BIOS・ワーク RAM を読み出し、命令アドレスで停止してステップ実行できます。`--from-state` と `--input` は再生と同じ指定です。セーブステートから始める場合は、CPU のデコード済み PC を更新するため、初回停止の前にマスター SH-2 が2ステップ進みます。

## 公開する内容

本体と ops には汎用の実装、手順、生成した試験データで再現できるテストを置きます。タイトル固有の入力・アドレス・検証記録は利用側のプロジェクトで管理します。BIOS、原盤、セーブ、ログ、キャプチャは各自のローカル作業ディレクトリに置きます。

運用スクリプトは GPL-2.0-or-later です。 [ライセンス](COPYING)
