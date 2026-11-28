from pathlib import Path

folder = Path("test_files")
folder.mkdir(exist_ok=True)

(folder / "apple.txt").write_text("hello world")
(folder / "apple_copy.txt").write_text("hello world")
(folder / "notes.txt").write_text("Python is fun")

print("Test files created!")