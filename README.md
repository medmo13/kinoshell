# KinoShell

A **SQL-queryable, lossless visual terminal flight recorder** written in pure Blood (`v0.0.22`).

One single `.db` SQLite 3 file stores:
- **Lossless RFC 9043 FFV1 v3.4 video frames** (`Rgb8`, slice CRC-32 verified) of every terminal update,
- **SQLite FTS5 full-text search index** (`unicode61`) over rendered VT500 screen text,
- **`OSC 133` semantic command-boundary marks** (`A`/`B`/`C`/`D`) indexed by exit code,
- **Automatic POSIX password-prompt redaction** via `pty.LineMode.is_password_prompt`,
- **Frame-to-frame screen diffs**, terminal **`replay`**, **100% pure-Blood animated GIF89a export**, and arbitrary **SQL queries** — with zero `ffmpeg`, zero `sqlite3`, and zero OBS.

<div align="center">
  <img src="assets/demo.gif" alt="KinoShell live PTY recording decoded from lossless FFV1 frames inside SQLite" width="85%" />
  <br />
  <sub>Full video: <a href="assets/demo.mp4"><code>assets/demo.mp4</code></a></sub>
</div>

<div align="center">
  <img src="assets/kinoshell_demo.png" alt="KinoShell frames, 101.6x lossless FFV1 compression, and sub-1.4 ms FTS5 query latencies" width="100%" />
</div>

---

## Install (Linux x86-64)

```sh
curl -fsSL https://github.com/medmo13/kinoshell/releases/download/v0.0.2/kinoshell-0.0.2-linux-x86_64.tar.gz | tar -xz
./kinoshell --version
```

---

## Measured Demo Results (`out/demo.db`)

Recorded live from `bash examples/demo_session.sh` (`80×24` cells → `960×432 px` RGB8):

| Metric | Result |
|---|---|
| **Binary size** (`libc.so.6` + `libm.so.6` only) | **6.4 MiB** (`6,664,176 B`, bundles full SQLite 3 + FTS5 + VT500 + FFV1 + PNG + PTY) |
| **Raw `Rgb8` frames (10 frames)** | `12,441,600` bytes (`11.87 MiB`) |
| **Lossless FFV1 v3.4 (`crc=true`)** | **`122,356` bytes** (**`101.6×`** lossless compression) |
| **Entire SQLite + FTS5 + FFV1 `.db`** | **`172 KiB`** |
| **`kinoshell diff` (`#2` → `#8`)** | **`1.17 ms`** median (min `0.97 ms`) |
| **`kinoshell info`** | **`1.32 ms`** median (min `1.17 ms`) |
| **`kinoshell query "panic"` (FTS5)** | **`1.35 ms`** median (min `1.07 ms`) |
| **`kinoshell frame` (CRC-32 FFV1 → PNG)** | **`13.98 ms`** median (min `12.01 ms`) |

---

## Usage

```sh
# Record any command inside a real PTY into one portable SQLite 3 .db file
./kinoshell rec -o demo.db --rows 24 --cols 80 -- bash examples/demo_session.sh

# Inspect metadata and lossless FFV1 compression ratio
./kinoshell info demo.db

# Full-text search via SQLite FTS5 and export matching CRC-verified frames as PNG
./kinoshell query demo.db "panic" --export-png frames/

# Export a single frame or diff any two frames
./kinoshell frame demo.db 8 -o panic.png
./kinoshell diff demo.db 2 8

# List OSC 133 command-boundary marks (filter to failing commands with --nonzero)
./kinoshell marks demo.db
./kinoshell marks demo.db --nonzero --json

# Replay the session in your terminal
./kinoshell replay demo.db --speed 2.0

# Export a looping animated GIF89a in 100% pure Blood (zero ffmpeg)
./kinoshell gif demo.db -o demo.gif

# Run arbitrary SQL directly against your recorded terminal session
./kinoshell sql demo.db "SELECT id, ts_ms, LENGTH(ffv1_packet) FROM frames ORDER BY id"
```

---

## Architecture

Collides 5 Blood `v0.0.22` packages in one executable:
- `pkg/pty` — cross-platform PTY spawn + `ICANON`/`ECHO` password-prompt detection (`pty.c` on POSIX)
- `pkg/vt` — full VT500/xterm emulator with truecolor SGR, dirty-row tracking, and scrollback
- `pkg/ffv1` — pure-Blood RFC 9043 FFV1 v3.4 lossless encoder/decoder with slice CRC-32
- `pkg/bsqlite` — pure-Blood SQLite 3 + FTS5 engine
- `pkg/image` — pure-Blood PNG encoder

---

## Honest Caveats

- **Password redaction:** `pty.LineMode.is_password_prompt` detects canonical no-echo (`sudo`, `ssh`, `read -s`) on POSIX only; raw TUIs and Windows ConPTY return `Unknown`.
- **Font:** Embedded 5×7 printable ASCII bitmap font (`12×18` cells); non-ASCII characters render as `?` in video frames while full UTF-8 is preserved in `screen_text` / FTS5.
- **No external container muxer:** FFV1 packets live directly inside SQLite `BLOB` rows (export to `.mkv` is future work).

---

## Build & Test

Requires Blood `v0.0.22` and Clang 16+ (`BLOOD_CC` if not in `PATH`):

```sh
blood check
blood test core/core_tests.blood
blood build kinoshell.main -o kinoshell
```

## License

MIT — see [LICENSE](LICENSE).
