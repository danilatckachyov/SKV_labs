import subprocess
import sys
from pathlib import Path
from html import escape

rev, target = sys.argv[1:]
def read(name):
    return subprocess.check_output(["git", "show", rev + ":" + name])

folder = Path("public", target)
folder.mkdir(parents=True, exist_ok=True)
title = escape(read("title.txt").decode().strip())
(folder / "numfile.py").write_bytes(read("numfile.py"))
(folder / "index.html").write_text(f"""<!doctype html><html lang="ru"><meta charset="utf-8">
<meta name="viewport" content="width=device-width"><title>{title}</title>
<style>body{{max-width:760px;margin:9vh auto;padding:0 6vw;background:#142034;color:#f5f4ec;font:18px/1.6 system-ui}}
h1{{font:700 clamp(38px,6vw,65px)/1.1 system-ui}}a,small{{color:#f6cb74}}
textarea{{padding:1em;width:100%;box-sizing:border-box;font:22px monospace}}
output{{display:block;font-size:1.35rem;margin:1.5em 0;color:#9be1dc}}</style>
<small>Ткачев Данила Дмитриевич · {escape(target)} · {rev[:8]}</small>
<h1>{title}</h1><label for="nums">Введите числа через пробел или с новой строки</label>
<textarea id="nums" rows="4">10 -2 4</textarea><output aria-live="polite"></output>
<a href="numfile.py" download>Скачать программу для Python</a>
<pre>python numfile.py numbers.txt</pre>
<script>
const input=document.querySelector('textarea');
(input.oninput=()=>{{
const a=input.value.trim().split(/\\s+/).map(Number);
const total=a.reduce((s,n)=>s+n,0);
document.querySelector('output').textContent=input.value.trim() && a.every(Number.isFinite) && Number.isFinite(total)
? 'Чисел: '+a.length+' · Сумма: '+total+' · Среднее: '+total/a.length : 'Проверьте числа';
}})();
</script></html>""", encoding="utf-8")
