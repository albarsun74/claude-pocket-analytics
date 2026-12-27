# Project notes for Claude

Offline spending tracker: Python + Kivy, all code in `main.py`, SQLite storage.
Target device: Samsung F70e (720x1600). Run with `python main.py`.

## Things to watch
- `month_summary()` returns rows as (amount, category, date, refund_check, item_name). Update every unpacking if this changes.
- `CutButton` draws its own shape, so its KV rule must keep `background_color` transparent.
- Kivy has no `Polygon` graphics instruction. Use `Mesh`.
- `update_home_boxes()` swallows all exceptions, which hides bugs. Log them while debugging.
- `database.db` is stored beside the code. On Android, move it to `App.user_data_dir` (and migrate existing data) so updates keep it.
- Never commit `database.db` or exported CSV files.
