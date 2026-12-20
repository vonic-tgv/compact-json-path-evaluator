import os, sys, json
sys.setrecursionlimit(100000)
MISSING = object()
RAW = '\x00num'

def compile_path(path):
    segs = []
    i = 1  # skip $
    n = len(path)
    while i < n:
        if path[i] == '.':
            j = i + 1
            while j < n and path[j] not in '.[':
                j += 1
            segs.append(path[i+1:j]); i = j
        elif path[i] == '[':
            if i + 1 < n and path[i+1] == "'":
                j = i + 2; buf = []
                while j < n:
                    ch = path[j]
                    if ch == '\\' and j + 1 < n:
                        buf.append(path[j+1]); j += 2
                    elif ch == "'":
                        break
                    else:
                        buf.append(ch); j += 1
                segs.append(''.join(buf)); i = j + 2  # closing quote and ]
            else:
                j = path.index(']', i)
                segs.append(int(path[i+1:j])); i = j + 1
        else:
            i += 1
    return segs

def evaluate(value, segs):
    cur = value
    for seg in segs:
        if type(seg) is int:
            if type(cur) is not list or not -len(cur) <= seg < len(cur):
                return MISSING
            cur = cur[seg]
        else:
            if type(cur) is not dict or seg not in cur:
                return MISSING
            cur = cur[seg]
    return cur

def dump(v, out):
    if v is None:
        out.append('null')
    elif v is True:
        out.append('true')
    elif v is False:
        out.append('false')
    elif type(v) is tuple:  # raw number, printed exactly as in the input
        out.append(v[1])
    elif type(v) is str:
        out.append(json.dumps(v, ensure_ascii=False))
    elif type(v) is list:
        out.append('[')
        for i, item in enumerate(v):
            if i: out.append(',')
            dump(item, out)
        out.append(']')
    else:
        out.append('{')
        for i, (k, item) in enumerate(v.items()):
            if i: out.append(',')
            out.append(json.dumps(k, ensure_ascii=False)); out.append(':')
            dump(item, out)
        out.append('}')

def main():
    inp, out_path = '/input/input.txt', '/output/output.txt'
    if not os.path.exists(inp):
        inp = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
        out_path = sys.argv[2] if len(sys.argv) > 2 else 'output.txt'
    lines = open(inp, encoding='utf-8').read().splitlines()
    if not lines:
        return
    q = int(lines[0].strip())
    cache = {}
    answers = []
    pos = 1
    for _ in range(q):
        path = lines[pos].strip(); pos += 1
        doc = lines[pos]; pos += 1
        segs = cache.get(path)
        if segs is None:
            segs = cache[path] = compile_path(path)
        value = json.loads(doc, parse_int=lambda s: (RAW, s), parse_float=lambda s: (RAW, s))
        result = evaluate(value, segs)
        if result is MISSING:
            answers.append('null')
        else:
            parts = []; dump(result, parts); answers.append(''.join(parts))
    d = os.path.dirname(out_path)
    if d:
        os.makedirs(d, exist_ok=True)
    open(out_path, 'w', encoding='utf-8').write('\n'.join(answers) + '\n')

if __name__ == '__main__':
    main()
