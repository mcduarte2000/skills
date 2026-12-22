#!/usr/bin/env python3
"""Extrai nome, preço, moeda e disponibilidade de páginas de produto.

Lê dados estruturados (JSON-LD schema.org e meta tags de produto) das
páginas. Não contorna proteções anti-bot: sítios que respondem 403/401/429
devolvem "blocked": true — nesses casos, aplicar a regra de escalação do
skill (páginas indexadas, versões noutros países, cobertura de imprensa)
antes de marcar «Não verificado».

Uso:
    python3 extrair_preco.py URL... [ou ficheiros .html locais]

Saída: JSON (uma linha por URL), com um objeto por entrada:
    {"url": ..., "final_url": ..., "status": 200, "blocked": false,
     "nome": ..., "preco": 1199.00, "moeda": "EUR",
     "disponibilidade": "InStock", "fonte": "jsonld"}

Um preço ausente devolve "preco": null — a página existe mas não expõe
dados estruturados de produto. Não são inventados valores.
"""
import html as html_mod
import json
import re
import sys
import urllib.error
import urllib.request

TIMEOUT = 15
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
HEADERS = {
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "pt-PT,pt;q=0.9,en;q=0.8",
}


def obter_conteudo(alvo):
    """Devolve (status, html, url_final). Aceita URL ou ficheiro local."""
    if alvo.lower().startswith(("http://", "https://")):
        pedido = urllib.request.Request(alvo, headers=HEADERS)
        try:
            with urllib.request.urlopen(pedido, timeout=TIMEOUT) as resposta:
                dados = resposta.read().decode("utf-8", "replace")
                return resposta.getcode(), dados, resposta.geturl()
        except urllib.error.HTTPError as erro:
            return erro.code, "", alvo
        except Exception:
            return 0, "", alvo  # erro de rede/DNS/timeout
    try:
        with open(alvo, encoding="utf-8", errors="replace") as ficheiro:
            return 200, ficheiro.read(), alvo
    except OSError:
        return -1, "", alvo


def _para_float(valor):
    """Converte '1199.00', '1 234,56', '1,234.56' em float; None se inválido."""
    if valor is None:
        return None
    texto = str(valor).strip()
    texto = re.sub(r"[^\d.,]", "", texto)
    if not texto:
        return None
    if "," in texto and "." in texto:
        # o último separador é o decimal
        if texto.rfind(",") > texto.rfind("."):
            texto = texto.replace(".", "").replace(",", ".")
        else:
            texto = texto.replace(",", "")
    elif "," in texto:
        partes = texto.split(",")
        texto = ".".join(partes) if len(partes) == 2 and len(partes[1]) <= 2 else texto.replace(",", "")
    try:
        return float(texto)
    except ValueError:
        return None


def _codifica(texto):
    return html_mod.unescape(re.sub(r"\s+", " ", texto or "").strip())


def _procurar_ofertas(no, resultado):
    """Percorre recursivamente JSON-LD à procura de ofertas de produto."""
    if isinstance(no, list):
        for item in no:
            _procurar_ofertas(item, resultado)
        return
    if not isinstance(no, dict):
        return
    nome = no.get("name")
    if isinstance(nome, str) and resultado.get("nome") is None and no.get("offers"):
        resultado["nome"] = _codifica(nome)
    ofertas = no.get("offers")
    if ofertas is not None:
        for lista in (ofertas if isinstance(ofertas, list) else [ofertas]):
            if not isinstance(lista, dict):
                continue
            preco = lista.get("price")
            if preco is None and isinstance(lista.get("priceSpecification"), dict):
                preco = lista["priceSpecification"].get("price")
            preco_num = _para_float(preco)
            if preco_num is not None and resultado.get("preco") is None:
                resultado["preco"] = preco_num
                resultado["moeda"] = str(lista.get("priceCurrency") or "").strip() or None
                resultado["disponibilidade"] = (
                    str(lista.get("availability") or "").rsplit("/", 1)[-1] or None
                )
                resultado["fonte"] = "jsonld"
                if isinstance(nome, str) and resultado.get("nome") is None:
                    resultado["nome"] = _codifica(nome)
    for chave in ("@graph", "itemListElement", "mainEntity"):
        if chave in no:
            _procurar_ofertas(no[chave], resultado)
    for valor in no.values():
        if isinstance(valor, (dict, list)):
            _procurar_ofertas(valor, resultado)


def _extrair_jsonld(doc, resultado):
    for bloco in re.findall(
        r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        doc,
        re.S | re.I,
    ):
        bloco = bloco.strip()
        if not bloco:
            continue
        try:
            dados = json.loads(bloco)
        except json.JSONDecodeError:
            continue
        _procurar_ofertas(dados, resultado)


def _extrair_meta(doc, resultado):
    padrao = re.compile(
        r"<meta[^>]+(?:property|name|itemprop)=[\"']"
        r"(product:price:amount|og:price:amount)[\"'][^>]*content=[\"']([^\"']+)[\"']",
        re.I,
    )
    for _, valor in padrao.findall(doc):
        preco = _para_float(valor)
        if preco is not None and resultado.get("preco") is None:
            resultado["preco"] = preco
            resultado["fonte"] = "meta"
    moeda = re.search(
        r"<meta[^>]+(?:property|name|itemprop)=[\"']"
        r"(?:product:price:currency|og:price:currency)[\"'][^>]*content=[\"']([^\"']+)[\"']",
        doc,
        re.I,
    )
    if moeda and resultado.get("moeda") is None:
        resultado["moeda"] = moeda.group(1).strip()
    if resultado.get("nome") is None:
        titulo = re.search(r"<title[^>]*>(.*?)</title>", doc, re.S | re.I)
        if titulo:
            resultado["nome"] = _codifica(titulo.group(1))


def analisar(alvo):
    status, doc, final = obter_conteudo(alvo)
    saida = {"url": alvo, "final_url": final, "status": status,
             "blocked": status in (401, 403, 429)}
    if status == 0:
        saida["erro"] = "erro de rede/DNS/timeout"
        return saida
    if status == -1:
        saida["erro"] = "ficheiro não encontrado"
        return saida
    if saida["blocked"]:
        return saida
    if status >= 400:
        saida["erro"] = f"HTTP {status}"
        return saida
    resultado = {}
    _extrair_jsonld(doc, resultado)
    _extrair_meta(doc, resultado)
    saida.update({
        "nome": resultado.get("nome"),
        "preco": resultado.get("preco"),
        "moeda": resultado.get("moeda"),
        "disponibilidade": resultado.get("disponibilidade"),
        "fonte": resultado.get("fonte"),
    })
    return saida


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    print(json.dumps([analisar(alvo) for alvo in sys.argv[1:]],
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
