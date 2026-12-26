# Record snapshot: (2 boxes, 24 spaces)

This package compares only the cell (2 boxes, 24 spaces) of the Sokoban Max Moves Archive. The page says: "Best guesses are in italics and proven best for the column are in bold."

## Fetch

One plain GET with curl, User-Agent `V3R1T4S-check`.

| when (UTC) | URL | HTTP | sha256 of the bytes fetched |
|---|---|---|---|
| 2026-12-26T20:21:03Z | https://sokoban-max-moves.herokuapp.com/ | 200 | a15ddd27927f8cb3d0ed7f113d2360af67fa9b5f293546ab27e29ec9fa8c27fe |

Selected response headers: `content-type: text/html; charset=utf-8`, `date: Sat, 26 Dec 2026 20:21:03 GMT`, `server: Heroku`. The bytes are identical (same sha256) to the copy saved when the board was found earlier on 2026-12-26.

## Extracted cell

- Row "2 Boxes", column "24" under "Spaces": value **127**, wrapped in italics, so it is a best guess and the cell is open for this target.
- The cell's link label decodes (base64) to "1.24 Spaces, 2 Boxes.qqwref.", which confirms the column alignment. The "2 Boxes" row header spans two columns, so counting cells without the header span shifts that row by one.
- This package: 130 player steps, and 130 > 127.

The page itself is not included (third-party content). Anyone can re-fetch the URL and read the cell.
