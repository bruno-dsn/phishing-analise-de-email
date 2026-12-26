from lab import ler
m, links = ler('mensagem.eml')
assert len(links)==3
assert [x[3] for x in links]==['Mesmo texto','Divergente','Divergente']
assert m['From'].addresses[0].domain=='loja.example'
assert m['Reply-To'].addresses[0].domain=='caixa.invalid'
print("Testes concluídos sem divergências.")
