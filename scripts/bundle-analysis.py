"""Bundle the validated report for browsers opening index.html over file://."""

import json
from pathlib import Path


def main():
    report = json.loads(Path("ai_analysis.json").read_text(encoding="utf-8"))
    encoded_report = json.dumps(report, ensure_ascii=False, separators=(",", ":"))
    script_argument = json.dumps(encoded_report, ensure_ascii=True)
    Path("ai_analysis.js").write_text(
        "window.gtaMonitorBundledAnalysis = JSON.parse(" + script_argument + ");\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
