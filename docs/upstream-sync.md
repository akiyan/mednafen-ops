# 上流への追従とパッチの更新

本体の `main` は公式ソースの取り込み履歴です。公式配布アーカイブの SHA-256 を照合し、取り込んだコミットに `upstream/<バージョン>` タグを付けます。既定の `akiyan` は、その基準コミットを親とする独自コミット1件です。 [公式リリース](https://mednafen.github.io/releases/)・[本体フォーク](https://github.com/akiyan/mednafen/tree/akiyan)

1. 本体で `git fetch origin` を実行し、現在公開されている `origin/akiyan` の SHA を控えます。
2. 上流に追従する場合は、新しい公式ソースを `main` に取り込み、基準コミットの上に独自コミットを cherry-pick します。機能の追加や修正は、その独自コミットに amend します。
3. ビルドと [スモークテスト](https://github.com/akiyan/mednafen/blob/akiyan/Documentation/saturn-automation.md) を確認し、[変更点](../mednafen_akiyan_fork.md) を更新します。ops を先に push します。
4. 独自コミットのメッセージを、変更点ページの URL だけにします。

   ```text
   https://github.com/akiyan/mednafen-ops/blob/main/mednafen_akiyan_fork.md
   ```

5. `git rev-parse akiyan^` と `git rev-parse main` が同じ SHA を返すことを確認します。上流を更新した場合は `main` と新しいタグを公開します。`akiyan` を更新するときは、手順1の SHA を `--force-with-lease=refs/heads/akiyan:<SHA>` に指定します。
