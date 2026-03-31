# Bash Script Obfuscator

A collection of progressively stronger obfuscators for Bash scripts. These tools are designed to make scripts harder to read and analyze while keeping output fully text-based and copy-pastable.

---

## Overview

This project provides multiple versions of a Bash obfuscator with increasing complexity:

| Version | Features                                           |
| ------- | -------------------------------------------------- |
| v1      | Basic encoding + wrapper                           |
| v2      | Readable output + chunking                         |
| v3      | Randomization + noise                              |
| v4      | Anti-debugging                                     |
| v5      | Strong obfuscation (shuffling, indirect execution) |
| v6      | Advanced (self-mutation, staged decoding, decoys)  |

---

## Requirements

* Python 3.x
* Bash (Linux/macOS)

---

## Usage

### Paste input

```bash
python3 obfuscate.py < input.sh > obf.sh
```

### File input

```bash
python3 obfuscate.py < ~/Downloads/test.sh > obf.sh
```

### Make executable

```bash
chmod +x obf.sh
```

---

# Releases

---

## v1 — Basic Obfuscator

### Features

* Base64 encoding
* Simple eval wrapper

### Notes

* Minimal protection
* Easily reversible

---

## v2 — Readable Obfuscator

### Features

* Base64 + gzip
* Payload split into readable chunks
* Heredoc embedding

### Notes

* Fully copy-pastable
* Works with complex scripts

---

## v3 — Randomized Obfuscator

### Features

* Random variable names
* Fake functions
* Noise injection

### Notes

* Harder to follow manually
* Still linear execution

---

## v4 — Anti-Debugging

### Features

* Detects:

  * `bash -x`
  * `strace`, `ltrace`, `gdb`
  * `/proc` tracing
* Timing-based sandbox detection

### Notes

* Stops casual dynamic analysis
* May fail in restricted environments

---

## v5 — Strong Obfuscator

### Features

* Payload fragmentation + shuffling
* Indirect execution (`case` dispatch)
* Multi-layer encoding
* No comments in output

### Notes

* Significantly harder to reconstruct
* Still text-based

---

## v6 — Advanced Obfuscator

### Features

* Runtime self-mutation
* Delayed staged decoding
* Fake payload embedding
* Temporary execution layer
* Random execution paths

### Notes

* Resistant to static analysis
* Requires runtime interception to reverse

---

## Security Disclaimer

This project provides **obfuscation, not encryption security**.

Anyone with sufficient knowledge can:

* Intercept runtime execution
* Modify the script to reveal the payload
* Reverse encoding layers

These tools are intended for:

* Deterring casual inspection
* Protecting readability, not secrecy

---

## Recommendations

For stronger protection:

* Combine with compiled wrappers (e.g., native binaries)
* Use restricted execution environments
* Avoid embedding sensitive secrets in scripts

---

## License

Use at your own risk. No guarantees of security or protection.

---
