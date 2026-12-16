# Frozen Shiqu material

The six original HTML previews and manuscript were kept outside the repository. The review used all 44 exported images in 13 original contact sheets (up to four per sheet, left to right), the rendered captions and endings, and the source manuscripts. The PNG bytes and captions were compared with the corresponding HTML exports. Reviewers could inspect the contact sheets, not the full-size PNGs. [Checksums](sha256.txt) identify the exact common inputs including the [evidence cards](evidence.md).

The cards summarize historical checks from the original Shiqu review, including disagreements with the manuscripts. They omit recommendations on pacing and panel count. Every condition had the same corrections available. Accuracy here measures how well reviewers handle available evidence, not how many newly discovered facts they could find through research.

## Preparing a replay

Run `python3 prepare.py INPUT WORK` from the benchmark folder. INPUT contains six numbered subdirectories in the order below, each containing `source.md`, `captions.txt` and `sheet1.jpg`, `sheet2.jpg`, with one extra `sheet3.jpg` for story 6. Each text file begins with the story name. Use a new empty WORK directory. Compare the printed hashes before running. The original inputs remain private.

| Order | Story | Original panels |
| --- | --- | ---: |
| 1 | 烛影斧声 | 6 |
| 2 | 东宫惊变 | 8 |
| 3 | 夺命红丸 | 6 |
| 4 | 刺马 | 8 |
| 5 | 帝后末日 | 6 |
| 6 | 刺宋 | 10 |
