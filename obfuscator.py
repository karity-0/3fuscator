import random
import string


def obfuscate(script: str) -> str:
    data = ",".join(map(str, b"load" + script.encode("utf-8")))

    env, payload, funcs = random.sample(range(10), 3)
    method = random.choice(string.ascii_lowercase.replace("a", "").replace("c", ""))

    def idx(n: int) -> str:
        offset = n - 5
        return f"#a//2{offset:+d}" if offset else "#a//2"

    e, p, f = map(idx, (env, payload, funcs))

    return (
        r'(":3fuscator"):gsub("\x2e\x2b",function(a)'
        f'setmetatable({{{method}=function(c)'
        f'return c[{e}]['
        f'c[{f}][#a//2-3]('
        f'c[{f}][#a//2-4](c[{p}],#a//2-4,#a//2-1))]('
        f'c[{f}][#a//2-3]('
        f'c[{f}][#a//2-4](c[{p}],#a//2,#c[{p}])))()'
        f'end,[{env}]=_ENV,[{payload}]={{{data}}},'
        f'[{funcs}]={{table.unpack,string.char}}}},{{}}):{method}()'
        'end)'
    )