"""Archivage d'une source du niveau 2 : copie locale, empreinte, extraits, archive publique.

Usage (depuis ce dossier) :
    python archiver.py --id S01 --url URL --emetteur "Eurostat" --titre "Tax revenue statistics" \
        --date-pub 2026-10-29 --termes "45.2%" "Belgium" [--pas-wayback]

Effets :
  - fichiers/<id>.<ext>          copie exacte de la ressource téléchargée
  - extraits/<id>.txt            passages contenant les termes demandés (±300 caractères)
  - registre_sources.csv         une ligne par source (ajout ou mise à jour)
  - archive publique : demande « Save Page Now » à l'Internet Archive ; à défaut, la capture
    existante la plus proche est notée (avec sa date).
Aucune donnée personnelle n'est transmise : seules des URL publiques sont envoyées à l'archive.
"""
import argparse, csv, datetime as dt, hashlib, html, io, os, re, sys, time
import urllib.parse, urllib.request, json

ICI = os.path.dirname(os.path.abspath(__file__))
REGISTRE = os.path.join(ICI, "registre_sources.csv")
CHAMPS = ["id", "url", "emetteur", "titre", "date_publication", "date_consultation", "fichier", "sha256",
          "archive_publique", "statut_archive", "termes"]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"


def telecharger(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "fr,en;q=0.8"})
    with urllib.request.urlopen(req, timeout=60) as r:
        contenu = r.read()
        if contenu[:2] == bytes([0x1F, 0x8B]):  # contenu compressé (gzip), fréquent dans les captures Wayback « id_ »
            import gzip
            contenu = gzip.decompress(contenu)
        return contenu, r.headers.get("Content-Type", ""), r.geturl()


def texte(contenu, ctype):
    if contenu[:4] == b"%PDF" or "pdf" in ctype:
        import pypdf
        lecteur = pypdf.PdfReader(io.BytesIO(contenu))
        return "\n".join((p.extract_text() or "") for p in lecteur.pages), "pdf"
    t = contenu.decode("utf-8", errors="replace")
    t = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)), "html"


def archive_publique(url):
    try:
        req = urllib.request.Request("https://web.archive.org/save/" + url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=180) as r:
            fin = r.geturl()
            if "/web/" in fin:
                return fin, "archivé (Save Page Now)"
    except Exception as e:
        erreur = str(e)[:80]
    else:
        erreur = "réponse sans adresse d'archive"
    try:
        q = "https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe="")
        with urllib.request.urlopen(urllib.request.Request(q, headers={"User-Agent": UA}), timeout=60) as r:
            snap = json.load(r).get("archived_snapshots", {}).get("closest")
        if snap and snap.get("available"):
            return snap["url"], f"échec de l'archivage ({erreur}) ; capture existante du {snap['timestamp'][:8]}"
    except Exception:
        pass
    return "", f"échec de l'archivage ({erreur}) ; aucune capture existante"


def lire_registre():
    if not os.path.exists(REGISTRE):
        return []
    return list(csv.DictReader(open(REGISTRE, encoding="utf-8"), delimiter=";"))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--id", required=True); p.add_argument("--url", required=True)
    p.add_argument("--emetteur", required=True); p.add_argument("--titre", required=True)
    p.add_argument("--date-pub", default="non indiquée"); p.add_argument("--termes", nargs="*", default=[])
    p.add_argument("--pas-wayback", action="store_true")
    p.add_argument("--telecharger-depuis", default="", help="autre adresse de téléchargement (ex. capture Wayback « id_ ») si le site bloque les scripts ; l'URL d'origine reste --url")
    a = p.parse_args()
    os.makedirs(os.path.join(ICI, "fichiers"), exist_ok=True); os.makedirs(os.path.join(ICI, "extraits"), exist_ok=True)

    repli = ""
    try:
        contenu, ctype, url_finale = telecharger(a.telecharger_depuis or a.url)
        txt, nature = texte(contenu, ctype)
        if len(txt.strip()) < 500:
            raise ValueError("contenu vide")
    except Exception as e:
        if a.telecharger_depuis:
            raise
        # Repli : le site refuse les scripts (403, contrôle anti-robots) → capture par l'Internet Archive,
        # puis téléchargement de cette copie tierce (forme « id_ », sans habillage de l'archive).
        capture, statut_capture = archive_publique(a.url)
        m = re.search(r"/web/(\d{14})", capture or "")
        if not m:
            sys.exit(f"Source inaccessible ({e}) et aucune capture d'archive disponible.")
        a.telecharger_depuis = f"https://web.archive.org/web/{m.group(1)}id_/{a.url}"
        a.pas_wayback = True
        repli = f"site inaccessible aux scripts ({str(e)[:40]}) ; {statut_capture} {capture}"
        contenu, ctype, url_finale = telecharger(a.telecharger_depuis)
        txt, nature = texte(contenu, ctype)
    if len(txt.strip()) < 500:
        sys.exit(f"Contenu vide ou quasi vide ({len(contenu)} octets) : source non archivée. Essayer une autre adresse.")
    ext = "pdf" if nature == "pdf" else "html"
    nom = f"fichiers/{a.id}.{ext}"
    open(os.path.join(ICI, nom), "wb").write(contenu)
    empreinte = hashlib.sha256(contenu).hexdigest()
    maintenant = dt.datetime.now().isoformat(timespec="seconds")

    blocs = [f"Source {a.id} — {a.emetteur}, « {a.titre} »", f"URL : {a.url}" + (f" (copie téléchargée depuis {a.telecharger_depuis})" if a.telecharger_depuis else ""), f"Téléchargée le {maintenant} ; SHA-256 {empreinte}", ""]
    for terme in a.termes:
        trouves = [m.start() for m in re.finditer(re.escape(terme), txt, re.IGNORECASE)][:4]
        blocs.append(f"### « {terme} » : {len(trouves)} occurrence(s) affichée(s)")
        for i in trouves:
            blocs.append("… " + txt[max(0, i - 300): i + 300].replace("\n", " ") + " …")
        blocs.append("")
    open(os.path.join(ICI, f"extraits/{a.id}.txt"), "w", encoding="utf-8").write("\n".join(blocs))

    if repli:
        archive, statut = re.search(r"(https?://web\.archive\.org/\S+)", repli).group(1), repli
    else:
        archive, statut = ("", "non demandé") if a.pas_wayback else archive_publique(a.url)
    lignes = [l for l in lire_registre() if l["id"] != a.id]
    lignes.append(dict(id=a.id, url=a.url, emetteur=a.emetteur, titre=a.titre, date_publication=a.date_pub,
                       date_consultation=maintenant, fichier=nom, sha256=empreinte, archive_publique=archive,
                       statut_archive=statut + (f" ; copie locale téléchargée depuis {a.telecharger_depuis}" if a.telecharger_depuis else ""),
                       termes=" | ".join(a.termes)))
    lignes.sort(key=lambda l: l["id"])
    with open(REGISTRE, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CHAMPS, delimiter=";"); w.writeheader(); w.writerows(lignes)
    print("\n".join(blocs)[:6000])
    print(f"\nArchive publique : {statut} {archive}")


if __name__ == "__main__":
    main()
