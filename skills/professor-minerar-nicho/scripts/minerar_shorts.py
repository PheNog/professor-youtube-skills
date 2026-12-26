"""Mineração leve de Shorts: busca filtrada -> canal (oEmbed) -> aba Shorts do canal. Retoma do estado; para no aviso de robô.

uso: python minerar_shorts.py palavras.txt estado.json [segundos=540] [min_views=100000]
palavras.txt: uma palavra-chave por linha. Rode de novo com o mesmo estado.json até sair COMPLETO.
A idade do canal NÃO sai daqui: abra o short mais antigo de cada finalista (ver references/shorts-e-afiliado.md).
"""
import json, os, random, re, statistics, sys, time, urllib.error, urllib.parse, urllib.request

# Só Shorts + "Esta semana" / "Este mês". Somar a ordenação por views a esse filtro zera quase todas as buscas.
FILTROS = ("EgQIAxAJ", "EgQIBBAJ")
MULT = {"thousand": 1e3, "K": 1e3, "million": 1e6, "M": 1e6, "billion": 1e9, "B": 1e9}


class Parou(Exception):
    pass


def pagina(u):
    req = urllib.request.Request(u)
    req.add_header("Accept-Language", "en-US,en;q=0.9")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            h, final = r.read().decode("utf-8", "replace"), r.geturl()
    except urllib.error.HTTPError as e:
        if e.code == 429:
            raise Parou("429")
        return {}
    if "/sorry/" in final or "unusual traffic" in h:
        raise Parou(final)
    m = re.search(r"ytInitialData\s*=\s*(\{.*?\});\s*</script>", h, re.S)
    return json.loads(m[1]) if m else {}


def acha(o, k):
    if isinstance(o, dict):
        for a, b in o.items():
            if a == k:
                yield b
            yield from acha(b, k)
    elif isinstance(o, list):
        for x in o:
            yield from acha(x, k)


def num(s):
    m = re.search(r"([\d.,]+)\s*(thousand|million|billion|K|M|B)?\s+views?", s)
    return int(float(m[1].replace(",", "")) * MULT.get(m[2], 1)) if m else 0


def shorts(d):
    o = []
    for x in acha(d, "shortsLockupViewModel"):
        a = x.get("accessibilityText", "")
        o.append({"id": x.get("entityId", "").split("item-")[-1], "v": num(a),
                  "t": re.sub(r",? (No|[\d.,]+)[^,]*views?.*$", "", a)})
    return o


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        kws = [x.strip() for x in f if x.strip()]
    est = sys.argv[2]
    lim = float(sys.argv[3]) if len(sys.argv) > 3 else 540
    minv = int(sys.argv[4]) if len(sys.argv) > 4 else 100000
    t0 = time.time()
    E = {"b": {}, "v": {}, "c": {}}
    if os.path.exists(est):
        with open(est, encoding="utf-8") as f:
            E = json.load(f)

    def salva():
        with open(est, "w", encoding="utf-8") as f:
            json.dump(E, f, ensure_ascii=False)

    def checa():
        if time.time() - t0 > lim:
            raise TimeoutError

    try:
        for sp in FILTROS:
            for k in kws:
                if k + "|" + sp in E["b"]:
                    continue
                checa()
                L = shorts(pagina("https://www.youtube.com/results?" + urllib.parse.urlencode({"search_query": k, "sp": sp})))
                bons = [x for x in L if x["v"] >= minv]
                E["b"][k + "|" + sp] = [x["id"] for x in bons]
                for x in bons:
                    E["v"].setdefault(x["id"], x)
                print(k, sp, len(L), "->", len(bons), "max", max([x["v"] for x in L] or [0]), flush=True)
                salva()
                time.sleep(random.uniform(2, 3.5))
        for i, x in E["v"].items():
            if "url" in x:
                continue
            checa()
            try:
                with urllib.request.urlopen(f"https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}", timeout=20) as r:
                    j = json.load(r)
                x["canal"], x["url"], x["t"] = j["author_name"], j["author_url"], j["title"]
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    raise Parou("oembed 429")
                x["canal"], x["url"] = None, None
            time.sleep(0.4)
        for u in sorted({x["url"] for x in E["v"].values() if x.get("url")}):
            if u in E["c"]:
                continue
            checa()
            d = pagina(u + "/shorts")
            cab = [h for h in acha((d or {}).get("header") or {}, "content") if isinstance(h, str)]
            E["c"][u] = {"s": shorts(d), "cab": cab[:8]}
            salva()
            time.sleep(random.uniform(2, 3.5))
        print("COMPLETO", len(E["c"]), "canais")
    except Parou as e:
        print("PAROU: YouTube pediu verificação", e)
    except TimeoutError:
        print("TEMPO: rode de novo com o mesmo estado")
    salva()
    for u, c in sorted(E["c"].items(), key=lambda p: -statistics.median([x["v"] for x in p[1]["s"]] or [0])):
        s = c["s"]
        if not s:
            continue
        w = [x["v"] for x in s]
        # A 1a página traz até 48 shorts; o cabeçalho cola inscritos e nº de vídeos ("42.6K12" = 42,6 mil e 12 vídeos).
        print(f"\n{u} {c['cab'][:3]} n{len(s)} med {int(statistics.median(w))} tot {sum(w)} | últimos {w[:6]}")
        for x in sorted(s, key=lambda x: -x["v"])[:3]:
            print("    ", x["v"], "https://www.youtube.com/shorts/" + x["id"], x["t"][:110])


if __name__ == "__main__":
    main()
