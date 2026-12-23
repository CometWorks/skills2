Catalog of utility scripts:

- `uv run search_game_code.py [options] <category> <symbol_type> <patterns...>` - Search the code index (run with no args for full help)
- `uv run index_code.py <source_root_path> <output_directory>` - Rebuild the code index
- `uv run test_index_code.py` - Unit tests of the code indexer, no preparation needed
- `uv run check_index.py [--content] <CodeIndex>` - Report whether the code (or content) index is complete; exit 0 ok, 2 missing or broken. Preparation uses it to decide whether re-indexing is needed
- `hierarchy_tree.py` - Helper module for generating hierarchy tree text files (used by the indexer)
- `uv run copy_content.py <GameRoot>/GameData/Vanilla/Content` - Copy game content files (used by the preparation script)
- `uv run index_content.py <content_dir> <decompiled_dir> <output_dir>` - Rebuild the content index (`content_index.csv`)
- `uv run check_version.py [--print|--write] <Game2> [<Data>]` - Detect the game version from the binaries (used by the preparation script)
- `uv run hash_game_files.py --write|--verify <GameRoot> Data` - Record or verify the SHA256 of every original game file (see [GameFileHashes.md](GameFileHashes.md))
- `./verify_game_files.sh` / `VerifyGameFiles.bat` - Verify the installed game files against `Data/game_files.json`
