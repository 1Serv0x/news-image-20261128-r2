[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/news-image-20261128) [![competition](https://make.fun/c/news-image-20261128/badge.svg)](https://make.fun/c/news-image-20261128)

# Sum up 28 November's world news in one image

Entry for the [news-image-20261128 bounty on make.fun](https://make.fun/c/news-image-20261128) — sum up 28 November's world news in one image.

## The image

`entry.png` is a single 1024×1024 front page covering 28 November 2026: 34 verified stories across 7 regions, drawn from live news sources checked on the day. No headline or detail is invented — every story was verified against a live source before it went on the page.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` (stdlib only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/front-page.png` and self-checks that the output is a valid PNG identical in size to the source. It writes nothing into the script directory, so it runs fine with a read-only repo.
