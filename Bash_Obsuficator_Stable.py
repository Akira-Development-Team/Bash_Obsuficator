#!/usr/bin/env python3

import sys, base64, gzip, random, string

def r(n=8):
    return ''.join(random.choice(string.ascii_letters) for _ in range(n))

def encode(data, layers):
    for _ in range(layers):
        data = gzip.compress(data)
        data = base64.b64encode(data)
    return data.decode()

def split_chunks(s, size=40):
    return [s[i:i+size] for i in range(0, len(s), size)]

layers = int(sys.argv[1]) if len(sys.argv) > 1 else 4
data = sys.stdin.read().encode()
real = encode(data, layers)

real_chunks = split_chunks(real)
fake_chunks = split_chunks(encode(b'echo fake_execution', layers))

all_chunks = []

for c in real_chunks:
    all_chunks.append(("real", c))
for c in fake_chunks:
    all_chunks.append(("fake", c))

random.shuffle(all_chunks)

names = [(r(), tag, val) for tag, val in all_chunks]

assemble = r()
stage1 = r()
stage2 = r()
mutate = r()
chooser = r()

out = "#!/bin/bash\n"

for _ in range(6):
    out += f"{r()}=\"{r(10)}\"\n"

out += '''
[[ "$-" == *x* ]] && exit 1
ps -o comm= -p $PPID | grep -qiE "strace|ltrace|gdb" && exit 1
grep -qaE "TracerPid:\\s*[1-9]" /proc/$$/status 2>/dev/null && exit 1
'''

for n, tag, val in names:
    out += f'{n}="{val}"\n'

out += f"{assemble}(){{ local x=\"\";\n"
for n, tag, _ in names:
    if tag == "real":
        out += f"x+=\"${n}\";\n"
out += "echo \"$x\"; }\n"

out += f"{stage1}(){{ local d=\"$({assemble})\";\n"
out += "d=$(echo \"$d\"|base64 -d|gzip -d 2>/dev/null);\n"
out += "echo \"$d\"; }\n"

out += f"{stage2}(){{ local d=\"$({stage1})\";\n"
for _ in range(layers - 1):
    out += "d=$(echo \"$d\"|base64 -d|gzip -d 2>/dev/null);\n"
out += "printf \"%s\" \"$d\"; }\n"

mutant_name = r()

out += f"""
{mutate}(){{
tmp=$(mktemp)
echo '#!/bin/bash' > "$tmp"
echo "{mutant_name}(){{ eval \\\"$({stage2})\\\"; }}" >> "$tmp"
echo "{mutant_name}" >> "$tmp"
chmod +x "$tmp"
"$tmp"
rm -f "$tmp"
}}
"""

out += f"{chooser}(){{ case $((RANDOM%4)) in 0) {mutate};; 1) {mutate};; 2) {mutate};; *) {mutate};; esac; }}\n"

for _ in range(3):
    fn = r()
    out += f"{fn}(){{ {r()}=\"{r(10)}\"; }}\n{fn}\n"

out += f"{chooser}\n"

print(out)
