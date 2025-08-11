import argparse
import concurrent.futures
import sys
from typing import List, Tuple
import yt_dlp

AUDIO_MODE = "audio"
VIDEO_MODE = "video"

def _ydl_opts(mode: str) -> dict:
    if mode == AUDIO_MODE:
        return {
            "format": "bestaudio/best",
            "outtmpl": "%(title)s.%(ext)s",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }
    # VIDEO_MODE
    return {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": "%(title)s.%(ext)s",
        "merge_output_format": "mp4",
    }

def _parse_url_mode(raw: str, default_mode: str) -> Tuple[str, str]:
    """
    Allow per-URL override: ...#a or ...#v (case-insensitive).
    """
    s = raw.strip()
    if s.lower().endswith("#a"):
        return s[:-2], AUDIO_MODE
    if s.lower().endswith("#v"):
        return s[:-2], VIDEO_MODE
    return s, default_mode

def _download_one(url: str, mode: str) -> None:
    try:
        with yt_dlp.YoutubeDL(_ydl_opts(mode)) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"[ERR] {url} -> {e}", flush=True)

def run_batch(urls: List[str], default_mode: str, workers: int) -> None:
    # resolve per-URL modes
    pairs = [_parse_url_mode(u, default_mode) for u in urls]
    if workers <= 0:
        workers = min(8, len(pairs)) if pairs else 1
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_download_one, url, mode) for url, mode in pairs]
        for f in concurrent.futures.as_completed(futs):
            _ = f.result()

def interactive() -> None:
    # If user pastes URL at the first prompt, treat it as 1 URL
    first = input("Enter number of links (or paste a URL): ").strip()
    urls: List[str] = []

    # URL pasted directly
    if first.lower().startswith("http"):
        urls = [first]
        # choose mode
        choice = input("(V)ideo MP4 or (A)udio MP3 [V/A]: ").strip().upper() or "V"
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, mode, workers=1)
        return

    # Otherwise expect a count
    try:
        n = int(first)
        if n < 1:
            print("Count must be >= 1")
            return
    except ValueError:
        print("Invalid input. Provide a number or paste a URL.")
        return

    for i in range(n):
        urls.append(input(f"Enter URL {i+1}/{n}: ").strip())

    choice = input("(V) all MP4, (A) all MP3, (C)ustom per URL [V/A/C]: ").strip().upper() or "V"
    if choice == "C":
        # use #a or #v suffix per URL
        print("Tip: you can suffix each URL with #a (audio) or #v (video).")
        per_url = []
        for u in urls:
            fmt = input(f"Format for {u} (V/A) [V]: ").strip().upper() or "V"
            per_url.append(u + ("#a" if fmt == "A" else "#v"))
        run_batch(per_url, default_mode=VIDEO_MODE, workers=min(8, len(per_url)))
    else:
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, default_mode=mode, workers=min(8, len(urls)))

def main(argv: List[str]) -> None:
    p = argparse.ArgumentParser(
        prog="ytdl",
        description="Simple yt-dlp wrapper. Per-URL override with #a or #v."
    )
    p.add_argument("urls", nargs="*", help="One or more URLs. Use #a or #v for per-URL mode override.")
    p.add_argument("-m", "--mode", choices=[AUDIO_MODE, VIDEO_MODE], default=VIDEO_MODE,
                   help="Default mode for all URLs (overridden by #a/#v). Default: video.")
    p.add_argument("-w", "--workers", type=int, default=0,
                   help="Max concurrent downloads (default auto: up to 8).")
    args = p.parse_args(argv)

    if args.urls:
        run_batch(args.urls, default_mode=args.mode, workers=args.workers)
    else:
        interactive()

if __name__ == "__main__":
    main(sys.argv[1:])
import argparse
import concurrent.futures
import sys
from typing import List, Tuple
import yt_dlp

AUDIO_MODE = "audio"
VIDEO_MODE = "video"

def _ydl_opts(mode: str) -> dict:
    if mode == AUDIO_MODE:
        return {
            "format": "bestaudio/best",
            "outtmpl": "%(title)s.%(ext)s",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }
    # VIDEO_MODE
    return {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": "%(title)s.%(ext)s",
        "merge_output_format": "mp4",
    }

def _parse_url_mode(raw: str, default_mode: str) -> Tuple[str, str]:
    """
    Allow per-URL override: ...#a or ...#v (case-insensitive).
    """
    s = raw.strip()
    if s.lower().endswith("#a"):
        return s[:-2], AUDIO_MODE
    if s.lower().endswith("#v"):
        return s[:-2], VIDEO_MODE
    return s, default_mode

def _download_one(url: str, mode: str) -> None:
    try:
        with yt_dlp.YoutubeDL(_ydl_opts(mode)) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"[ERR] {url} -> {e}", flush=True)

def run_batch(urls: List[str], default_mode: str, workers: int) -> None:
    # resolve per-URL modes
    pairs = [_parse_url_mode(u, default_mode) for u in urls]
    if workers <= 0:
        workers = min(8, len(pairs)) if pairs else 1
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_download_one, url, mode) for url, mode in pairs]
        for f in concurrent.futures.as_completed(futs):
            _ = f.result()

def interactive() -> None:
    # If user pastes URL at the first prompt, treat it as 1 URL
    first = input("Enter number of links (or paste a URL): ").strip()
    urls: List[str] = []

    # URL pasted directly
    if first.lower().startswith("http"):
        urls = [first]
        # choose mode
        choice = input("(V)ideo MP4 or (A)udio MP3 [V/A]: ").strip().upper() or "V"
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, mode, workers=1)
        return

    # Otherwise expect a count
    try:
        n = int(first)
        if n < 1:
            print("Count must be >= 1")
            return
    except ValueError:
        print("Invalid input. Provide a number or paste a URL.")
        return

    for i in range(n):
        urls.append(input(f"Enter URL {i+1}/{n}: ").strip())

    choice = input("(V) all MP4, (A) all MP3, (C)ustom per URL [V/A/C]: ").strip().upper() or "V"
    if choice == "C":
        # use #a or #v suffix per URL
        print("Tip: you can suffix each URL with #a (audio) or #v (video).")
        per_url = []
        for u in urls:
            fmt = input(f"Format for {u} (V/A) [V]: ").strip().upper() or "V"
            per_url.append(u + ("#a" if fmt == "A" else "#v"))
        run_batch(per_url, default_mode=VIDEO_MODE, workers=min(8, len(per_url)))
    else:
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, default_mode=mode, workers=min(8, len(urls)))

def main(argv: List[str]) -> None:
    p = argparse.ArgumentParser(
        prog="ytdl",
        description="Simple yt-dlp wrapper. Per-URL override with #a or #v."
    )
    p.add_argument("urls", nargs="*", help="One or more URLs. Use #a or #v for per-URL mode override.")
    p.add_argument("-m", "--mode", choices=[AUDIO_MODE, VIDEO_MODE], default=VIDEO_MODE,
                   help="Default mode for all URLs (overridden by #a/#v). Default: video.")
    p.add_argument("-w", "--workers", type=int, default=0,
                   help="Max concurrent downloads (default auto: up to 8).")
    args = p.parse_args(argv)

    if args.urls:
        run_batch(args.urls, default_mode=args.mode, workers=args.workers)
    else:
        interactive()

if __name__ == "__main__":
    main(sys.argv[1:])
import argparse
import concurrent.futures
import sys
from typing import List, Tuple
import yt_dlp

AUDIO_MODE = "audio"
VIDEO_MODE = "video"

def _ydl_opts(mode: str) -> dict:
    if mode == AUDIO_MODE:
        return {
            "format": "bestaudio/best",
            "outtmpl": "%(title)s.%(ext)s",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }
    # VIDEO_MODE
    return {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": "%(title)s.%(ext)s",
        "merge_output_format": "mp4",
    }

def _parse_url_mode(raw: str, default_mode: str) -> Tuple[str, str]:
    """
    Allow per-URL override: ...#a or ...#v (case-insensitive).
    """
    s = raw.strip()
    if s.lower().endswith("#a"):
        return s[:-2], AUDIO_MODE
    if s.lower().endswith("#v"):
        return s[:-2], VIDEO_MODE
    return s, default_mode

def _download_one(url: str, mode: str) -> None:
    try:
        with yt_dlp.YoutubeDL(_ydl_opts(mode)) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"[ERR] {url} -> {e}", flush=True)

def run_batch(urls: List[str], default_mode: str, workers: int) -> None:
    # resolve per-URL modes
    pairs = [_parse_url_mode(u, default_mode) for u in urls]
    if workers <= 0:
        workers = min(8, len(pairs)) if pairs else 1
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_download_one, url, mode) for url, mode in pairs]
        for f in concurrent.futures.as_completed(futs):
            _ = f.result()

def interactive() -> None:
    # If user pastes URL at the first prompt, treat it as 1 URL
    first = input("Enter number of links (or paste a URL): ").strip()
    urls: List[str] = []

    # URL pasted directly
    if first.lower().startswith("http"):
        urls = [first]
        # choose mode
        choice = input("(V)ideo MP4 or (A)udio MP3 [V/A]: ").strip().upper() or "V"
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, mode, workers=1)
        return

    # Otherwise expect a count
    try:
        n = int(first)
        if n < 1:
            print("Count must be >= 1")
            return
    except ValueError:
        print("Invalid input. Provide a number or paste a URL.")
        return

    for i in range(n):
        urls.append(input(f"Enter URL {i+1}/{n}: ").strip())

    choice = input("(V) all MP4, (A) all MP3, (C)ustom per URL [V/A/C]: ").strip().upper() or "V"
    if choice == "C":
        # use #a or #v suffix per URL
        print("Tip: you can suffix each URL with #a (audio) or #v (video).")
        per_url = []
        for u in urls:
            fmt = input(f"Format for {u} (V/A) [V]: ").strip().upper() or "V"
            per_url.append(u + ("#a" if fmt == "A" else "#v"))
        run_batch(per_url, default_mode=VIDEO_MODE, workers=min(8, len(per_url)))
    else:
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, default_mode=mode, workers=min(8, len(urls)))

def main(argv: List[str]) -> None:
    p = argparse.ArgumentParser(
        prog="ytdl",
        description="Simple yt-dlp wrapper. Per-URL override with #a or #v."
    )
    p.add_argument("urls", nargs="*", help="One or more URLs. Use #a or #v for per-URL mode override.")
    p.add_argument("-m", "--mode", choices=[AUDIO_MODE, VIDEO_MODE], default=VIDEO_MODE,
                   help="Default mode for all URLs (overridden by #a/#v). Default: video.")
    p.add_argument("-w", "--workers", type=int, default=0,
                   help="Max concurrent downloads (default auto: up to 8).")
    args = p.parse_args(argv)

    if args.urls:
        run_batch(args.urls, default_mode=args.mode, workers=args.workers)
    else:
        interactive()

if __name__ == "__main__":
    main(sys.argv[1:])
import argparse
import concurrent.futures
import sys
from typing import List, Tuple
import yt_dlp

AUDIO_MODE = "audio"
VIDEO_MODE = "video"

def _ydl_opts(mode: str) -> dict:
    if mode == AUDIO_MODE:
        return {
            "format": "bestaudio/best",
            "outtmpl": "%(title)s.%(ext)s",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }
    # VIDEO_MODE
    return {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": "%(title)s.%(ext)s",
        "merge_output_format": "mp4",
    }

def _parse_url_mode(raw: str, default_mode: str) -> Tuple[str, str]:
    """
    Allow per-URL override: ...#a or ...#v (case-insensitive).
    """
    s = raw.strip()
    if s.lower().endswith("#a"):
        return s[:-2], AUDIO_MODE
    if s.lower().endswith("#v"):
        return s[:-2], VIDEO_MODE
    return s, default_mode

def _download_one(url: str, mode: str) -> None:
    try:
        with yt_dlp.YoutubeDL(_ydl_opts(mode)) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"[ERR] {url} -> {e}", flush=True)

def run_batch(urls: List[str], default_mode: str, workers: int) -> None:
    # resolve per-URL modes
    pairs = [_parse_url_mode(u, default_mode) for u in urls]
    if workers <= 0:
        workers = min(8, len(pairs)) if pairs else 1
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_download_one, url, mode) for url, mode in pairs]
        for f in concurrent.futures.as_completed(futs):
            _ = f.result()

def interactive() -> None:
    # If user pastes URL at the first prompt, treat it as 1 URL
    first = input("Enter number of links (or paste a URL): ").strip()
    urls: List[str] = []

    # URL pasted directly
    if first.lower().startswith("http"):
        urls = [first]
        # choose mode
        choice = input("(V)ideo MP4 or (A)udio MP3 [V/A]: ").strip().upper() or "V"
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, mode, workers=1)
        return

    # Otherwise expect a count
    try:
        n = int(first)
        if n < 1:
            print("Count must be >= 1")
            return
    except ValueError:
        print("Invalid input. Provide a number or paste a URL.")
        return

    for i in range(n):
        urls.append(input(f"Enter URL {i+1}/{n}: ").strip())

    choice = input("(V) all MP4, (A) all MP3, (C)ustom per URL [V/A/C]: ").strip().upper() or "V"
    if choice == "C":
        # use #a or #v suffix per URL
        print("Tip: you can suffix each URL with #a (audio) or #v (video).")
        per_url = []
        for u in urls:
            fmt = input(f"Format for {u} (V/A) [V]: ").strip().upper() or "V"
            per_url.append(u + ("#a" if fmt == "A" else "#v"))
        run_batch(per_url, default_mode=VIDEO_MODE, workers=min(8, len(per_url)))
    else:
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, default_mode=mode, workers=min(8, len(urls)))

def main(argv: List[str]) -> None:
    p = argparse.ArgumentParser(
        prog="ytdl",
        description="Simple yt-dlp wrapper. Per-URL override with #a or #v."
    )
    p.add_argument("urls", nargs="*", help="One or more URLs. Use #a or #v for per-URL mode override.")
    p.add_argument("-m", "--mode", choices=[AUDIO_MODE, VIDEO_MODE], default=VIDEO_MODE,
                   help="Default mode for all URLs (overridden by #a/#v). Default: video.")
    p.add_argument("-w", "--workers", type=int, default=0,
                   help="Max concurrent downloads (default auto: up to 8).")
    args = p.parse_args(argv)

    if args.urls:
        run_batch(args.urls, default_mode=args.mode, workers=args.workers)
    else:
        interactive()

if __name__ == "__main__":
    main(sys.argv[1:])
import argparse
import concurrent.futures
import sys
from typing import List, Tuple
import yt_dlp

AUDIO_MODE = "audio"
VIDEO_MODE = "video"

def _ydl_opts(mode: str) -> dict:
    if mode == AUDIO_MODE:
        return {
            "format": "bestaudio/best",
            "outtmpl": "%(title)s.%(ext)s",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }
    # VIDEO_MODE
    return {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": "%(title)s.%(ext)s",
        "merge_output_format": "mp4",
    }

def _parse_url_mode(raw: str, default_mode: str) -> Tuple[str, str]:
    """
    Allow per-URL override: ...#a or ...#v (case-insensitive).
    """
    s = raw.strip()
    if s.lower().endswith("#a"):
        return s[:-2], AUDIO_MODE
    if s.lower().endswith("#v"):
        return s[:-2], VIDEO_MODE
    return s, default_mode

def _download_one(url: str, mode: str) -> None:
    try:
        with yt_dlp.YoutubeDL(_ydl_opts(mode)) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"[ERR] {url} -> {e}", flush=True)

def run_batch(urls: List[str], default_mode: str, workers: int) -> None:
    # resolve per-URL modes
    pairs = [_parse_url_mode(u, default_mode) for u in urls]
    if workers <= 0:
        workers = min(8, len(pairs)) if pairs else 1
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_download_one, url, mode) for url, mode in pairs]
        for f in concurrent.futures.as_completed(futs):
            _ = f.result()

def interactive() -> None:
    # If user pastes URL at the first prompt, treat it as 1 URL
    first = input("Enter number of links (or paste a URL): ").strip()
    urls: List[str] = []

    # URL pasted directly
    if first.lower().startswith("http"):
        urls = [first]
        # choose mode
        choice = input("(V)ideo MP4 or (A)udio MP3 [V/A]: ").strip().upper() or "V"
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, mode, workers=1)
        return

    # Otherwise expect a count
    try:
        n = int(first)
        if n < 1:
            print("Count must be >= 1")
            return
    except ValueError:
        print("Invalid input. Provide a number or paste a URL.")
        return

    for i in range(n):
        urls.append(input(f"Enter URL {i+1}/{n}: ").strip())

    choice = input("(V) all MP4, (A) all MP3, (C)ustom per URL [V/A/C]: ").strip().upper() or "V"
    if choice == "C":
        # use #a or #v suffix per URL
        print("Tip: you can suffix each URL with #a (audio) or #v (video).")
        per_url = []
        for u in urls:
            fmt = input(f"Format for {u} (V/A) [V]: ").strip().upper() or "V"
            per_url.append(u + ("#a" if fmt == "A" else "#v"))
        run_batch(per_url, default_mode=VIDEO_MODE, workers=min(8, len(per_url)))
    else:
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, default_mode=mode, workers=min(8, len(urls)))

def main(argv: List[str]) -> None:
    p = argparse.ArgumentParser(
        prog="ytdl",
        description="Simple yt-dlp wrapper. Per-URL override with #a or #v."
    )
    p.add_argument("urls", nargs="*", help="One or more URLs. Use #a or #v for per-URL mode override.")
    p.add_argument("-m", "--mode", choices=[AUDIO_MODE, VIDEO_MODE], default=VIDEO_MODE,
                   help="Default mode for all URLs (overridden by #a/#v). Default: video.")
    p.add_argument("-w", "--workers", type=int, default=0,
                   help="Max concurrent downloads (default auto: up to 8).")
    args = p.parse_args(argv)

    if args.urls:
        run_batch(args.urls, default_mode=args.mode, workers=args.workers)
    else:
        interactive()

if __name__ == "__main__":
    main(sys.argv[1:])
import argparse
import concurrent.futures
import sys
from typing import List, Tuple
import yt_dlp

AUDIO_MODE = "audio"
VIDEO_MODE = "video"

def _ydl_opts(mode: str) -> dict:
    if mode == AUDIO_MODE:
        return {
            "format": "bestaudio/best",
            "outtmpl": "%(title)s.%(ext)s",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }
    # VIDEO_MODE
    return {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": "%(title)s.%(ext)s",
        "merge_output_format": "mp4",
    }

def _parse_url_mode(raw: str, default_mode: str) -> Tuple[str, str]:
    """
    Allow per-URL override: ...#a or ...#v (case-insensitive).
    """
    s = raw.strip()
    if s.lower().endswith("#a"):
        return s[:-2], AUDIO_MODE
    if s.lower().endswith("#v"):
        return s[:-2], VIDEO_MODE
    return s, default_mode

def _download_one(url: str, mode: str) -> None:
    try:
        with yt_dlp.YoutubeDL(_ydl_opts(mode)) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"[ERR] {url} -> {e}", flush=True)

def run_batch(urls: List[str], default_mode: str, workers: int) -> None:
    # resolve per-URL modes
    pairs = [_parse_url_mode(u, default_mode) for u in urls]
    if workers <= 0:
        workers = min(8, len(pairs)) if pairs else 1
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_download_one, url, mode) for url, mode in pairs]
        for f in concurrent.futures.as_completed(futs):
            _ = f.result()

def interactive() -> None:
    # If user pastes URL at the first prompt, treat it as 1 URL
    first = input("Enter number of links (or paste a URL): ").strip()
    urls: List[str] = []

    # URL pasted directly
    if first.lower().startswith("http"):
        urls = [first]
        # choose mode
        choice = input("(V)ideo MP4 or (A)udio MP3 [V/A]: ").strip().upper() or "V"
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, mode, workers=1)
        return

    # Otherwise expect a count
    try:
        n = int(first)
        if n < 1:
            print("Count must be >= 1")
            return
    except ValueError:
        print("Invalid input. Provide a number or paste a URL.")
        return

    for i in range(n):
        urls.append(input(f"Enter URL {i+1}/{n}: ").strip())

    choice = input("(V) all MP4, (A) all MP3, (C)ustom per URL [V/A/C]: ").strip().upper() or "V"
    if choice == "C":
        # use #a or #v suffix per URL
        print("Tip: you can suffix each URL with #a (audio) or #v (video).")
        per_url = []
        for u in urls:
            fmt = input(f"Format for {u} (V/A) [V]: ").strip().upper() or "V"
            per_url.append(u + ("#a" if fmt == "A" else "#v"))
        run_batch(per_url, default_mode=VIDEO_MODE, workers=min(8, len(per_url)))
    else:
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, default_mode=mode, workers=min(8, len(urls)))

def main(argv: List[str]) -> None:
    p = argparse.ArgumentParser(
        prog="ytdl",
        description="Simple yt-dlp wrapper. Per-URL override with #a or #v."
    )
    p.add_argument("urls", nargs="*", help="One or more URLs. Use #a or #v for per-URL mode override.")
    p.add_argument("-m", "--mode", choices=[AUDIO_MODE, VIDEO_MODE], default=VIDEO_MODE,
                   help="Default mode for all URLs (overridden by #a/#v). Default: video.")
    p.add_argument("-w", "--workers", type=int, default=0,
                   help="Max concurrent downloads (default auto: up to 8).")
    args = p.parse_args(argv)

    if args.urls:
        run_batch(args.urls, default_mode=args.mode, workers=args.workers)
    else:
        interactive()

if __name__ == "__main__":
    main(sys.argv[1:])
import argparse
import concurrent.futures
import sys
from typing import List, Tuple
import yt_dlp

AUDIO_MODE = "audio"
VIDEO_MODE = "video"

def _ydl_opts(mode: str) -> dict:
    if mode == AUDIO_MODE:
        return {
            "format": "bestaudio/best",
            "outtmpl": "%(title)s.%(ext)s",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }
    # VIDEO_MODE
    return {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": "%(title)s.%(ext)s",
        "merge_output_format": "mp4",
    }

def _parse_url_mode(raw: str, default_mode: str) -> Tuple[str, str]:
    """
    Allow per-URL override: ...#a or ...#v (case-insensitive).
    """
    s = raw.strip()
    if s.lower().endswith("#a"):
        return s[:-2], AUDIO_MODE
    if s.lower().endswith("#v"):
        return s[:-2], VIDEO_MODE
    return s, default_mode

def _download_one(url: str, mode: str) -> None:
    try:
        with yt_dlp.YoutubeDL(_ydl_opts(mode)) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"[ERR] {url} -> {e}", flush=True)

def run_batch(urls: List[str], default_mode: str, workers: int) -> None:
    # resolve per-URL modes
    pairs = [_parse_url_mode(u, default_mode) for u in urls]
    if workers <= 0:
        workers = min(8, len(pairs)) if pairs else 1
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_download_one, url, mode) for url, mode in pairs]
        for f in concurrent.futures.as_completed(futs):
            _ = f.result()

def interactive() -> None:
    # If user pastes URL at the first prompt, treat it as 1 URL
    first = input("Enter number of links (or paste a URL): ").strip()
    urls: List[str] = []

    # URL pasted directly
    if first.lower().startswith("http"):
        urls = [first]
        # choose mode
        choice = input("(V)ideo MP4 or (A)udio MP3 [V/A]: ").strip().upper() or "V"
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, mode, workers=1)
        return

    # Otherwise expect a count
    try:
        n = int(first)
        if n < 1:
            print("Count must be >= 1")
            return
    except ValueError:
        print("Invalid input. Provide a number or paste a URL.")
        return

    for i in range(n):
        urls.append(input(f"Enter URL {i+1}/{n}: ").strip())

    choice = input("(V) all MP4, (A) all MP3, (C)ustom per URL [V/A/C]: ").strip().upper() or "V"
    if choice == "C":
        # use #a or #v suffix per URL
        print("Tip: you can suffix each URL with #a (audio) or #v (video).")
        per_url = []
        for u in urls:
            fmt = input(f"Format for {u} (V/A) [V]: ").strip().upper() or "V"
            per_url.append(u + ("#a" if fmt == "A" else "#v"))
        run_batch(per_url, default_mode=VIDEO_MODE, workers=min(8, len(per_url)))
    else:
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, default_mode=mode, workers=min(8, len(urls)))

def main(argv: List[str]) -> None:
    p = argparse.ArgumentParser(
        prog="ytdl",
        description="Simple yt-dlp wrapper. Per-URL override with #a or #v."
    )
    p.add_argument("urls", nargs="*", help="One or more URLs. Use #a or #v for per-URL mode override.")
    p.add_argument("-m", "--mode", choices=[AUDIO_MODE, VIDEO_MODE], default=VIDEO_MODE,
                   help="Default mode for all URLs (overridden by #a/#v). Default: video.")
    p.add_argument("-w", "--workers", type=int, default=0,
                   help="Max concurrent downloads (default auto: up to 8).")
    args = p.parse_args(argv)

    if args.urls:
        run_batch(args.urls, default_mode=args.mode, workers=args.workers)
    else:
        interactive()

if __name__ == "__main__":
    main(sys.argv[1:])
import argparse
import concurrent.futures
import sys
from typing import List, Tuple
import yt_dlp

AUDIO_MODE = "audio"
VIDEO_MODE = "video"

def _ydl_opts(mode: str) -> dict:
    if mode == AUDIO_MODE:
        return {
            "format": "bestaudio/best",
            "outtmpl": "%(title)s.%(ext)s",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }
    # VIDEO_MODE
    return {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": "%(title)s.%(ext)s",
        "merge_output_format": "mp4",
    }

def _parse_url_mode(raw: str, default_mode: str) -> Tuple[str, str]:
    """
    Allow per-URL override: ...#a or ...#v (case-insensitive).
    """
    s = raw.strip()
    if s.lower().endswith("#a"):
        return s[:-2], AUDIO_MODE
    if s.lower().endswith("#v"):
        return s[:-2], VIDEO_MODE
    return s, default_mode

def _download_one(url: str, mode: str) -> None:
    try:
        with yt_dlp.YoutubeDL(_ydl_opts(mode)) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"[ERR] {url} -> {e}", flush=True)

def run_batch(urls: List[str], default_mode: str, workers: int) -> None:
    # resolve per-URL modes
    pairs = [_parse_url_mode(u, default_mode) for u in urls]
    if workers <= 0:
        workers = min(8, len(pairs)) if pairs else 1
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_download_one, url, mode) for url, mode in pairs]
        for f in concurrent.futures.as_completed(futs):
            _ = f.result()

def interactive() -> None:
    # If user pastes URL at the first prompt, treat it as 1 URL
    first = input("Enter number of links (or paste a URL): ").strip()
    urls: List[str] = []

    # URL pasted directly
    if first.lower().startswith("http"):
        urls = [first]
        # choose mode
        choice = input("(V)ideo MP4 or (A)udio MP3 [V/A]: ").strip().upper() or "V"
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, mode, workers=1)
        return

    # Otherwise expect a count
    try:
        n = int(first)
        if n < 1:
            print("Count must be >= 1")
            return
    except ValueError:
        print("Invalid input. Provide a number or paste a URL.")
        return

    for i in range(n):
        urls.append(input(f"Enter URL {i+1}/{n}: ").strip())

    choice = input("(V) all MP4, (A) all MP3, (C)ustom per URL [V/A/C]: ").strip().upper() or "V"
    if choice == "C":
        # use #a or #v suffix per URL
        print("Tip: you can suffix each URL with #a (audio) or #v (video).")
        per_url = []
        for u in urls:
            fmt = input(f"Format for {u} (V/A) [V]: ").strip().upper() or "V"
            per_url.append(u + ("#a" if fmt == "A" else "#v"))
        run_batch(per_url, default_mode=VIDEO_MODE, workers=min(8, len(per_url)))
    else:
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, default_mode=mode, workers=min(8, len(urls)))

def main(argv: List[str]) -> None:
    p = argparse.ArgumentParser(
        prog="ytdl",
        description="Simple yt-dlp wrapper. Per-URL override with #a or #v."
    )
    p.add_argument("urls", nargs="*", help="One or more URLs. Use #a or #v for per-URL mode override.")
    p.add_argument("-m", "--mode", choices=[AUDIO_MODE, VIDEO_MODE], default=VIDEO_MODE,
                   help="Default mode for all URLs (overridden by #a/#v). Default: video.")
    p.add_argument("-w", "--workers", type=int, default=0,
                   help="Max concurrent downloads (default auto: up to 8).")
    args = p.parse_args(argv)

    if args.urls:
        run_batch(args.urls, default_mode=args.mode, workers=args.workers)
    else:
        interactive()

if __name__ == "__main__":
    main(sys.argv[1:])
import argparse
import concurrent.futures
import sys
from typing import List, Tuple
import yt_dlp

AUDIO_MODE = "audio"
VIDEO_MODE = "video"

def _ydl_opts(mode: str) -> dict:
    if mode == AUDIO_MODE:
        return {
            "format": "bestaudio/best",
            "outtmpl": "%(title)s.%(ext)s",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }
    # VIDEO_MODE
    return {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": "%(title)s.%(ext)s",
        "merge_output_format": "mp4",
    }

def _parse_url_mode(raw: str, default_mode: str) -> Tuple[str, str]:
    """
    Allow per-URL override: ...#a or ...#v (case-insensitive).
    """
    s = raw.strip()
    if s.lower().endswith("#a"):
        return s[:-2], AUDIO_MODE
    if s.lower().endswith("#v"):
        return s[:-2], VIDEO_MODE
    return s, default_mode

def _download_one(url: str, mode: str) -> None:
    try:
        with yt_dlp.YoutubeDL(_ydl_opts(mode)) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"[ERR] {url} -> {e}", flush=True)

def run_batch(urls: List[str], default_mode: str, workers: int) -> None:
    # resolve per-URL modes
    pairs = [_parse_url_mode(u, default_mode) for u in urls]
    if workers <= 0:
        workers = min(8, len(pairs)) if pairs else 1
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_download_one, url, mode) for url, mode in pairs]
        for f in concurrent.futures.as_completed(futs):
            _ = f.result()

def interactive() -> None:
    # If user pastes URL at the first prompt, treat it as 1 URL
    first = input("Enter number of links (or paste a URL): ").strip()
    urls: List[str] = []

    # URL pasted directly
    if first.lower().startswith("http"):
        urls = [first]
        # choose mode
        choice = input("(V)ideo MP4 or (A)udio MP3 [V/A]: ").strip().upper() or "V"
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, mode, workers=1)
        return

    # Otherwise expect a count
    try:
        n = int(first)
        if n < 1:
            print("Count must be >= 1")
            return
    except ValueError:
        print("Invalid input. Provide a number or paste a URL.")
        return

    for i in range(n):
        urls.append(input(f"Enter URL {i+1}/{n}: ").strip())

    choice = input("(V) all MP4, (A) all MP3, (C)ustom per URL [V/A/C]: ").strip().upper() or "V"
    if choice == "C":
        # use #a or #v suffix per URL
        print("Tip: you can suffix each URL with #a (audio) or #v (video).")
        per_url = []
        for u in urls:
            fmt = input(f"Format for {u} (V/A) [V]: ").strip().upper() or "V"
            per_url.append(u + ("#a" if fmt == "A" else "#v"))
        run_batch(per_url, default_mode=VIDEO_MODE, workers=min(8, len(per_url)))
    else:
        mode = AUDIO_MODE if choice == "A" else VIDEO_MODE
        run_batch(urls, default_mode=mode, workers=min(8, len(urls)))

def main(argv: List[str]) -> None:
    p = argparse.ArgumentParser(
        prog="ytdl",
        description="Simple yt-dlp wrapper. Per-URL override with #a or #v."
    )
    p.add_argument("urls", nargs="*", help="One or more URLs. Use #a or #v for per-URL mode override.")
    p.add_argument("-m", "--mode", choices=[AUDIO_MODE, VIDEO_MODE], default=VIDEO_MODE,
                   help="Default mode for all URLs (overridden by #a/#v). Default: video.")
    p.add_argument("-w", "--workers", type=int, default=0,
                   help="Max concurrent downloads (default auto: up to 8).")
    args = p.parse_args(argv)

    if args.urls:
        run_batch(args.urls, default_mode=args.mode, workers=args.workers)
    else:
        interactive()

if __name__ == "__main__":
    main(sys.argv[1:])

