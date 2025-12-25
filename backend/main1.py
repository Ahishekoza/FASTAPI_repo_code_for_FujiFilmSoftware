from fastapi import FastAPI, HTTPException
from fastapi.responses import PlainTextResponse   # ← this gives you nice vertical output
from pathlib import Path
import re

app = FastAPI(
    title="Mail Log IP Scanner",
    description="Shows unexpected IPs vertically (one per line)",
    version="1.0"
)

LOG_FILE = r"C:\fullstack-app\maillog.prod"

KNOWN_IPS = {
    "192.168.100.109", "192.168.100.151", "192.168.100.152", "192.168.100.153",
    "192.168.100.154", "192.168.100.169", "192.168.100.170", "192.168.100.171",
    "192.168.100.172", "192.168.101.46",  "192.168.101.47",  "192.168.101.48",
    "192.168.101.49",  "192.168.101.50",  "192.168.101.51",  "192.168.101.52",
    "192.168.101.53",  "192.168.101.54",  "192.168.101.55"
}

def scan_log() -> str:
    path = Path(LOG_FILE)
    if not path.exists():
        raise HTTPException(status_code=404, detail=f"Log file not found: {LOG_FILE}")

    ip_pattern = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
    all_ips = set()

    with path.open('r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            for ip in ip_pattern.findall(line):
                if all(0 <= int(o) <= 255 for o in ip.split('.')):
                    all_ips.add(ip)

    unexpected_ips = sorted(all_ips - KNOWN_IPS)

    # Build clean vertical output
    lines = []
    lines.append("=" * 50)
    lines.append(f"UNEXPECTED IPs FOUND: {len(unexpected_ips)}")
    lines.append(f"Total IPs in log     : {len(all_ips)}")
    lines.append(f"Known allowed IPs    : {len(KNOWN_IPS)}")
    lines.append("=" * 50)
    lines.append("")  # empty line

    if unexpected_ips:
        for ip in unexpected_ips:
            lines.append(ip)
    else:
        lines.append("No unexpected IPs found. All good!")

    lines.append("")
    lines.append(f"Scan completed at: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    return "\n".join(lines)

# Health check
@app.get("/")
async def root():
    return {"message": "Mail log scanner is running. Go to /scan"}

# Main endpoint — now returns clean vertical text
@app.get("/scan", response_class=PlainTextResponse)
async def scan():
    """
    Returns all unexpected IPs vertically (one per line) as plain text.
    Open in browser — super easy to read and copy!
    """
    result = scan_log()
    return PlainTextResponse(result)

# Run with: python main.py
if __name__ == "__main__":
    import uvicorn
    print("Server starting...")
    print("Open → http://127.0.0.1:8000/scan")
    