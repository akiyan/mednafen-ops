# Mednafen akiyan フォークの変更点

公式配布の Mednafen 1.32.1 を `upstream/1.32.1` として取り込み、Saturn の開発・検証向けの差分を `akiyan` に1コミット載せています。 [公式リリース](https://mednafen.github.io/releases/)・[採用した上流との差分](https://github.com/akiyan/mednafen/compare/6eeebeed8896fa9b153840888a377bd469113577...akiyan)

## フレーム指定の再生と録画

- `-ss.batch-frames` で、指定したフレーム数をウィンドウなしで待ち時間を挟まず実行します。
- `-ss.input-script` で、1P デジタルパッドの押下開始フレーム、保持フレーム数、同時押しを指定できます。
- 最終画面を PNG に保存し、名前を指定してセーブステートを保存・読み込みできます。Mednafen の MOV・WAV 録画をヘッドレス実行でも使えます。
- 自動時計設定が有効な場合、起動時の Saturn の時計を 2000-01-01 00:00:00 に設定します。セーブステートを読み込んだときは、その状態の時計で再開します。

## マスター SH-2 の GDB 操作

POSIX の Saturn デバッガー有効ビルドでは、`-ss.gdb-stdio` で GDB を標準入出力に接続できます。命令アドレスでのブレーク、続行、ステップ、割り込みに対応します。レジスタと BIOS・ワーク RAM は読み取り専用です。入力スクリプトやセーブステートを指定してデバッグを始められます。

操作オプションの詳細と、自作の試験用ファームウェア・ディスクを生成して実行するスモークテストは、本体側を参照してください。 [本体の仕様と検証手順](https://github.com/akiyan/mednafen/blob/akiyan/Documentation/saturn-automation.md)

フォークのコミットメッセージにはこのページの URL を記載します。 [更新手順](docs/upstream-sync.md)
