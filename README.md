# game-studio

Workspace làm game 2D bằng Godot 4.7, dùng được với mọi AI agent: Claude Code, OpenCode, Codex,
Cursor, Aider…

| Thư mục / file | Là gì |
|---|---|
| `games/<slug>/` | Mỗi game là một repo riêng: framework Claude Code Game Studios + Godot + addon gamekit |
| `AGENTS.md` | **Workflow cho mọi agent** (bản gốc duy nhất). `CLAUDE.md` import nó |
| `LESSONS.md` | Lỗi đã gặp và chỗ đã chặn chúng. Mỗi lần sai, agent sửa rule/công cụ và ghi thêm một dòng |
| `.agents/skills/` | Skill dùng chung (ví dụ `pixel-sprite`). `.claude/skills/` chỉ chứa symlink trỏ về đây |
| `sprite-lab/` | **Sprite Lab**: nơi làm và thử mọi sprite (xem cả animation, thử di chuyển) trước khi đưa vào game. Xem [README](sprite-lab/README.md) |
| `design-web/` | **Design Lab**: dựng và soát màn hình game trên web (1280×720, bàn phím) trước khi port sang Godot. Xem [README](design-web/README.md) |
| `templates/claude-code-game-studios/` | Bản gốc của framework để tạo game mới (không sửa trực tiếp) |
| `tools/gamekit/` | Bộ công cụ: CLI `gamekit`, pipeline sprite LPC, pixel art, build/export. Xem [README](tools/gamekit/README.md) |
| `tools/gdgraph/` | Index GDScript cho `graphify` (graphify không đọc `.gd`). Xem [README](tools/gdgraph/README.md) |
| `tools/gpuhost/` | Kết nối máy GPU `desktop-kndgm60` qua SSH tunnel để chạy ComfyUI/art nặng. Xem [README](tools/gpuhost/README.md) |
| `tools/lpc-generator/` | Bộ tạo nhân vật LPC (web app) |

## Các game

| Game | Phiên bản | Trạng thái | Chi tiết |
|---|---|---|---|
| **Bách Ải** (`bach-ai`) | 0.7.1 | bản demo đầu tiên, tag `v0.7.1-demo`; Android, Web, Linux, Windows | [README](games/bach-ai/README.md) · [ghi chú phát hành](games/bach-ai/docs/releases/v0.7.1-demo.md) |
| Thất Tinh Ấn (`that-tinh-an`) | 0.1.0 | prototype, có build Android | [README](games/that-tinh-an/README.md) |
| Đom Đóm Đêm Mưa (`dom-dom-dem-mua`) | 0.1.0 | prototype đầu tiên của workspace | [README](games/dom-dom-dem-mua/README.md) |

`gamekit list` luôn cho danh sách và phiên bản mới nhất.

## Bắt đầu nhanh

```bash
gamekit doctor                          # kiểm tra máy đã đủ công cụ chưa (và link của agent)
gamekit list                            # danh sách game

gamekit new space-miner "Space Miner"   # tạo game mới
cd games/space-miner                    # mở agent ở đây (claude / opencode / codex …) rồi /prototype hoặc /start

gamekit run bach-ai                     # chơi
gamekit test bach-ai                    # chạy test
gamekit export bach-ai                  # build Linux + Windows + Web → games/<g>/builds/dist/

sprite-lab/serve-viewer.sh              # dashboard http://localhost:8765/sprite-lab/games.html (mọi game: kỹ năng, quái, clip trong game)

design-web/setup.sh                     # lần đầu: font + tool tham khảo cho Design Lab
design-web/serve.sh                     # http://localhost:8770/design-web/ (mọi game, mọi màn, mọi hướng)
```

Trong một thư mục game có thể bỏ tên game (`gamekit test`) hoặc dùng `make help`.

## Ra yêu cầu cho agent

Cứ nói yêu cầu bằng lời thường. [AGENTS.md](AGENTS.md) có bảng điều phối, để agent tự chọn công cụ phù hợp.
Ví dụ:

- "Làm cho tôi game bắn thiên thạch": `gamekit new` rồi `/prototype`.
- "Thêm nhân vật hiệp sĩ vào game": dùng bộ tạo LPC rồi `gamekit sprites`.
- "Vẽ một nhân vật/quái/icon pixel art": skill `pixel-sprite`, làm trong Sprite Lab. Gồm `gamekit art new <tên>`,
  sửa `gen.py`, `gamekit art run <tên>`, thử bằng `gamekit art shot <tên> sheet|move` (mọi animation + bản thử
  di chuyển). Khi game cần mới `gamekit art promote <tên> <game>`.
- "Game khó quá": chỉnh `assets/data/*.json`, rồi test và chụp màn hình.
- "Thiết kế lại menu/màn hình": dựng bản thử ở `design-web/` trước, chốt bằng ảnh 1280×720, rồi mới port sang Godot.
- "Xuất bản web để đưa lên itch.io": `gamekit export <g> Web` rồi `gamekit smoke-web`.
- "Xuất APK để chơi trên điện thoại": theo mục "Build cho Android" trong README của game; luôn chạy thử trên
  emulator (`-gpu host`) và chụp màn hình trước khi giao.

## Phát hành một bản

1. Tăng `config/version` trong `project.godot` (với Android, cả `version/name` và `version/code` trong `export_presets.cfg`).
2. `gamekit ui-shots <g>` → `gamekit export <g>` (tự chạy test, chặn khi test fail) → `gamekit smoke-web <g>`.
3. APK: `godot --export-debug "Android"` (bản chơi thử) rồi cài lên emulator để xem.
4. Viết `games/<g>/docs/releases/v<phiên bản>.md`, cập nhật README của game, commit, gắn tag
   `v<phiên bản>` và push.
5. Trên GitHub: tạo Release từ tag, đính kèm các file trong `games/<g>/builds/dist/` (thư mục `builds/` không
   nằm trong git).

Muốn làm việc sâu với một game (thiết kế, sprint, review), nên mở agent **ngay trong** `games/<slug>/`.
Với Claude Code, hook và quy tắc của framework chỉ có hiệu lực khi mở ở đó.

## Thêm skill hoặc sửa hướng dẫn cho agent

- Hướng dẫn: sửa `AGENTS.md`. Không viết vào `CLAUDE.md`.
- Skill mới: tạo `.agents/skills/<tên>/SKILL.md`, rồi chạy `gamekit agents-link`.
- Kiểm tra: `gamekit doctor` (hoặc `gamekit agents-link --check`).
