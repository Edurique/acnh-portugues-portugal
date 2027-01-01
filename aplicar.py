#!/usr/bin/env python3
"""Aplica a tradução em português de Portugal por cima do mod "ACNH 2.5.3".

Uso:  python aplicar.py "caminho/para/ACNH 2.5.3"
Resultado: pasta "saida/atmosphere/...", pronta a copiar para o cartão SD.
"""
import hashlib, json, os, shutil, sys, zipfile

try:
    import zstandard
except ImportError:
    sys.exit("Falta um módulo. Corre primeiro:  pip install zstandard")

AQUI = os.path.dirname(os.path.abspath(__file__))
JOGO = "01006F8002326000"
ZSTD = b"\x28\xb5\x2f\xfd"


def ler(caminho):
    with open(caminho, "rb") as f:
        dados = f.read()
    if dados[:4] == ZSTD:
        return zstandard.ZstdDecompressor().decompress(dados), True
    return dados, False


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        sys.exit(__doc__)
    base = None
    for d, _, _ in os.walk(sys.argv[1]):
        if os.path.basename(d).lower() == "romfs" and os.path.basename(os.path.dirname(d)) == JOGO:
            base = d
            break
    if not base:
        sys.exit("Não encontrei a pasta %s/romfs do mod 2.5.3 (versão para consola)." % JOGO)
    saida = os.path.join(AQUI, "saida")
    shutil.rmtree(saida, ignore_errors=True)
    destino = os.path.join(saida, "atmosphere", "contents", JOGO, "romfs")
    with zipfile.ZipFile(os.path.join(AQUI, "ptpt.patch")) as z:
        lista = json.loads(z.read("lista.json"))
        for n, f in enumerate(lista, 1):
            origem = os.path.join(base, *f["base"].split("/"))
            if not os.path.isfile(origem):
                sys.exit("Falta o ficheiro %s. Tens mesmo a versão 2.5.3?" % f["base"])
            dados, comprimido = ler(origem)
            if sha(dados) != f["sha_base"]:
                sys.exit("O ficheiro %s é diferente do esperado. Usa o mod 2.5.3 original, sem alterações." % f["base"])
            if f["patch"]:
                dic = zstandard.ZstdCompressionDict(dados, dict_type=zstandard.DICT_TYPE_RAWCONTENT)
                dados = zstandard.ZstdDecompressor(dict_data=dic, max_window_size=1 << 27).decompress(z.read(f["patch"]))
            if sha(dados) != f["sha"]:
                sys.exit("Erro ao criar %s." % f["nome"])
            if comprimido:
                dados = zstandard.ZstdCompressor(level=19).compress(dados)
            alvo = os.path.join(destino, *f["nome"].split("/"))
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            with open(alvo, "wb") as g:
                g.write(dados)
            print("[%d/%d] %s" % (n, len(lista), f["nome"]))
    print("\nPronto! Copia a pasta 'saida/atmosphere' para a raiz do cartão SD.")


if __name__ == "__main__":
    main()
