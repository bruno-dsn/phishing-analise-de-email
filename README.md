# Análise de phishing • Para onde vai cada link?

Três links têm o mesmo texto, mas dois levam a nomes diferentes. O exercício usa um arquivo EML criado para estudo, sem anexos e com domínios reservados. A análise é feita pelo código-fonte, sem visitar nenhum endereço.

![Resultado do laboratório 3 em Python](resultado.png)

## Como praticar

Baixe o projeto em **Code → Download ZIP**, extraia a pasta e abra um terminal dentro dela. Use Python 3.10 ou mais recente. No Windows, se necessário, troque `python` por `py`. No Linux ou macOS, use `python3`.

```bash
python lab.py
python testes.py
```

O primeiro comando de execução imprime a análise e atualiza [resultado.html](resultado.html). Abra o arquivo salvo no navegador, filtre a tabela e clique na pergunta para conferir a explicação. O segundo verifica a amostra original. Para começar sem instalar nada, abra diretamente o HTML baixado.

## Relatório de triagem

**Decisão no cenário:** encaminhar para revisão do time de segurança. Os sinais combinados justificam cautela. A mensagem não demonstra entrega em uma caixa real, clique ou execução.

### 1. Conferir os cabeçalhos

Abra [mensagem.eml](mensagem.eml) em um editor de texto. O script usa a biblioteca `email` do Python para separar cabeçalho e conteúdo.

| Campo | O que aparece | O que significa |
|---|---|---|
| From | `avisos@loja.example` | Identidade apresentada ao leitor |
| Reply-To | `retorno@caixa.invalid` | Endereço indicado para a resposta |
| Return-Path | `envio@envios.invalid` | Remetente do envelope para devoluções |
| Authentication-Results | `spf=pass`, `dkim=none`, `dmarc=fail` | Cenário simulado de autenticação sem alinhamento |

O SPF declarado cobre o domínio do envelope, `envios.invalid`. Ele difere do domínio visível. Sem uma assinatura DKIM válida e alinhada, não há mecanismo alinhado para o DMARC passar neste caso. Uma empresa pode usar um fornecedor externo legítimo, então a diferença isolada não fecha a análise.

Em um caso real, eu usaria apenas resultados inseridos por infraestrutura de recebimento confiável. Aqui o cabeçalho foi escrito para o exercício. O script não verifica registros DNS, assinaturas ou autenticidade do remetente.

### 2. Ler os links, um por um

O parser busca o texto entre as tags e o host do atributo `href`. A coluna “Mesmo texto” indica uma comparação literal, não uma garantia de segurança.

| Link | Destino sem navegação | Leitura |
|---|---|---|
| 1 | `loja.example/ajuda` | O host corresponde ao texto. O conteúdo não foi verificado. |
| 2 | `central.invalid/resumo` | O destino é diferente do nome exibido. |
| 3 | `loja.example.revisao.invalid/manual` | O nome familiar aparece à esquerda. O host termina em `revisao.invalid`. |

### 3. Orientar quem recebeu

Peça que a pessoa não interaja com a mensagem e use o canal oficial de suporte. Se já houve interação, registre horário, dispositivo e se houve download ou informação de credenciais. Não peça a senha. Preserve a mensagem original no sistema autorizado.

## Agora mude uma coisa

Na cópia da amostra, troque apenas o texto visível do segundo link por `central.invalid`. A contagem de divergências cai para uma. Isso demonstra por que comparar textos não substitui uma avaliação completa.

## O que aprendi com o exemplo

A pergunta útil foi “quem receberia minha resposta e para qual host eu iria?”. A resposta depende de campos diferentes. O programa espera links simples com texto de domínio e não acompanha redirecionamentos nem interpreta botões com imagens.

### Para conferir

[Microsoft • Autenticação de e-mail](https://learn.microsoft.com/pt-br/defender-office-365/email-authentication-about) · [RFC 8601 • Authentication-Results](https://www.rfc-editor.org/rfc/rfc8601.html)

[Voltar ao portfólio de Bruno Nunes](https://github.com/bruno-dsn)

