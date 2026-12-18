from pathlib import Path

downloads = Path.home() / "Downloads"
for arq in downloads.iterdir():
    print(arq.name, arq.suffix)