#!/usr/bin/env python3
"""Monta a tabela comparativa de preços a partir de um JSON de lojas.

- converte moedas com as taxas de referência diárias do BCE (cache local
  de um dia; a taxa e a data usadas ficam registadas na saída);
- calcula totais (preço + portes + taxas) e ordena por total crescente;
- formata em pt-PT: vírgula decimal, espaço nos milhares, € após o valor;
- linhas marcadas "nao_verificado" ou sem preço ficam no fim da tabela,
  assinaladas com «Não verificado» — nunca são inventados valores.

Uso:
    python3 tabela_precos.py dados.json
    cat dados.json | python3 tabela_precos.py

Formato de entrada (dados.json):
    {
      "produto": "Marca, modelo, edição exata",
      "data_consulta": "2026-12-22",
      "linhas": [
        {"loja": "Worten", "url": "https://...",
         "preco": 1199.00, "moeda": "EUR", "portes": 0, "taxas": 0,
         "envio_pt": "sim", "prazo": "1-2 dias", "notas": "exemplo",
         "nao_verificado": false},
        {"loja": "amazon.pl", "preco": 4800.00, "moeda": "PLN", ...}
      ]
    }

Campos opcionais: url, moeda (predefinição EUR), portes, taxas, envio_pt,
prazo, notas, nao_verificado. "nao_verificado": true também é atribuído
automaticamente a linhas sem preço ou com moeda sem câmbio disponível.
"""
import json
import os
import re
import sys
import urllib.request
from datetime import date

ECB_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
CACHE = os.path.join(os.path.expanduser("~/.cache/compras-portugal"), "ecb-daily.xml")
TIMEOUT = 15


# ---------- câmbios (Banco Central Europeu) ----------

def _carregar_cache():
    try:
        with open(CACHE, encoding="utf-8") as ficheiro:
            conteudo = ficheiro.read()
    except OSError:
        return None, None
    data = re.search(r'time=["\'](\d{4}-\d{2}-\d{2})["\']', conteudo)
    taxas = {moeda: float(valor) for moeda, valor in
             re.findall(r'currency=["\']([A-Z]{3})["\']\s+rate=["\']([\d.]+)["\']', conteudo)}
    return taxas, (data.group(1) if data else None)


def taxas_bce():
    """Devolve (dicionário de taxas, data das taxas). Fallback: cache."""
    hoje = date.today().isoformat()
    taxas, data = _carregar_cache()
    if taxas and data == hoje:
        return taxas, data
    try:
        pedido = urllib.request.Request(ECB_URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(pedido, timeout=TIMEOUT) as resposta:
            conteudo = resposta.read().decode("utf-8", "replace")
        data_m = re.search(r'time=["\'](\d{4}-\d{2}-\d{2})["\']', conteudo)
        taxas = {moeda: float(valor) for moeda, valor in re.findall(
            r'currency=["\']([A-Z]{3})["\']\s+rate=["\']([\d.]+)["\']', conteudo)}
        if taxas and data_m:
            os.makedirs(os.path.dirname(CACHE), exist_ok=True)
            with open(CACHE, "w", encoding="utf-8") as ficheiro:
                ficheiro.write(conteudo)
            return taxas, data_m.group(1)
    except Exception:
        pass
    if taxas:
        return taxas, data  # cache desatualizada é melhor que nada
    return {}, None


# ---------- formatação pt-PT ----------

def euros(valor):
    if valor is None:
        return "—"
    texto = f"{valor:,.2f}".replace(",", " ").replace(".", ",")
    return f"{texto} €"


def esc(texto):
    return str(texto).replace("|", "\\|") if texto is not None else ""


# ---------- montagem ----------

def montar(dados):
    produto = dados.get("produto", "(produto não indicado)")
    data_consulta = dados.get("data_consulta", "")
    linhas = dados.get("linhas", [])
    taxas, data_taxas = taxas_bce()

    preparadas = []
    for linha in linhas:
        loja = linha.get("loja") or "(loja sem nome)"
        moeda = (linha.get("moeda") or "EUR").upper()
        preco = linha.get("preco")
        notas = linha.get("notas") or ""
        incompleta = bool(linha.get("nao_verificado"))

        preco_eur, cambio_txt = None, ""
        if preco is None:
            incompleta = True
        elif moeda == "EUR":
            preco_eur = float(preco)
        elif moeda in taxas:
            preco_eur = round(float(preco) / taxas[moeda], 2)
            cambio = f"{taxas[moeda]:.4f}".replace(".", ",")
            cambio_txt = (f"original: {euros(float(preco)).replace(' €', '')} {moeda}; "
                          f"câmbio BCE {data_taxas}: {cambio}")
        else:
            incompleta = True
            cambio_txt = f"câmbio {moeda} indisponível (BCE {data_taxas or 'sem dados'})"

        total = None
        if preco_eur is not None and not incompleta:
            total = round(preco_eur + float(linha.get("portes") or 0) + float(linha.get("taxas") or 0), 2)

        notas_finais = " ; ".join(p for p in [cambio_txt, str(notas)] if p)
        if incompleta:
            notas_finais = "«Não verificado»" + (f" ; {notas_finais}" if notas_finais else "")

        preparadas.append({
            "loja": loja,
            "url": linha.get("url"),
            "preco_eur": preco_eur,
            "preco_mostra": euros(preco_eur) if preco_eur is not None else "—",
            "portes": euros(float(linha.get("portes"))) if linha.get("portes") is not None else "—",
            "total": total,
            "envio_pt": linha.get("envio_pt") or "—",
            "prazo": linha.get("prazo") or "—",
            "notas": notas_finais,
            "incompleta": incompleta,
        })

    confirmadas = sorted((l for l in preparadas if not l["incompleta"]),
                         key=lambda l: l["total"])
    incompletas = [l for l in preparadas if l["incompleta"]]

    fora = ["| Loja | Preço | Portes | Total | Envio para PT | Prazo | Notas |",
            "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |"]
    for linha in confirmadas + incompletas:
        nome = (f"[{esc(linha['loja'])}]({linha['url']})" if linha.get("url")
                else esc(linha["loja"]))
        fora.append("| {} | {} | {} | {} | {} | {} | {} |".format(
            nome, linha["preco_mostra"], linha["portes"],
            euros(linha["total"]), esc(linha["envio_pt"]),
            esc(linha["prazo"]), esc(linha["notas"])))

    resumo = []
    if confirmadas:
        melhor = confirmadas[0]
        resumo.append(f"Melhor total: {melhor['loja']} — {euros(melhor['total'])}.")
        valores = sorted(l["total"] for l in confirmadas)
        meio = valores[len(valores) // 2] if len(valores) % 2 else (valores[len(valores) // 2 - 1] + valores[len(valores) // 2]) / 2
        resumo.append(f"Mediana dos totais confirmados: {euros(round(meio, 2))}.")
    else:
        resumo.append("Nenhum preço confirmado — todas as linhas ficaram «Não verificado».")
    if incompletas:
        resumo.append("Linhas «Não verificado»: " + ", ".join(l["loja"] for l in incompletas) + ".")

    cabecalho = [f"**Produto:** {produto}"]
    if data_consulta:
        cabecalho.append(f"**Data de consulta:** {data_consulta}")
    if taxas:
        cabecalho.append(f"**Câmbios:** taxas de referência do BCE de {data_taxas}.")

    return "\n".join(cabecalho) + "\n\n" + "\n".join(fora) + "\n\n" + "\n".join(resumo)


def main():
    if len(sys.argv) > 1 and sys.argv[1] != "-":
        with open(sys.argv[1], encoding="utf-8") as ficheiro:
            dados = json.load(ficheiro)
    else:
        dados = json.load(sys.stdin)
    if not isinstance(dados.get("linhas"), list) or not dados["linhas"]:
        print("Erro: 'linhas' tem de ser uma lista não vazia.", file=sys.stderr)
        sys.exit(2)
    print(montar(dados))


if __name__ == "__main__":
    main()
