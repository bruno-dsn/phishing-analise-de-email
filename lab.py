"""Analisa o exemplo local sem abrir links, renderizar HTML ou consultar a rede."""
from email import policy
from email.parser import BytesParser
from html.parser import HTMLParser
from urllib.parse import urlsplit
from painel import mostrar

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.itens = []
        self.destino = None

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.destino = dict(attrs).get('href','')
            self.texto = []

    def handle_data(self, texto):
        if self.destino is not None:
            self.texto.append(texto)

    def handle_endtag(self, tag):
        if tag == 'a' and self.destino is not None:
            host = urlsplit(self.destino).hostname or 'sem host'
            label = ''.join(self.texto).strip().lower()
            self.itens.append([len(self.itens)+1,label,host,
                               'Mesmo texto' if host == label else 'Divergente'])
            self.destino = None

def ler(arquivo):
    with open(arquivo,'rb') as f:
        msg = BytesParser(policy=policy.default).parse(f)
    parser = Links()
    parser.feed(msg.get_body(preferencelist=('html',)).get_content())
    return msg, parser.itens

if __name__ == '__main__':
    msg, links = ler('mensagem.eml')
    for k in ('From','Reply-To','Return-Path','Authentication-Results'):
        print(k, msg[k])
    mostrar(3,'O texto do link combina com o destino?', 'E-MAIL  /  OFFLINE',
            [('Links',len(links)),('Divergências',sum(r[-1]=='Divergente' for r in links)),
             ('Resposta para',msg['Reply-To'].addresses[0].domain)],
            ['Nº','Texto visível','Host no HTML','Comparação'],links,
            'O SPF passou. Por que o remetente ainda merece revisão?',
            'O resultado declarado é de envios.invalid. Ele não está alinhado a loja.example e o cabeçalho de treino informa ausência de DKIM.')
