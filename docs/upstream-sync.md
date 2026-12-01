# 上流への追従とパッチの更新

上流のリリースやブランチから、必要な機能と互換性を確認して基準を選び、タグまたはコミット SHA を [変更点](../mednafen_akiyan_fork.md) に記録します。既定の `akiyan` は、採用した基準を親とする独自コミット1件です。

現在の基準は公式配布の `upstream/1.32.1` です。`main` に取り込み履歴を残しています。公式配布アーカイブを取り込むときは SHA-256 を照合し、そのコミットに `upstream/<バージョン>` タグを付けます。 [公式リリース](https://mednafen.github.io/releases/)・[本体フォーク](https://github.com/akiyan/mednafen/tree/akiyan)

1. 本体で `git fetch origin` を実行し、現在公開されている `origin/akiyan` の SHA を控えます。
2. 上流に追従する場合は、選んだ基準コミットの上に独自コミットを cherry-pick します。機能の追加や修正は、その独自コミットに amend します。
3. ビルドと [スモークテスト](https://github.com/akiyan/mednafen/blob/akiyan/Documentation/saturn-automation.md) を確認し、[変更点](../mednafen_akiyan_fork.md) を更新します。ops を先に push します。
4. 独自コミットのメッセージを、変更点ページの URL だけにします。

   ```text
   https://github.com/akiyan/mednafen-ops/blob/main/mednafen_akiyan_fork.md
   ```

5. `git rev-parse akiyan^` が採用した基準の SHA と一致することを確認します。現在の基準は `git rev-parse 'upstream/1.32.1^{commit}'` で確認できます。取り込み履歴や基準のタグを更新した場合はそれらも公開します。`akiyan` を更新するときは、手順1の SHA を `--force-with-lease=refs/heads/akiyan:<SHA>` に指定します。
