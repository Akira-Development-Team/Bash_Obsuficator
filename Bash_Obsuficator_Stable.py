#!/usr/bin/env python3

import sys
import base64
import gzip
import textwrap
import random
import string

def rand_name(n=8):
    return ''.join(random.choice(string.ascii_letters) for _ in range(n))

def obfuscate(data, layers=2):
    for _ in range(layers):
        data = gzip.compress(data)
        data = base64.b64encode(data)
    return data.decode()

def chunk_string(s, size=60):
    return textwrap.wrap(s, size)

def fake_funcs(count=3):
    out = ""
    for _ in range(count):
        name = rand_name()
        out += f"""
{name}() {{
    local x="{rand_name(20)}"
    [[ $RANDOM -gt 99999 ]] && echo "$x" >/dev/null
}}
"""
    return out

def anti_debug_block():
    return r'''
if [[ "$-" == *x* ]]; then exit 1; fi

for p in $(ps -o comm= -p $PPID); do
    case "$p" in
        *strace*|*ltrace*|*gdb*) exit 1;;
    esac
done

if grep -qaE "TracerPid:\s*[1-9]" /proc/$$/status 2>/dev/null; then
    exit 1
fi

t1=$(date +%s%N)
sleep 0.01
t2=$(date +%s%N)
diff=$((t2 - t1))
if (( diff > 50000000 )); then
    exit 1
fi

if env | grep -qiE 'debug|trace|gdb'; then
    exit 1
fi
'''

def main():
    layers = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    script = sys.stdin.read().encode()

    encoded = obfuscate(script, layers)
    chunks = chunk_string(encoded, 60)

    payload_var = rand_name()
    decode_func = rand_name()
    assemble_func = rand_name()

    chunk_vars = []
    for i, c in enumerate(chunks):
        name = f"{payload_var}_{i}"
        chunk_vars.append((name, c))

    output = "#!/bin/bash\n\n"

    
    for _ in range(5):
        output += f"{rand_name()}=\"{rand_name(12)}\"\n"

    
    output += fake_funcs(4)

    
    output += "\n"
    output += anti_debug_block()
    output += "\n"

    
    for name, val in chunk_vars:
        output += f'{name}="{val}"\n'

    
    output += f"""
{assemble_func}() {{
    local d=""
"""
    for name, _ in chunk_vars:
        output += f'    d+="${name}"\n'
    output += """    echo "$d"
}
"""

    # Decode
    output += f"""
{decode_func}() {{
    local d="$({assemble_func})"
"""
    for _ in range(layers):
        output += """
    d=$(echo "$d" | base64 -d | gzip -d 2>/dev/null)
"""
    output += """
    printf "%s" "$d"
}
"""

    # Noise calls
    for _ in range(3):
        output += f"{rand_name()}\n"

    # Execute
    output += f'\neval "$({decode_func})"\n'

    print(output)

if __name__ == "__main__":
    main()
