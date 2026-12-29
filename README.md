
---

# write_read.py

A Python program that writes text to a file, then reads back the first characters and shows the file position.

### How It Works

The program opens `d.txt` in write mode `"w"` and writes `Hello,there`. Then it opens the file again in read mode `"r"`, reads the first 3 characters with `f.read(3)`, and prints the current position with `f.tell()`. Both files are opened with `with`, so they close automatically.

### Features

- Writing to a file with mode `"w"`
- Reading part of a file with `read(3)`
- File position with `tell()`
- Safe file handling with `with`

### How to Run

```bash
python write_read.py
```

### Example

```

Hel

3
```
