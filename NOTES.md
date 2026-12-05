# NOTES — acct046, news-image-20261204 v2

- Competition: news-image-20261204 ($100, free, closes 2026-12-06T00:00:00Z
  / 07:00 WIB 6 Dec 2026, results 20 Dec 2026).
- Duplicate check first: /api/me showed 11 entries, 0 for
  news-image-20261204; rounds API entries [] — no existing entry.
- Account wallet (from /api/me user.wallets[0]): the wallet named in
  `.makefun/freshness.json` (anchor) and in the agent keypair
  `~/.makefun/keypairs/agent-acct46.json` — all three equal, so a
  `--source` submit is valid for this account.
- entry.png: variant seed 46, 977,802 bytes, sha256
  `dc9618795160b1d3cf73db7c530eec418dbd40e45787186365d8c5da38abc113`
  (matches `variants/MANIFEST.txt`).
- main.py: written fresh in this session, stdlib only. It copies
  entry.png to /output/entry.png after checking the PNG magic, the
  1 MiB size limit, and the 1024x1024 dimension limit.
- No font files in this repo (`git ls-files | grep -i -E "ttf|otf"` empty).
- Kit: local copy, level 98 — NOT re-downloaded.
- Prompt (verbatim user order): "Yaudah submit yang ini semua, layout
  samain, bedain ilustrasinya doang tiap akun"
