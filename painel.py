"""Relatório offline. O HTML contém apenas a tabela e os textos locais."""
from html import escape
from pathlib import Path

def mostrar(numero, titulo, area, indicadores, colunas, linhas, pergunta, resposta):
    def h(x):
        return escape(str(x))

    cards = ''.join(f'<div><small>{h(k)}</small><b>{h(v)}</b></div>' for k,v in indicadores)
    header = ''.join(f'<th>{h(c)}</th>' for c in colunas)
    body = ''
    print(titulo)
    print(' | '.join(colunas))
    for row in linhas:
        print(' | '.join(map(str, row)))
        body += '<tr>' + ''.join(f'<td>{h(c)}</td>' for c in row) + '</tr>'
    pagina = """<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}
body{margin:0;background:#f4f5f7;color:#171a20;font:17px/1.46 Arial,Helvetica,sans-serif}
main{max-width:1180px;margin:auto;background:white;min-height:620px;padding:0 52px 24px}
header{background:url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgNDYwIDI3MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48ZGVmcz48bGluZWFyR3JhZGllbnQgaWQ9ImciIHgyPSIwLjgiIHkyPSIxIj48c3RvcCBzdG9wLWNvbG9yPSIjZDVlNmZmIi8+PHN0b3Agb2Zmc2V0PSIuMzUiIHN0b3AtY29sb3I9IiM3NmJhZmYiLz48c3RvcCBvZmZzZXQ9Ii43IiBzdG9wLWNvbG9yPSIjNDc3OWZmIi8+PHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjZDJmNGZmIi8+PC9saW5lYXJHcmFkaWVudD48L2RlZnM+PGcgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ1cmwoI2cpIiBzdHJva2Utd2lkdGg9IjEuMTUiPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjQ0LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIwNy4wIDExMC4wKSByb3RhdGUoLTM0LjApIiBvcGFjaXR5PSIwLjUzIi8+PGVsbGlwc2Ugcng9IjE1Ny41IiByeT0iNDUuMyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjA5LjAgMTExLjUpIHJvdGF0ZSgtMzEuNSkiIG9wYWNpdHk9IjAuNTQiLz48ZWxsaXBzZSByeD0iMTU3LjUiIHJ5PSI0Ni42IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMTEuMCAxMTMuMSkgcm90YXRlKC0yOC45KSIgb3BhY2l0eT0iMC41NSIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjQ4LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIxMy4wIDExNC42KSByb3RhdGUoLTI2LjQpIiBvcGFjaXR5PSIwLjU2Ii8+PGVsbGlwc2Ugcng9IjE1Ny41IiByeT0iNDkuMyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjE1LjAgMTE2LjEpIHJvdGF0ZSgtMjMuOSkiIG9wYWNpdHk9IjAuNTciLz48ZWxsaXBzZSByeD0iMTU3LjUiIHJ5PSI1MC42IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMTcuMCAxMTcuNikgcm90YXRlKC0yMS40KSIgb3BhY2l0eT0iMC41OCIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjUxLjkiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIxOS4wIDExOS4yKSByb3RhdGUoLTE4LjgpIiBvcGFjaXR5PSIwLjU5Ii8+PGVsbGlwc2Ugcng9IjE1Ny41IiByeT0iNTMuMyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjIxLjAgMTIwLjcpIHJvdGF0ZSgtMTYuMykiIG9wYWNpdHk9IjAuNjAiLz48ZWxsaXBzZSByeD0iMTU3LjUiIHJ5PSI1NC42IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMjMuMCAxMjIuMikgcm90YXRlKC0xMy44KSIgb3BhY2l0eT0iMC42MSIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjU1LjkiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIyNS4wIDEyMy44KSByb3RhdGUoLTExLjIpIiBvcGFjaXR5PSIwLjYzIi8+PGVsbGlwc2Ugcng9IjE1Ny41IiByeT0iNTcuMiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjI3LjAgMTI1LjMpIHJvdGF0ZSgtOC43KSIgb3BhY2l0eT0iMC42NCIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjU4LjYiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIyOS4wIDEyNi44KSByb3RhdGUoLTYuMikiIG9wYWNpdHk9IjAuNjUiLz48ZWxsaXBzZSByeD0iMTU3LjUiIHJ5PSI1OS45IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMzEuMCAxMjguNCkgcm90YXRlKC0zLjYpIiBvcGFjaXR5PSIwLjY2Ii8+PGVsbGlwc2Ugcng9IjE1Ny41IiByeT0iNjEuMiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjMzLjAgMTI5LjkpIHJvdGF0ZSgtMS4xKSIgb3BhY2l0eT0iMC42NyIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjYyLjUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzNS4wIDEzMS40KSByb3RhdGUoMS40KSIgb3BhY2l0eT0iMC42OCIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjYzLjkiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzNy4wIDEzMi45KSByb3RhdGUoMy45KSIgb3BhY2l0eT0iMC42OSIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjY1LjIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzOS4wIDEzNC41KSByb3RhdGUoNi41KSIgb3BhY2l0eT0iMC43MCIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjY2LjUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0MS4wIDEzNi4wKSByb3RhdGUoOS4wKSIgb3BhY2l0eT0iMC43MSIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjY3LjgiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0My4wIDEzNy41KSByb3RhdGUoMTEuNSkiIG9wYWNpdHk9IjAuNzIiLz48ZWxsaXBzZSByeD0iMTU3LjUiIHJ5PSI2OS4xIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNDUuMCAxMzkuMSkgcm90YXRlKDE0LjEpIiBvcGFjaXR5PSIwLjczIi8+PGVsbGlwc2Ugcng9IjE1Ny41IiByeT0iNzAuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQ3LjAgMTQwLjYpIHJvdGF0ZSgxNi42KSIgb3BhY2l0eT0iMC43NCIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjcxLjgiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0OS4wIDE0Mi4xKSByb3RhdGUoMTkuMSkiIG9wYWNpdHk9IjAuNzUiLz48ZWxsaXBzZSByeD0iMTU3LjUiIHJ5PSI3My4xIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNTEuMCAxNDMuNikgcm90YXRlKDIxLjYpIiBvcGFjaXR5PSIwLjc2Ii8+PGVsbGlwc2Ugcng9IjE1Ny41IiByeT0iNzQuNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjUzLjAgMTQ1LjIpIHJvdGF0ZSgyNC4yKSIgb3BhY2l0eT0iMC43NyIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9Ijc1LjgiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI1NS4wIDE0Ni43KSByb3RhdGUoMjYuNykiIG9wYWNpdHk9IjAuNzgiLz48ZWxsaXBzZSByeD0iMTU3LjUiIHJ5PSI3Ny4xIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNTcuMCAxNDguMikgcm90YXRlKDI5LjIpIiBvcGFjaXR5PSIwLjc5Ii8+PGVsbGlwc2Ugcng9IjE1Ny41IiByeT0iNzguNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjU5LjAgMTQ5LjgpIHJvdGF0ZSgzMS44KSIgb3BhY2l0eT0iMC44MSIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9Ijc5LjciIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI2MS4wIDE1MS4zKSByb3RhdGUoMzQuMykiIG9wYWNpdHk9IjAuODIiLz48ZWxsaXBzZSByeD0iMTU3LjUiIHJ5PSI4MS4xIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNjMuMCAxNTIuOCkgcm90YXRlKDM2LjgpIiBvcGFjaXR5PSIwLjgzIi8+PGVsbGlwc2Ugcng9IjE1Ny41IiByeT0iODIuNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjY1LjAgMTU0LjQpIHJvdGF0ZSgzOS40KSIgb3BhY2l0eT0iMC44NCIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9IjgzLjciIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI2Ny4wIDE1NS45KSByb3RhdGUoNDEuOSkiIG9wYWNpdHk9IjAuODUiLz48ZWxsaXBzZSByeD0iMTU3LjUiIHJ5PSI4NS4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNjkuMCAxNTcuNCkgcm90YXRlKDQ0LjQpIiBvcGFjaXR5PSIwLjg2Ii8+PGVsbGlwc2Ugcng9IjE1Ny41IiByeT0iODYuNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjcxLjAgMTU4LjkpIHJvdGF0ZSg0Ni45KSIgb3BhY2l0eT0iMC44NyIvPjxlbGxpcHNlIHJ4PSIxNTcuNSIgcnk9Ijg3LjciIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI3My4wIDE2MC41KSByb3RhdGUoNDkuNSkiIG9wYWNpdHk9IjAuODgiLz48ZWxsaXBzZSByeD0iMTU3LjUiIHJ5PSI4OS4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNzUuMCAxNjIuMCkgcm90YXRlKDUyLjApIiBvcGFjaXR5PSIwLjg5Ii8+PC9nPjwvc3ZnPg==) right -3% center / auto 124% no-repeat,radial-gradient(ellipse at 84% 110%,#204eb8,transparent 47%),linear-gradient(116deg,#101217,#141e30 60%,#112955);color:#fff;margin:0 -52px;padding:30px 52px 36px;min-height:218px}
header div,.barra,.nums,footer{display:flex;align-items:center;justify-content:space-between;gap:12px}
header div{font-size:13px;letter-spacing:.19em;font-weight:bold}
header span:last-child{font-size:12px;letter-spacing:.12em;border-radius:4px;padding:7px 14px;background:#345ee5}
h1{font-size:clamp(32px,4.2vw,49px);letter-spacing:-.046em;max-width:65%;font-weight:600;line-height:1.06;margin:28px 0 0;text-wrap:balance}
.nums{margin:0;padding:23px 0;border-bottom:1px solid #dce0e6}
.nums>div{flex:1;text-align:center;border-left:1px solid #dde1e6}
.nums>div:first-child{border:0}
.nums b{display:block;letter-spacing:-.04em;font-weight:600;font-size:30px;line-height:1.2}
small{color:#535966;font-size:15px;display:block;margin:0 0 3px}
.barra{margin:23px 0 14px}.barra strong{font-size:21px;letter-spacing:-.025em}
input{padding:10px 15px;font:inherit;background:#f4f5f7;max-width:48%;border:1px solid #e3e6eb;border-radius:5px;color:#171a20}
input:focus-visible,summary:focus-visible{outline:3px solid #345ee5}
.roll{overflow:auto}table{border-collapse:collapse;width:100%;white-space:nowrap;text-align:left;font-variant-numeric:tabular-nums}
td,th{padding:13px 16px;border-bottom:1px solid #e3e6ea}
th{background:#f3f5f8;color:#4b5463;font-size:14px;font-weight:600}
td:first-child{font-weight:600}
td:last-child{color:#254fc2;font-weight:600}
tr:hover td{background:#f5f8ff}
details{margin-top:25px;background:#f0f5ff;border-left:4px solid #345ee5;padding:16px 22px;border-radius:4px}
summary{cursor:pointer;font-size:18px;font-weight:600;letter-spacing:-.01em}p{margin:8px 0 0;color:#343d4c}
footer{font-size:14px;color:#606a79;margin-top:20px}
@media(max-width:820px){main{padding:0 18px 18px}header{margin:0 -18px;padding:18px;min-height:185px;background-size:auto 90%,auto,auto;background-position:right -105px bottom,center,center}header div{font-size:11px}h1{font-size:30px;max-width:68%;text-shadow:0 1px 5px #000}.nums b{font-size:20px;overflow-wrap:anywhere}small{font-size:13px}td{font-size:15px}.nums{gap:4px}.nums>div{padding:0 4px}header span:last-child{font-size:10px}}
@media(max-width:520px){header{background-image:linear-gradient(110deg,#0c1422,#224c9c);background-size:cover;background-position:center}h1{max-width:100%}header div{letter-spacing:.06em}.nums b{font-size:18px}.barra strong{font-size:17px}}
</style>"""
    pagina += f"""<title>{h(titulo)}</title><main>
<header><div><span>BRUNO NUNES &nbsp; / &nbsp; LAB 0{numero}</span><span>{h(area)}</span></div>
<h1>{h(titulo)}</h1></header><section class="nums">{cards}</section>
<div class="barra"><strong>Resultados · <span id="total">{len(linhas)}</span></strong>
<input type="search" placeholder="Filtrar linhas" aria-label="Filtrar linhas"></div>
<div class="roll"><table><thead><tr>{header}</tr></thead><tbody>{body}</tbody></table></div>
<details><summary>{h(pergunta)}</summary><p>{h(resposta)}</p></details>
<footer>Estudo independente com dados de laboratório &nbsp; · &nbsp; O filtro altera apenas a tabela.</footer></main>"""
    pagina += """<script>
document.querySelector('input').oninput=e=>{
 let n=0
 document.querySelectorAll('tbody tr').forEach(r=>{
   r.hidden=!r.textContent.toLowerCase().includes(e.target.value.toLowerCase().trim())
   if(!r.hidden)n++
 })
 document.querySelector('#total').textContent=n
}
</script></html>"""
    Path('resultado.html').write_text(pagina,encoding='utf-8')
    print('Abra resultado.html para ver a tabela e responder à pergunta.')
