def obfuscate(script: str) -> str:
    data = ",".join(map(str, b"load" + script.encode("utf-8")))

    return (
        r'(":3fuscator"):gsub("\x2e\x2b",function(a)'
        '(function(b,c,d)'
        'return b[d[#a//2-3](d[#a//2-4](c,#a//2-4,#a//2-1))](d[#a//2-3](d[#a//2-4](c,#a//2,#c)))()'
        f'end)(_ENV,{{{data}}},{{table.unpack,string.char}})'
        'end)'
    )