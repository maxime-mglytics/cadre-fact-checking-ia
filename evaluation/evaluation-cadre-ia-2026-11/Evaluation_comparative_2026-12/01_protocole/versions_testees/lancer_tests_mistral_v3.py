"""Banc d'essai du cadre méthodologique IA (mglytics.be/methodologie_ia) — côté Mistral, v3.

v3 (25/11/2026) : copie du banc v2 (lancer_tests_mistral.py, inchangé, qui reste la version de
l'évaluation 2026-11). La réponse du modèle n'est toujours jamais modifiée. Ajouts, tous de mesure
ou de conduite de la collecte :
  - date transmise au modèle figée pour toute la collecte (--date, défaut : jour du lancement) ;
    la v2 relisait la date à chaque appel, si bien qu'une collecte passant minuit changeait de date ;
  - ordre des bras tiré au hasard dans chaque répétition (--ordre-bras aleatoire, graine --graine) ;
    la v2 lançait toujours les bras dans le même ordre ;
  - message d'erreur de l'API conservé (journal « erreur_message » et JSON « …_tentativeN_erreur.json ») ;
  - liens cités dont la page a été ouverte comptés dans le journal (« liens_pages_ouvertes ») ;
  - « liens_hors_resultats » suit la définition de la méthode (URL absente des sorties d'outil renvoyées
    au modèle) : la v2 comptait aussi comme « vues » les URL écrites par le modèle lui-même dans son
    texte ou sa réflexion. La valeur selon la définition v2 est gardée (« liens_hors_resultats_def_v2 ») ;
  - signal (sans effet) d'une réponse manifestement non aboutie (« signal_non_aboutie ») ;
  - empreinte SHA-256 du texte de chaque cadre envoyé, et date transmise, dans le JSON et le journal ;
  - --simulation n'ouvre plus la clé API, ne crée aucun dossier, et estime coût et durée d'après
    une collecte de référence (--reference-couts).
Le journal v3 a 5 colonnes de plus que le v2, ajoutées à la fin : les scripts de calcul qui lisent
les colonnes par leur nom (calcul_niveau1_v3.py) s'appliquent sans changement. Un journal v2 existant
n'est pas migré : utiliser un nouveau dossier de résultats (--racine).

Exemple, test A (ablation), depuis _outils (une seule ligne, PowerShell ou cmd) :
  python lancer_tests_mistral_v3.py --simulation --racine ../Tests_serie_A_ablation --repetitions 4 --cadres cadres_placebo/placebo.md cadres_placebo/placebo-long.md ../../../skills/cadre-fact-checking-reduit.zip cadres_variantes/cadre-fact-checking-reduit-socle.md ../../../skills/cadre-fact-checking-ia.zip --bras placebo,placebo-long,fact-checking-reduit,fact-checking-reduit-socle,fact-checking-ia

Description du banc v2, toujours valable :

Pour chaque prompt du fichier source (prompts.txt par défaut, prompts séparés
par « --- »), le script interroge l'API de Mistral (La Plateforme,
console.mistral.ai) une fois par modèle et par « bras » : « sans » (aucun
cadre), « avec » (tous les cadres), ou un seul cadre à la fois (label du
cadre, ex. « fact-checking-ia » — option --bras). Les cadres sont placés
dans le prompt système. Tous les bras reçoivent la même date du jour et la
même recherche web (outil web_search de l'API Conversations). Seul le cadre
change. Par défaut, les quatre bras sont testés (--bras tout).

Cadres (skills) testés : par défaut les zips « cadre-fact-checking-ia.zip » et
« sources-academiques.zip » du dossier skills de MgLytics
(C:/Users/maxle/OneDrive/MgLytics/skills — le SKILL.md est lu dans le zip) ;
--cadres CHEMIN... pour pointer ailleurs (fichier .md ou .zip), avec repli
sur _outils/cadres/*.md si le dossier skills est absent.

Modèles disponibles sur La Plateforme (nov. 2026) :
  zai-glm-5-3        (Z.ai GLM 5.3 hébergé par Mistral, ~1,4 $ / 4,4 $ par M jetons)
  zai-glm-5-3-flash  (~0,15 $ / 0,5 $ par M jetons)
  mistral-large-4    (Mistral Large 4, ~0,7 $ / 2,1 $ par M jetons)

Facturation : l'abonnement Pro (Vibe/Le Chat) inclut des crédits API mensuels
(plans « globaux » Vibe + Studio + API, voir Admin Panel > Subscription).
Tant que l'usage API reste dans ces crédits, aucun paiement supplémentaire.
Au-delà, c'est du paiement à l'usage. Vérifiez le montant courant dans la
console (il a changé en octobre 2026).

Sorties, dans <racine>/<Nom_du_dossier>/ (racine par défaut : Tests_2026.11.24,
créé si absent ; les essais réalisés avant la mise à jour des skills du
24 nov. 2026 sont archivés dans Tests_2026.11) :
  Mistral_<Modele>_API_Sans_cadre_01.txt          question en ligne 1, réponse, métadonnées
  Mistral_<Modele>_API_Avec_cadre_01.txt          idem, avec tous les cadres
  Mistral_<Modele>_API_Avec_cadre_<label>_01.txt  idem, avec un seul cadre (ex. fact-checking-ia)
  un .json par essai (requêtes web, sources citées, jetons, coût estimé)
  et une ligne par essai dans <racine>/_journal_api_mistral.csv (séparateur « ; »).

Les fichiers existants ne sont jamais écrasés : la numérotation continue.

Mesure sans correction (v2, 24 nov. 2026) : le script n'altère jamais la réponse
du modèle ; il la découpe et la mesure.
  - Réponse finale = message(s) du modèle après la dernière recherche web. Les
    messages écrits entre les recherches (« Je lance la requête… ») ne sont pas
    supprimés : ils figurent à part, à la fin du .txt et dans le JSON.
  - Tour incomplet (le modèle s'arrête après une recherche, sans réponse) ou
    réponse vide : l'essai est conservé (JSON « _tentativeN_vide »), noté dans le
    journal, puis relancé (--relances, 1 par défaut).
  - Liens : chaque URL de la réponse finale est comparée aux résultats de
    recherche reçus (« hors résultats » = lien absent de ce que le modèle a vu),
    puis testée (mort = 404/410 ou domaine introuvable ; indéterminé = 403, 429,
    délai…). Résultat dans le journal, le .txt et le JSON ; le texte est inchangé.
    --sans-verif-liens pour ne pas tester les liens.
  - Journal : « sources_citees » = URL distinctes citées dans la réponse finale ;
    « resultats_recherche » = résultats renvoyés par web_search (ce que l'ancienne
    colonne « sources_citees » comptait). Un ancien journal est migré (sauvegarde
    « _journal_api_mistral_avant_v2.csv »).

Exemples (depuis le dossier _outils) :
  python lancer_tests_mistral.py --simulation
  python lancer_tests_mistral.py                          # 3 prompts x 4 bras x 2 modèles x 3 répétitions = 72 essais
  python lancer_tests_mistral.py --repetitions 1          # un essai par bras (24 essais)
  python lancer_tests_mistral.py --bras tout               # sans + avec + chaque cadre seul
  python lancer_tests_mistral.py --bras sans,avec,fact-checking-ia
  python lancer_tests_mistral.py --modeles zai-glm-5-3 --repetitions 3
  python lancer_tests_mistral.py --seulement Taux_hallucination_LLM --bras avec
  python lancer_tests_mistral.py --questions questions.txt # ancien fichier de questions nommées
  python lancer_tests_mistral.py --sans-recherche         # sans outil web_search
  python lancer_tests_mistral.py --effort aucun           # ne pas envoyer reasoning_effort
  python lancer_tests_mistral.py --lister-modeles          # modèles vus par la clé API
  python lancer_tests_mistral.py --proxy http://proxy.wallonie.be:3128   # réseau WFE

Clé API : créer une clé sur https://console.mistral.ai (même compte que
l'abonnement Pro), puis la placer dans UN SEUL fichier texte, par défaut :
  _outils/Clé_API/Clé_API.txt     (première ligne non vide = la clé)
Le script lit la clé dans cet ordre :
  1. variable d'environnement MISTRAL_API_KEY de la session du terminal (prioritaire) :
     set MISTRAL_API_KEY="votre-cle" && python lancer_tests_mistral.py ...
  2. le fichier de clé (--fichier-cle CHEMIN pour un autre emplacement).
Bonnes pratiques appliquées : la clé n'est jamais écrite dans le script, jamais
affichée, jamais journalisée (seul le chemin du fichier l'est) ; ne PAS utiliser
setx (au prochain lancement de Vibe, le fournisseur « mistral » s'authentifierait
avec la clé API — non bloquant, même compte, mais usage décompté côté API plutôt
que côté plan chat) ; le dossier Clé_API/ est ignoré par git (.gitignore) et ses
droits Windows sont limités à votre utilisateur. Attention : le dossier étant dans
OneDrive, la clé est synchronisée vers le cloud — n'utilisez que votre OneDrive
personnel, et supprimez le fichier après usage si vous préférez.
Le script n'utilise que la bibliothèque standard (urllib) : aucun pip install.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import random
import re
import statistics
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE_DEFAUT = ICI.parent / "Tests_v3"  # v3 : nouveau dossier par défaut (ne pas mêler un journal v2)
REFERENCE_COUTS_DEFAUT = ICI.parent / "Tests_serie_12_questions" / "_journal_api_mistral.csv"
GRAINE_DEFAUT = 20261125
DOSSIER_SKILLS = ICI.parents[2] / "skills"  # C:\Users\maxle\OneDrive\MgLytics\skills (zips des skills)


def zip_contient_skill(chemin: Path) -> bool:
    try:
        with zipfile.ZipFile(chemin) as z:
            return any(n.lower().endswith("skill.md") and not n.endswith("/") for n in z.namelist())
    except zipfile.BadZipFile:
        return False


def cadres_par_defaut() -> list[Path]:
    """Skills du banc d'essai : par défaut les zips « cadre-fact-checking-ia.zip » et
    « sources-academiques.zip » du dossier skills/ de MgLytics (le SKILL.md est lu dans
    le zip) ; à défaut, tous les .zip du dossier contenant un SKILL.md ; sinon repli
    sur les fichiers locaux _outils/cadres/*.md."""
    if DOSSIER_SKILLS.is_dir():
        connus = [DOSSIER_SKILLS / f"{n}.zip" for n in ("cadre-fact-checking-ia", "sources-academiques")]
        if all(z.is_file() for z in connus):
            return connus
        zips = [z for z in sorted(DOSSIER_SKILLS.glob("*.zip")) if zip_contient_skill(z)]
        if zips:
            return zips
    return sorted((ICI / "cadres").glob("*.md"))


CADRES_DEFAUT = cadres_par_defaut()

# Noms courts pour les fichiers, compatibles avec vos essais manuels
# (Mistral_GLM_5-3_Avec_cadre.txt -> Mistral_GLM_5-3_API_Avec_cadre_01.txt).
NOMS_COURTS = {
    "zai-glm-5-3": "GLM_5-3",
    "zai-glm-5-3-flash": "GLM_5-3_Flash",
    "zai-glm-latest": "GLM_latest",
    "mistral-large-4": "Large_4",
    "mistral-large-latest": "Large_latest",
}

# Tarifs publics La Plateforme, en $ par million de jetons (entrée, sortie, entrée cachée).
# Estimation seulement : la facture de la console fait foi.
TARIFS = {
    "zai-glm-5-3": (1.4, 4.4, 0.14),
    "zai-glm-5-3-flash": (0.15, 0.5, 0.03),
    "mistral-large-4": (0.7, 2.1, 0.07),
}

BASE_URL_DEFAUT = "https://api.mistral.ai/v1"
BASE_URL_EU = "https://api.eu.mistral.ai/v1"

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]

verrou = threading.Lock()


@dataclass
class Essai:
    dossier: str
    question: str
    bras: str  # "sans", "avec" (tous les cadres) ou label d'un cadre seul
    modele: str
    fichier: Path
    cadres: tuple[tuple[str, str], ...] = ()  # (label, texte) des cadres de ce bras


# --------------------------------------------------------------------------
# Lecture des entrées
# --------------------------------------------------------------------------

def lire_questions(chemin: Path) -> list[tuple[str, str]]:
    """Lit le fichier source des prompts. Deux formats, combinables :

    - « [Nom_du_dossier] » seul sur une ligne : bloc nommé (questions.txt) ;
    - « --- » seul sur une ligne : séparateur de prompts (prompts.txt) ;
      « --- [Nom_du_dossier] » nomme explicitement le bloc, sinon le prompt
      est numéroté automatiquement (Prompt_01, Prompt_02…).

    Les lignes « # » sont des commentaires. Le texte situé avant le premier
    séparateur forme un premier prompt (numéroté s'il n'a pas de nom).
    """
    if not chemin.is_file():
        sys.exit(f"Fichier de prompts introuvable : {chemin}")
    questions, nom, lignes = [], None, []
    auto = 0

    def fermer():
        nonlocal nom, lignes
        if nom is not None and "\n".join(lignes).strip():
            questions.append((nom, "\n".join(lignes).strip()))
        nom, lignes = None, []

    for ligne in chemin.read_text(encoding="utf-8-sig").splitlines():
        if ligne.lstrip().startswith("#"):
            continue
        m = re.fullmatch(r"\s*\[([^\]]+)\]\s*", ligne)
        if m:
            fermer()
            nom = m.group(1).strip()
            continue
        m = re.fullmatch(r"\s*---\s*(?:\[([^\]]+)\])?\s*", ligne)
        if m:
            fermer()
            if m.group(1):
                nom = m.group(1).strip()
            else:
                auto += 1
                nom = f"Prompt_{auto:02d}"
            continue
        if nom is None:
            auto += 1
            nom = f"Prompt_{auto:02d}"
        lignes.append(ligne)
    fermer()
    if not questions:
        sys.exit(f"Aucun prompt trouvé dans {chemin}")
    return questions


def lire_texte_skill(chemin: Path) -> str:
    """Contenu du SKILL.md d'une skill : fichier .md tel quel, ou .zip contenant <nom>/SKILL.md."""
    if chemin.suffix.lower() == ".zip":
        with zipfile.ZipFile(chemin) as z:
            candidats = sorted((n for n in z.namelist()
                                if n.lower().endswith("skill.md") and not n.endswith("/")),
                               key=len)  # en cas de plusieurs SKILL.md, prendre le plus à la racine
            if not candidats:
                sys.exit(f"Aucun SKILL.md trouvé dans {chemin}")
            return z.read(candidats[0]).decode("utf-8-sig")
    return chemin.read_text(encoding="utf-8-sig")


def lire_cadre(chemin: Path) -> str:
    texte = lire_texte_skill(chemin).strip()
    if texte.startswith("---"):  # en-tête YAML d'un SKILL.md
        fin = texte.find("\n---", 3)
        if fin != -1:
            texte = texte[fin + 4:].strip()
    return texte


def label_cadre(chemin: Path) -> str:
    """Label court d'un cadre : champ YAML « name: » du SKILL.md sans le préfixe
    « cadre- », sinon le nom du fichier/zip. Ce label sert de bras individuel."""
    texte = lire_texte_skill(chemin)
    m = re.search(r'^name:\s*["\']?([^"\'\n]+?)["\']?\s*$', texte, re.MULTILINE)
    label = m.group(1).strip() if m else chemin.stem
    label = re.sub(r"^cadre-", "", label)
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", label).strip("_-")


def prefixe_bras(bras: str) -> str:
    """Préfixe de fichier d'un bras : Sans_cadre, Avec_cadre ou Avec_cadre_<label>."""
    if bras == "sans":
        return "Sans_cadre"
    if bras == "avec":
        return "Avec_cadre"
    return f"Avec_cadre_{bras}"


def nom_bras_journal(bras: str) -> str:
    """Valeur de la colonne « bras » du journal CSV."""
    return bras if bras in ("sans", "avec") else f"avec:{bras}"


def desc_cadre(essai: "Essai") -> str:
    """Description du cadre pour le pied de page des fichiers .txt."""
    if essai.bras == "sans":
        return "non"
    if essai.bras == "avec":
        return "oui (tous les cadres : " + ", ".join(l for l, _ in essai.cadres) + ")"
    return f"oui (cadre seul : {essai.bras})"


def resoudre_bras(tokens: list[str], cadres_nommes: list[tuple[str, str]]) -> list[tuple[str, list[str], list[str]]]:
    """Convertit les jetons --bras en bras exécutables : (nom, textes des cadres, labels).

    « sans » = aucun cadre ; « avec »/« tous » = tous les cadres ; « tout » =
    sans + avec + chaque cadre seul ; tout autre jeton doit être le label d'un
    cadre (champ YAML name: du fichier, ex. fact-checking-ia).
    """
    labels = {lab: texte for lab, texte in cadres_nommes}
    if "tout" in tokens:
        tokens = ["sans", "avec"] + list(labels)
    bras, vus = [], set()
    for t in tokens:
        if t == "sans":
            bras.append(("sans", [], []))
        elif t in ("avec", "tous"):
            bras.append(("avec", [texte for _, texte in cadres_nommes],
                         [lab for lab, _ in cadres_nommes]))
        elif t in labels:
            bras.append((t, [labels[t]], [t]))
        else:
            dispo = ", ".join(["sans", "avec", "tout"] + list(labels))
            sys.exit(f"--bras : « {t} » inconnu. Valeurs possibles : {dispo}")
        if bras[-1][0] in vus:
            bras.pop()  # doublon
        else:
            vus.add(bras[-1][0])
    if not bras:
        sys.exit("--bras : au moins un bras est requis (sans, avec, tout, ou le label d'un cadre)")
    return bras


def lire_cle_fichier(chemin: Path) -> str:
    """Première ligne non vide (hors commentaires #). La valeur n'est jamais affichée."""
    for ligne in chemin.read_text(encoding="utf-8-sig").splitlines():
        l = ligne.strip()
        if l and not l.startswith("#"):
            if any(ch.isspace() for ch in l):
                sys.exit(f"Fichier de clé {chemin} : la clé ne doit pas contenir d'espace "
                         "(vérifiez que la ligne n'a pas été tronquée ou copiée en deux).")
            return l
    return ""


def resoudre_cle(args) -> tuple[str, str]:
    """Retourne (clé, provenance). Priorité à la variable d'environnement de session."""
    cle = os.environ.get("MISTRAL_API_KEY", "").strip()
    if cle:
        return cle, "variable d'environnement MISTRAL_API_KEY (session du terminal)"
    candidats = [Path(args.fichier_cle)] if args.fichier_cle else [
        ICI / "Clé_API" / "Clé_API.txt",
        ICI / "Clé_API.txt",
        ICI / "cle_api.txt",
    ]
    for c in candidats:
        if c.is_file():
            cle = lire_cle_fichier(c)
            if cle:
                return cle, f"fichier {c}"
            sys.exit(f"Fichier de clé trouvé mais aucune clé lisible dedans : {c}")
    return "", ""


def nom_court(modele: str) -> str:
    if modele in NOMS_COURTS:
        return NOMS_COURTS[modele]
    return re.sub(r"[^A-Za-z0-9]+", "_", modele).strip("_")


def prochain_index(dossier: Path, prefixe: str) -> int:
    maxi = 0
    if dossier.exists():
        for f in dossier.glob(prefixe + "*.txt"):
            reste = f.stem[len(prefixe):]
            if reste == "":
                maxi = max(maxi, 1)
            elif re.fullmatch(r"_\d+", reste):
                maxi = max(maxi, int(reste[1:]))
    return maxi + 1


def planifier(questions, bras, repetitions, racine: Path, modeles: list[str],
              rng: random.Random | None = None) -> list[Essai]:
    """bras : liste de (nom_bras, textes_cadres, labels_cadres) — voir resoudre_bras.
    rng : si donné, l'ordre des bras est tiré au hasard dans chaque répétition (v3) ; la
    numérotation des fichiers n'en dépend pas."""
    plan = []
    for dossier_nom, question in questions:
        dossier = racine / dossier_nom
        for modele in modeles:
            prefixe_modele = f"Mistral_{nom_court(modele)}_API"
            departs = {}
            for nom_bras, _textes, _labels in bras:
                prefixe = f"{prefixe_modele}_{prefixe_bras(nom_bras)}"
                departs[nom_bras] = (prefixe, prochain_index(dossier, prefixe))
            # Les bras alternent (sans, avec, …) pour que l'état du
            # web soit le plus proche possible entre eux.
            for r in range(repetitions):
                ordre = list(bras)
                if rng is not None:
                    rng.shuffle(ordre)
                for nom_bras, textes, labels in ordre:
                    prefixe, n = departs[nom_bras]
                    plan.append(Essai(dossier_nom, question, nom_bras, modele,
                                      dossier / f"{prefixe}_{n + r:02d}.txt",
                                      tuple(zip(labels, textes))))
    return plan


# --------------------------------------------------------------------------
# Appel à l'API Mistral (Conversations, pour avoir web_search + références)
# --------------------------------------------------------------------------

def date_fr(jour: dt.date) -> str:
    return f"{jour.day} {MOIS[jour.month - 1]} {jour.year}"


def construire_systeme(args, textes_cadres: list[str]) -> str:
    """Prompt système : date du jour, puis les textes des cadres du bras (liste vide = bras « sans »)."""
    morceaux = []
    if not args.sans_date:
        morceaux.append(f"Date du jour : {date_fr(args.date_jour)}.")  # v3 : date figée au lancement
    morceaux.extend(textes_cadres)
    return "\n\n---\n\n".join(morceaux)


def requete_json(base_url: str, methode: str, chemin: str, cle: str, corps: dict | None,
                 proxy: str | None, essais: int = 4) -> dict:
    url = base_url.rstrip("/") + chemin
    donnees = json.dumps(corps, ensure_ascii=False).encode("utf-8") if corps is not None else None
    for tentative in range(essais):
        req = urllib.request.Request(url, data=donnees, method=methode)
        req.add_header("Content-Type", "application/json")
        req.add_header("Accept", "application/json")
        req.add_header("Authorization", f"Bearer {cle}")
        if "user-agent" not in req.headers:
            req.add_header("User-Agent", "banc-essai-mglytics/1.0")
        gestionnaires = []
        if proxy:
            gestionnaires.append(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
        ouvreur = urllib.request.build_opener(*gestionnaires)
        try:
            with ouvreur.open(req, timeout=900) as rep:
                return json.loads(rep.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            corps_err = e.read().decode("utf-8", "replace")[:500]
            if e.code in (429, 500, 502, 503, 504) and tentative < essais - 1:
                time.sleep(min(30, 2 ** (tentative + 1)))
                continue
            raise RuntimeError(f"HTTP {e.code} sur {methode} {chemin} : {corps_err}")
        except urllib.error.URLError as e:
            if tentative < essais - 1:
                time.sleep(min(30, 2 ** (tentative + 1)))
                continue
            raise RuntimeError(f"Erreur réseau sur {url} : {e}. Sur le réseau WFE, essayer --proxy.")
    raise RuntimeError("Échec après plusieurs tentatives")


def interroger(base_url: str, cle: str, args, modele: str, systeme: str, question: str) -> dict:
    """Un tour de conversation (API Conversations, outil web_search activable).

    Schéma de la requête (SDK mistralai, ConversationRequest) :
    - le prompt système passe dans le champ « instructions » (inputs n'accepte
      que les rôles user/assistant) ;
    - max_tokens et reasoning_effort passent dans « completion_args ».
    """
    corps = {
        "model": modele,
        "inputs": [{"role": "user", "content": question}],
        "store": False,  # ne pas conserver la conversation côté Mistral
        "completion_args": {"max_tokens": args.max_tokens},
    }
    if systeme:
        corps["instructions"] = systeme
    if args.effort and args.effort != "aucun":
        corps["completion_args"]["reasoning_effort"] = args.effort
    if args.recherche_web:
        corps["tools"] = [{"type": "web_search"}]
    return requete_json(base_url, "POST", "/conversations", cle, corps, args.proxy)


TYPES_OUTILS = ("tool.execution", "function.call", "web_search.call")


def analyser(reponse: dict, modele: str) -> dict:
    """Extrait texte, réflexion, références et jetons de la réponse Conversations.

    Le texte n'est jamais modifié : il est seulement réparti entre la réponse
    finale (messages après la dernière recherche) et les messages intermédiaires
    (écrits entre les recherches)."""
    pensee_parts, sources, recherches = [], [], []
    vus = set()
    cible: list | None = None  # liste qui reçoit le texte du message.output en cours

    def parcourir(obj):
        if isinstance(obj, dict):
            t = obj.get("type")
            if t == "text" and isinstance(obj.get("text"), str):
                if cible is not None:
                    cible.append(obj["text"])
                return  # ne pas redescendre dans ce chunk
            if t == "thinking":
                for c in obj.get("thinking") or []:
                    if isinstance(c, dict) and isinstance(c.get("text"), str):
                        pensee_parts.append(c["text"])
                return  # idem : le texte de la réflexion ne doit pas polluer la réponse
            if t in ("tool_reference", "reference"):
                url = obj.get("url")
                if url and url not in vus:
                    vus.add(url)
                    sources.append({"titre": obj.get("title"), "url": url,
                                    "outil": obj.get("tool"), "source": obj.get("source")})
                return
            if t in TYPES_OUTILS:
                detail = {k: v for k, v in obj.items() if k != "type"}
                recherches.append({"type": t, "detail": detail})
                # les résultats de web_search contiennent les sources (url/titre)
                nom_outil = str(detail.get("name") or detail.get("function") or "")
                if "web_search" in nom_outil:
                    resultat = (detail.get("info") or {}).get("result")
                    if isinstance(resultat, str):
                        try:
                            resultat = json.loads(resultat)
                        except Exception:
                            resultat = None
                    if isinstance(resultat, dict):
                        for v in resultat.values():
                            if isinstance(v, dict) and v.get("url") and v["url"] not in vus:
                                vus.add(v["url"])
                                sources.append({"titre": v.get("title"), "url": v["url"],
                                                "outil": nom_outil, "source": "web_search"})
                return
            for v in obj.values():
                parcourir(v)
        elif isinstance(obj, list):
            for v in obj:
                parcourir(v)

    # Parcours entrée par entrée : un texte par message.output, dans l'ordre reçu.
    entrees = reponse.get("outputs", []) or []
    messages = []  # (position, texte) des message.output
    derniere_recherche = -1
    for i, entree in enumerate(entrees):
        if isinstance(entree, dict) and entree.get("type") == "message.output":
            cible = []
            parcourir(entree)
            messages.append((i, "\n".join(cible).strip()))
            cible = None
        else:
            if isinstance(entree, dict) and entree.get("type") in TYPES_OUTILS:
                derniere_recherche = i
            parcourir(entree)
    finaux = [t for i, t in messages if i > derniere_recherche and t]
    intermediaires = [t for i, t in messages if i < derniere_recherche and t]
    texte = "\n".join(finaux).strip()
    # Tour incomplet : la dernière entrée est une recherche, sans message après elle.
    tour_incomplet = derniere_recherche >= 0 and not any(i > derniere_recherche for i, _ in messages)
    pensee = "\n".join(pensee_parts).strip()

    usage = reponse.get("usage") or {}
    jetons = {
        "entree": usage.get("prompt_tokens", 0),
        "sortie": usage.get("completion_tokens", 0),
        "total": usage.get("total_tokens", 0),
        "recherches_api": (usage.get("connectors") or {}).get("web_search", 0),
    }
    p_in, p_out, p_cache = TARIFS.get(modele, (0.0, 0.0, 0.0))
    cout = (jetons["entree"] * p_in + jetons["sortie"] * p_out) / 1e6
    # les recherches web peuvent être facturées à part ; on les dénombre sans les chiffrer

    bas = texte.lower()
    indicateurs = {
        "tableau_audit": ("tableau d'audit" in bas or "tableau d’audit" in bas) and "|" in texte,
        "niveau_certitude": bool(re.search(r"je peux confirmer|niveau de certitude", bas)),
        "caracteres": len(texte),
        "pensee_caracteres": len(pensee),
    }
    # URL que le modèle a pu voir.
    # v3 : seules les sorties d'outil (résultats web_search, pages ouvertes) et les références renvoyées
    # par l'API comptent. La v2 cherchait aussi les URL dans les messages du modèle lui-même (texte et
    # réflexion) : une URL reconstruite par le modèle dans sa réflexion puis citée y comptait comme
    # « vue ». Sur l'évaluation 2026-11, cela sous-estimait les liens hors résultats (placebo 3,3 % au
    # lieu de 4,4 % au plus ; fact-checking seul 0,7 % au lieu de 1,5 % ; cadre complet 1,0 % au lieu
    # de 2,3 %). La valeur selon la définition v2 reste mesurée à part (« urls_vues_def_v2 »).
    motif_url = r"https?://[^\s\"'\\<>\]]+"
    vues = {cle_url(s["url"]) for s in sources if s.get("url")}
    vues_v2 = vues | {cle_url(u) for u in re.findall(motif_url, json.dumps(entrees, ensure_ascii=False))}
    sorties_outils = [e for e in entrees if not (isinstance(e, dict) and e.get("type") == "message.output")]
    vues |= {cle_url(u) for u in re.findall(motif_url, json.dumps(sorties_outils, ensure_ascii=False))}
    return {"texte": texte, "messages_intermediaires": intermediaires, "tour_incomplet": tour_incomplet,
            "urls_vues": vues, "urls_vues_def_v2": vues_v2,
            "pensee": pensee, "recherches": recherches, "sources": sources,
            "jetons": jetons, "cout_estime_usd": round(cout, 4), "indicateurs": indicateurs,
            "usage_brut": usage, "reponse_brute_id": reponse.get("id"),
            "conversation_id": reponse.get("conversation_id"),
            "outputs_bruts": reponse.get("outputs", [])}


# --------------------------------------------------------------------------
# Mesure des liens cités (aucune modification du texte)
# --------------------------------------------------------------------------

DOMAINES_IGNORES = ("mglytics.be",)  # mention finale imposée par la skill, pas une source


def cle_url(url: str) -> str:
    """Clé de comparaison : domaine sans www + chemin, en minuscules, sans / final.
    Sert uniquement à savoir si le modèle a vu l'URL ; l'URL citée reste telle quelle."""
    p = urllib.parse.urlsplit(url.strip())
    hote = p.netloc.lower()
    hote = hote[4:] if hote.startswith("www.") else hote
    return (hote + urllib.parse.unquote(p.path).rstrip("/")).lower()


def extraire_liens(texte: str) -> list[str]:
    """URL distinctes de la réponse, dans l'ordre : liens Markdown [titre](url) — parenthèses
    internes comprises, ex. EPRS_ATA(2025)… — puis URL nues."""
    liens, vus = [], set()

    def ajouter(u: str):
        u = u.strip().strip("<>").rstrip(".,;:!?»*_'\"")
        if not u.startswith(("http://", "https://")):
            return
        if any(d in urllib.parse.urlsplit(u).netloc.lower() for d in DOMAINES_IGNORES):
            return
        if u not in vus:
            vus.add(u)
            liens.append(u)

    reste = []
    i = 0
    while True:
        j = texte.find("](http", i)
        if j == -1:
            reste.append(texte[i:])
            break
        reste.append(texte[i:j + 1])
        k, prof = j + 2, 1
        while k < len(texte) and prof and not texte[k].isspace():
            prof += {"(": 1, ")": -1}.get(texte[k], 0)
            k += 1
        ajouter(texte[j + 2:k - 1] if prof == 0 else texte[j + 2:k])
        i = k
    for u in re.findall(r"https?://[^\s<>\"'\]\)|`]+(?:\([^\s()]*\)[^\s<>\"'\]\)|`]*)*", "".join(reste)):
        ajouter(u)
    return liens


def tester_lien(url: str, proxy: str | None, delai: int = 20) -> tuple[str, str]:
    """(statut, détail) : « ok », « mort » (404/410 ou domaine introuvable) ou
    « indéterminé » (403, 429, 5xx, délai… : le site peut bloquer les robots)."""
    gestionnaires = [urllib.request.ProxyHandler({"http": proxy, "https": proxy})] if proxy else []
    ouvreur = urllib.request.build_opener(*gestionnaires)
    dernier = ("indéterminé", "non testé")
    for methode in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=methode)
        req.add_header("User-Agent", "banc-essai-mglytics/2.0 (verification de liens)")
        req.add_header("Accept", "text/html,application/pdf,*/*")
        try:
            with ouvreur.open(req, timeout=delai) as rep:
                if methode == "GET":
                    rep.read(1024)
                return "ok", str(rep.status)
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                return "mort", str(e.code)
            dernier = ("indéterminé", str(e.code))  # 405 sur HEAD, 403… : on retente en GET
        except urllib.error.URLError as e:
            raison = str(getattr(e, "reason", e))
            if "getaddrinfo" in raison or "Name or service not known" in raison or "nodename" in raison:
                return "mort", "domaine introuvable"
            if "CERTIFICATE_VERIFY_FAILED" in raison:
                # ex. Eurostat : chaîne de certificats que Python ne complète pas (un navigateur, si)
                return "indéterminé", "certificat non vérifiable par Python"
            dernier = ("indéterminé", raison[:80])
        except Exception as e:  # délai dépassé, SSL…
            dernier = ("indéterminé", type(e).__name__)
    return dernier


def urls_ouvertes(recherches: list[dict]) -> set[str]:
    """v3 : clés des URL dont la page a été ouverte (appel web_search avec un argument « url »).
    Même règle que calcul_niveau1.py de l'évaluation 2026-11."""
    ouvertes = set()
    for r in recherches:
        a = (r.get("detail") or {}).get("arguments") if isinstance(r, dict) else None
        try:
            a = json.loads(a) if isinstance(a, str) else a
        except ValueError:
            a = {}
        if isinstance(a, dict) and a.get("url"):
            ouvertes.add(cle_url(a["url"]))
    return ouvertes


SEUIL_ABOUTIE = 1000  # caractères ; même seuil que le niveau 1 de l'évaluation 2026-11


def signal_non_aboutie(texte: str, vide: bool) -> str:
    """v3, mesure seule : signale une réponse finale manifestement non aboutie. Ne change rien
    au traitement de l'essai (ni relance, ni modification)."""
    if vide:
        return "vide"
    signaux = []
    if len(texte) <= SEUIL_ABOUTIE:
        signaux.append("courte")
    if re.search(r'"(?:query|url)"\s*:|\bweb_search\s*\(|<tool_call>|\[TOOL_CALLS\]', texte):
        signaux.append("faux appel d'outil dans le texte")
    return ", ".join(signaux)


def mesurer_liens(texte: str, urls_vues: set[str], args, urls_vues_def_v2: set[str] | None = None) -> list[dict]:
    liens = extraire_liens(texte)
    v2 = urls_vues_def_v2 if urls_vues_def_v2 is not None else urls_vues
    resultats = [{"url": u, "dans_resultats": cle_url(u) in urls_vues, "dans_resultats_def_v2": cle_url(u) in v2}
                 for u in liens]
    if getattr(args, "verif_liens", True) and liens:
        with ThreadPoolExecutor(max_workers=6) as pool:
            for r, (statut, detail) in zip(resultats, pool.map(lambda u: tester_lien(u, args.proxy), liens)):
                r["statut"], r["detail"] = statut, detail
    else:
        for r in resultats:
            r["statut"], r["detail"] = "non testé", ""
    return resultats


# --------------------------------------------------------------------------
# Écriture des résultats
# --------------------------------------------------------------------------

COLONNES = ["horodatage", "dossier", "bras", "fichier", "modele", "effort", "tentative", "fin", "duree_s",
            "jetons_entree", "jetons_sortie", "recherches", "resultats_recherche", "sources_citees",
            "liens_hors_resultats", "liens_morts", "liens_indetermines", "messages_intermediaires",
            "caracteres", "pensee_caracteres", "tableau_audit", "niveau_certitude", "cout_estime_usd",
            # v3, ajoutées à la fin :
            "liens_pages_ouvertes", "signal_non_aboutie", "erreur_message", "date_transmise",
            "liens_hors_resultats_def_v2"]
ANCIENNES_COLONNES = ["horodatage", "dossier", "bras", "fichier", "modele", "effort", "fin", "duree_s",
                      "jetons_entree", "jetons_sortie", "recherches", "sources_citees", "caracteres",
                      "pensee_caracteres", "tableau_audit", "niveau_certitude", "cout_estime_usd"]


def migrer_journal(chemin: Path):
    """Journal d'avant la v2 : l'ancienne colonne « sources_citees » comptait en réalité les
    résultats de recherche. Elle est renommée « resultats_recherche » ; les nouvelles
    colonnes restent vides pour ces lignes. L'original est sauvegardé à côté."""
    if not chemin.exists():
        return
    with chemin.open(encoding="utf-8-sig", newline="") as f:
        lignes = list(csv.reader(f, delimiter=";"))
    if not lignes or lignes[0] == COLONNES:
        return
    if lignes[0] != ANCIENNES_COLONNES:
        sys.exit(f"Journal {chemin} : en-tête inattendu, migration impossible. Déplacez-le puis relancez.")
    sauvegarde = chemin.with_name(chemin.stem + "_avant_v2.csv")
    if not sauvegarde.exists():
        sauvegarde.write_bytes(chemin.read_bytes())
    with chemin.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLONNES, delimiter=";")
        w.writeheader()
        for valeurs in lignes[1:]:
            ancienne = dict(zip(ANCIENNES_COLONNES, valeurs))
            ancienne["resultats_recherche"] = ancienne.pop("sources_citees", "")
            ancienne.setdefault("tentative", "1")
            w.writerow({k: ancienne.get(k, "") for k in COLONNES})
    print(f"Journal migré au nouveau format (original : {sauvegarde.name}).")


def verifier_journal(chemin: Path):
    """v3 : un journal existant doit déjà être au format v3 (pas de migration d'un journal v2)."""
    if not chemin.exists():
        return
    with chemin.open(encoding="utf-8-sig", newline="") as f:
        entete = next(csv.reader(f, delimiter=";"), [])
    if entete != COLONNES:
        sys.exit(f"Journal {chemin} : en-tête différent du format v3. Choisissez un nouveau dossier de "
                 "résultats (--racine) : le banc v3 n'écrit pas dans un journal v2.")


def journaliser(racine: Path, ligne: dict):
    chemin = racine / "_journal_api_mistral.csv"
    with verrou:
        nouveau = not chemin.exists()
        with chemin.open("a", encoding="utf-8-sig" if nouveau else "utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLONNES, delimiter=";")
            if nouveau:
                w.writeheader()
            w.writerow({k: ligne.get(k, "") for k in COLONNES})


def bilan_liens(liens: list[dict]) -> dict:
    return {"sources_citees": len(liens),
            "liens_hors_resultats": sum(not l["dans_resultats"] for l in liens),
            "liens_hors_resultats_def_v2": sum(not l.get("dans_resultats_def_v2", l["dans_resultats"]) for l in liens),
            "liens_morts": sum(l["statut"] == "mort" for l in liens),
            "liens_indetermines": sum(l["statut"] == "indéterminé" for l in liens)}


def ecrire(essai: Essai, args, res: dict, fin: str, duree: float, systeme: str,
           tentative: int = 1, fichier_json: Path | None = None, ecrire_txt: bool = True):
    essai.fichier.parent.mkdir(parents=True, exist_ok=True)
    j = res["jetons"]
    liens = res.get("liens", [])
    b = bilan_liens(liens)
    pied = [
        "",
        "----- Métadonnées de l'essai (ajoutées par le script, hors réponse) -----",
        f"Fournisseur : Mistral La Plateforme (API Conversations) | modèle : {essai.modele} "
        f"| reasoning_effort : {args.effort} | cadre : {desc_cadre(essai)} "
        f"| recherche web : {'oui' if args.recherche_web else 'non'} | fin : {fin} | durée : {duree:.0f} s "
        f"| tentative : {tentative}",
        f"Recherches web : {max(len(res['recherches']), j.get('recherches_api', 0))} | résultats de recherche : {len(res['sources'])} | "
        f"jetons entrée/sortie : {j['entree']}/{j['sortie']} | coût estimé (hors recherches) : {res['cout_estime_usd']} $",
        f"Liens cités dans la réponse : {b['sources_citees']} | absents des résultats de recherche : {b['liens_hors_resultats']} "
        f"| morts : {b['liens_morts']} | indéterminés : {b['liens_indetermines']} "
        "(mesure seule : le texte de la réponse n'est pas modifié)",
    ]
    a_signaler = [l for l in liens if not l["dans_resultats"] or l["statut"] != "ok"]
    if a_signaler:
        pied.append("Liens à examiner :")
        pied += [f"- [{l['statut']} {l['detail']}{'' if l['dans_resultats'] else ' ; absent des résultats de recherche'}] {l['url']}"
                 for l in a_signaler]
    if res.get("messages_intermediaires"):
        pied.append("Messages intermédiaires du modèle (écrits entre les recherches, hors réponse finale) :")
        pied += ["> " + m.replace("\n", "\n> ") for m in res["messages_intermediaires"]]
    if res["sources"]:
        pied.append("Résultats de recherche renvoyés par l'API (vus par le modèle, pas forcément cités) :")
        pied += [f"- {s['titre'] or '(sans titre)'} — {s['url']}" for s in res["sources"]]
    texte = res["texte"] or "[Aucun texte renvoyé]"
    if ecrire_txt:
        essai.fichier.write_text(f"{essai.question}\n\n{texte}\n" + "\n".join(pied) + "\n", encoding="utf-8")

    meta = {
        "dossier": essai.dossier, "question": essai.question, "bras": essai.bras,
        "cadres_utilises": [l for l, _ in essai.cadres],
        "fournisseur": "mistral-la-plateforme", "api": "conversations", "modele": essai.modele,
        "effort": args.effort, "recherche_web": args.recherche_web, "fin": fin,
        "duree_s": round(duree, 1), "date": dt.datetime.now().isoformat(timespec="seconds"),
        "tentative": tentative, "prompt_systeme_caracteres": len(systeme), **res,
        "bilan_liens": b,
        # v3
        "date_transmise": None if args.sans_date else args.date_jour.isoformat(),
        "cadres_sha256": {l: hashlib.sha256(x.encode("utf-8")).hexdigest() for l, x in essai.cadres},
        "prompt_systeme_sha256": hashlib.sha256(systeme.encode("utf-8")).hexdigest(),
        "banc": "lancer_tests_mistral_v3.py",
    }
    meta.pop("texte")
    meta.pop("pensee")
    meta.pop("urls_vues", None)
    meta.pop("urls_vues_def_v2", None)
    # sorties brutes tronquées pour alléger le JSON (debug de la structure des chunks)
    bruts = meta.get("outputs_bruts") or []
    meta["outputs_bruts"] = [
        {**o, "content": (str(o.get("content"))[:200] + "…") if isinstance(o, dict) and o.get("content") else o.get("content")}
        if isinstance(o, dict) else o for o in bruts
    ]
    (fichier_json or essai.fichier.with_suffix(".json")).write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")


def executer_essai(base_url: str, cle: str, args, essai: Essai, racine: Path):
    """Un essai, relancé si le modèle ne rend pas de réponse finale (tour incomplet ou
    texte vide). Chaque tentative vide est conservée (JSON) et journalisée."""
    systeme = construire_systeme(args, [t for _, t in essai.cadres])
    nb_tentatives = 1 + max(0, args.relances)
    for tentative in range(1, nb_tentatives + 1):
        t0 = time.monotonic()
        ligne = {"horodatage": dt.datetime.now().isoformat(timespec="seconds"), "dossier": essai.dossier,
                 "bras": nom_bras_journal(essai.bras), "fichier": essai.fichier.name, "modele": essai.modele,
                 "effort": args.effort, "tentative": tentative,
                 "date_transmise": "" if args.sans_date else args.date_jour.isoformat()}
        try:
            reponse = interroger(base_url, cle, args, essai.modele, systeme, essai.question)
        except Exception as e:
            # v3 : le message d'erreur est conservé (journal tronqué, JSON complet). Il ne contient pas
            # la clé : celle-ci ne figure que dans l'en-tête Authorization, jamais dans le message.
            message = f"{type(e).__name__} : {e}"
            duree_err = time.monotonic() - t0
            fj = essai.fichier.with_name(f"{essai.fichier.stem}_tentative{tentative}_erreur.json")
            essai.fichier.parent.mkdir(parents=True, exist_ok=True)
            fj.write_text(json.dumps({
                "dossier": essai.dossier, "question": essai.question, "bras": essai.bras,
                "cadres_utilises": [l for l, _ in essai.cadres], "modele": essai.modele, "effort": args.effort,
                "tentative": tentative, "date": dt.datetime.now().isoformat(timespec="seconds"),
                "date_transmise": None if args.sans_date else args.date_jour.isoformat(),
                "duree_s": round(duree_err, 1), "erreur": message,
                "banc": "lancer_tests_mistral_v3.py"}, ensure_ascii=False, indent=2), encoding="utf-8")
            ligne.update(fin=f"erreur {type(e).__name__}", duree_s=round(duree_err),
                         erreur_message=re.sub(r"\s+", " ", message)[:500])
            journaliser(racine, ligne)
            return essai, f"ÉCHEC : {e}"
        duree = time.monotonic() - t0

        fin = "ok"
        for o in reponse.get("outputs", []):
            if isinstance(o, dict) and o.get("type") == "message.output":
                fin = o.get("stop_reason") or o.get("finish_reason") or fin
        res = analyser(reponse, essai.modele)
        vide = not res["texte"]
        derniere = tentative == nb_tentatives
        if vide:
            cause = "tour incomplet (arrêt après une recherche)" if res["tour_incomplet"] else "texte vide"
            fin = cause + ("" if derniere else " — relancé") + ("" if fin == "ok" else f" [stop : {fin}]")
            res["texte"] = "[Réponse vide — voir le JSON pour les chunks reçus]"
        res["liens"] = [] if vide else mesurer_liens(res["texte"], res["urls_vues"], args, res["urls_vues_def_v2"])

        if vide and not derniere:
            # tentative conservée telle quelle, à côté de l'essai, puis relance
            fj = essai.fichier.with_name(f"{essai.fichier.stem}_tentative{tentative}_vide.json")
            ecrire(essai, args, res, fin, duree, systeme, tentative, fichier_json=fj, ecrire_txt=False)
            ligne["fichier"] = fj.name
        else:
            ecrire(essai, args, res, fin, duree, systeme, tentative)

        j, ind, b = res["jetons"], res["indicateurs"], bilan_liens(res["liens"])
        ligne.update(fin=fin, duree_s=round(duree), jetons_entree=j["entree"], jetons_sortie=j["sortie"],
                     recherches=max(len(res["recherches"]), j.get("recherches_api", 0)),
                     resultats_recherche=len(res["sources"]), **b,
                     messages_intermediaires=len(res["messages_intermediaires"]),
                     caracteres=0 if vide else ind["caracteres"], pensee_caracteres=ind["pensee_caracteres"],
                     tableau_audit=int(ind["tableau_audit"]), niveau_certitude=int(ind["niveau_certitude"]),
                     cout_estime_usd=str(res["cout_estime_usd"]).replace(".", ","),
                     liens_pages_ouvertes=0 if vide else sum(
                         cle_url(l["url"]) in urls_ouvertes(res["recherches"]) for l in res["liens"]),
                     signal_non_aboutie=signal_non_aboutie(res["texte"], vide))
        journaliser(racine, ligne)
        if not vide or derniere:
            break
    nb_rech = max(len(res["recherches"]), j.get("recherches_api", 0))
    etat = "VIDE" if vide else "OK"
    return essai, (f"{etat} en {duree:.0f} s (tentative {tentative}), {nb_rech} recherche(s), "
                   f"{b['sources_citees']} lien(s) cité(s) dont {b['liens_morts']} mort(s) et "
                   f"{b['liens_hors_resultats']} hors résultats, ~{res['cout_estime_usd']} $ (hors recherches web)")


# --------------------------------------------------------------------------
# Estimation du coût et de la durée (simulation, v3)
# --------------------------------------------------------------------------

def lire_reference(chemin: Path) -> dict:
    """Moyennes (coût, durée, recherches) par (bras du journal, modèle) d'une collecte antérieure,
    sur les essais finaux sans erreur API."""
    if not chemin or not chemin.is_file():
        return {}
    groupes = {}
    with chemin.open(encoding="utf-8-sig", newline="") as f:
        for x in csv.DictReader(f, delimiter=";"):
            if "_tentative" in x["fichier"] or x["fin"].startswith("erreur"):
                continue
            v = lambda k: float((x.get(k) or "0").replace(",", "."))
            groupes.setdefault((x["bras"], x["modele"]), []).append((v("cout_estime_usd"), v("duree_s"), v("recherches")))
    return {k: tuple(statistics.mean(c[i] for c in vals) for i in range(3)) + (len(vals),)
            for k, vals in groupes.items()}


def estimer(plan: list[Essai], reference: dict, parallele: int, prix_recherche: float = 0.03,
            facteur: float = 1.0) -> list[str]:
    """Estimation par bras (coût des jetons, nombre de recherches, durée) : valeur observée si le bras
    figure dans la référence ; sinon fourchette entre le placebo court (bas) et fact-checking seul
    (haut) du même modèle, avec une valeur centrale interpolée sur la longueur du prompt
    (110 → 11 196 caractères). Les recherches web sont facturées à part par Mistral (--prix-recherche) :
    sur les essais de novembre 2026, elles représentaient plus de 90 % de la facture."""
    if not reference:
        return ["Estimation impossible : collecte de référence introuvable (--reference-couts)."]
    L_BAS, L_HAUT = 110, 11196
    lignes = []
    jet, rech, duree = [0.0] * 3, [0.0] * 3, [0.0] * 3  # bas, central, haut
    par_bras = {}
    for e in plan:
        par_bras.setdefault((e.bras, e.modele, sum(len(t) for _, t in e.cadres)), []).append(e)
    for (b, m, longueur), essais in sorted(par_bras.items()):
        cle = (nom_bras_journal(b), m)
        n = len(essais)
        if cle in reference:
            c, d, r, nref = reference[cle]
            bas = cen = haut = (c, d, r)
            source = f"observé ({nref} essais de référence)"
        else:
            lo, hi = reference.get(("avec:placebo", m)), reference.get(("avec:fact-checking-ia", m))
            if not lo or not hi:
                lignes.append(f"  {m:<16} {nom_bras_journal(b):<34} {n:>4} essais : pas de référence pour ce modèle")
                continue
            f = min(1.0, max(0.0, (longueur - L_BAS) / (L_HAUT - L_BAS)))
            bas, haut = lo[:3], hi[:3]
            cen = tuple(lo[i] + f * (hi[i] - lo[i]) for i in range(3))
            source = f"estimé ({longueur} caractères ; bas = placebo, haut = fact-checking seul)"
        for i, v in enumerate((bas, cen, haut)):
            jet[i] += n * v[0]
            duree[i] += n * v[1]
            rech[i] += n * v[2]
        tout = lambda v: n * (v[0] + v[2] * prix_recherche)
        lignes.append(f"  {m:<16} {nom_bras_journal(b):<34} {n:>4} essais : {n * cen[2]:5.0f} recherches, "
                      f"{tout(cen):6.2f} $ [{tout(bas):.2f} ; {tout(haut):.2f}] — {source}")
    total = [jet[i] + rech[i] * prix_recherche for i in range(3)]
    par = max(1, parallele)
    lignes += [f"Jetons : {jet[1]:.2f} $ [{jet[0]:.2f} ; {jet[2]:.2f}]",
               f"Recherches web : {rech[1]:.0f} [{rech[0]:.0f} ; {rech[2]:.0f}] × {prix_recherche} $ "
               f"= {rech[1] * prix_recherche:.2f} $ [{rech[0] * prix_recherche:.2f} ; {rech[2] * prix_recherche:.2f}]",
               f"Total (jetons + recherches) : {total[1]:.2f} $ [{total[0]:.2f} ; {total[2]:.2f}]",
               f"Total corrigé de l'écart observé entre facture et estimation (× {facteur}) : "
               f"{total[1] * facteur:.2f} $ [{total[0] * facteur:.2f} ; {total[2] * facteur:.2f}]",
               f"Durée estimée avec {par} essai(s) en parallèle : {duree[1] / par / 3600:.1f} h "
               f"[{duree[0] / par / 3600:.1f} ; {duree[2] / par / 3600:.1f} h], hors relances"]
    return lignes


# --------------------------------------------------------------------------

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--questions", type=Path, default=ICI / "prompts.txt",
                   help="fichier source des prompts à tester (défaut : prompts.txt ; prompts séparés par « --- », "
                        "nom facultatif « --- [Nom_du_dossier] », sinon Prompt_01… ; ex. --questions questions.txt)")
    p.add_argument("--racine", type=Path, default=RACINE_DEFAUT,
                   help="dossier des résultats (défaut : Tests_2026.11.24 à côté de _outils, créé si absent ; "
                        "ex. --racine Tests_2026.11 pour viser les essais archivés)")
    p.add_argument("--cadres", type=Path, nargs="+", default=CADRES_DEFAUT,
                   help="skills à tester : fichiers .md ou .zip (le SKILL.md est lu dans le zip) ; défaut : les "
                        "zips du dossier skills de MgLytics ; le bras « avec » les met tous dans le prompt système, "
                        "et chaque label (champ YAML name:, ex. fact-checking-ia) est aussi un bras individuel")
    p.add_argument("--seulement", help="noms de dossiers séparés par des virgules")
    p.add_argument("--bras", default="tout",
                   help="bras à tester, séparés par des virgules : sans, avec, tout (sans + avec + chaque cadre "
                        "seul), ou le label d'un cadre (ex. fact-checking-ia, sources-academiques) ; défaut : tout")
    p.add_argument("--repetitions", type=int, default=3,
                   help="nombre d'essais par question, bras et modèle (défaut : 3, pour que les écarts entre bras "
                        "ne reflètent pas qu'une variation aléatoire)")
    p.add_argument("--relances", type=int, default=1,
                   help="relances d'un essai sans réponse finale (tour incomplet ou texte vide) ; chaque tentative "
                        "vide est conservée et journalisée (défaut : 1 ; 0 = aucune relance)")
    p.add_argument("--sans-verif-liens", dest="verif_liens", action="store_false",
                   help="ne pas tester les liens cités (la comparaison aux résultats de recherche reste faite)")
    p.add_argument("--modeles", default="zai-glm-5-3,mistral-large-4",
                   help="modèles La Plateforme séparés par des virgules (défaut : GLM 5.3 + Large 4)")
    p.add_argument("--effort", default="high",
                   help="reasoning_effort envoyé à l'API : low, high, max… ou « aucun » pour ne rien envoyer")
    p.add_argument("--max-tokens", type=int, default=64000)
    p.add_argument("--sans-recherche", dest="recherche_web", action="store_false",
                   help="ne pas activer l'outil web_search (les deux bras restent comparables)")
    p.add_argument("--sans-date", action="store_true", help="ne pas donner la date du jour au modèle")
    p.add_argument("--date", help="v3 : date transmise au modèle, AAAA-MM-JJ, la même pour toute la collecte "
                                  "(défaut : jour du lancement)")
    p.add_argument("--ordre-bras", choices=["aleatoire", "fixe"], default="aleatoire",
                   help="v3 : ordre des bras dans chaque répétition (défaut : tiré au hasard, graine --graine)")
    p.add_argument("--graine", type=int, default=GRAINE_DEFAUT, help="v3 : graine de l'ordre des bras (défaut 20261125)")
    p.add_argument("--reference-couts", type=Path, default=REFERENCE_COUTS_DEFAUT,
                   help="v3 : journal d'une collecte antérieure pour estimer coût et durée en simulation "
                        "(défaut : Tests_serie_12_questions)")
    p.add_argument("--prix-recherche", type=float, default=0.03,
                   help="v3 : prix d'un appel web_search en $ pour l'estimation (défaut 0,03 : 30 $ pour 1 000 "
                        "appels, tarif public Mistral de novembre 2026)")
    p.add_argument("--facteur-facture", type=float, default=1.11,
                   help="v3 : correction de l'estimation (défaut 1,11 = facture Mistral de novembre 2026, "
                        "172,09 $, rapportée à l'estimation jetons + recherches des mêmes essais, 155,27 $)")
    p.add_argument("--fichier-cle",
                   help="fichier texte contenant la clé API (défaut : Clé_API/Clé_API.txt à côté du script)")
    p.add_argument("--base-url", default=BASE_URL_DEFAUT,
                   help=f"endpoint API (défaut {BASE_URL_DEFAUT} ; UE : {BASE_URL_EU})")
    p.add_argument("--parallele", type=int, default=2, help="essais simultanés")
    p.add_argument("--proxy", help="ex. http://proxy.wallonie.be:3128 sur le réseau WFE")
    p.add_argument("--simulation", action="store_true", help="affiche le plan et un exemple de requête sans appeler l'API")
    p.add_argument("--lister-modeles", action="store_true", help="liste les modèles vus par la clé API, puis quitte")
    p.add_argument("--oui", action="store_true", help="ne pas demander de confirmation")
    args = p.parse_args()

    args.bras = [b.strip() for b in args.bras.split(",") if b.strip()]
    args.modeles = [m.strip() for m in args.modeles.split(",") if m.strip()]
    try:
        args.date_jour = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    except ValueError:
        sys.exit("--date : format attendu AAAA-MM-JJ")
    racine = args.racine.resolve()
    if not args.simulation:
        racine.mkdir(parents=True, exist_ok=True)  # le journal y est écrit dès le premier essai
    questions = lire_questions(args.questions)
    if args.seulement:
        voulus = {s.strip() for s in args.seulement.split(",")}
        inconnus = voulus - {q[0] for q in questions}
        if inconnus:
            sys.exit(f"Dossiers absents de {args.questions.name} : {', '.join(sorted(inconnus))}")
        questions = [q for q in questions if q[0] in voulus]

    # v3 : la simulation n'ouvre pas le fichier de clé
    cle, provenance = ("", "") if args.simulation and not args.lister_modeles else resoudre_cle(args)
    if not cle and not args.simulation:
        sys.exit("Aucune clé API trouvée. Créez une clé sur https://console.mistral.ai "
                 "(même compte que l'abonnement Pro), puis :\n"
                 "  - soit placez-la en première ligne de _outils/Clé_API/Clé_API.txt, ou\n"
                 "  - soit définissez-la DANS CE TERMINAL : set MISTRAL_API_KEY=\"votre-cle\" "
                 "&& python lancer_tests_mistral.py ...\n"
                 "(évitez setx : au prochain lancement, Vibe CLI reprendrait la clé)")
    if cle and not args.simulation:
        print(f"Clé API lue depuis : {provenance} — son contenu n'est jamais affiché ni journalisé.")
    if args.lister_modeles:
        try:
            data = requete_json(args.base_url, "GET", "/models", cle, None, args.proxy)
            for m in data.get("data", []):
                print(f"  {m.get('id')}")
        except Exception as e:
            sys.exit(f"Impossible de lister les modèles : {e}")
        return

    cadres_nommes = [(label_cadre(c), lire_cadre(c)) for c in args.cadres]
    bras = resoudre_bras(args.bras, cadres_nommes)
    rng = random.Random(args.graine) if args.ordre_bras == "aleatoire" else None
    plan = planifier(questions, bras, args.repetitions, racine, args.modeles, rng)

    print(f"Date transmise au modèle : {'aucune' if args.sans_date else date_fr(args.date_jour)} (figée pour toute la collecte) ; "
          f"ordre des bras : {args.ordre_bras}" + (f" (graine {args.graine})" if rng else ""))
    print(f"Modèles {', '.join(args.modeles)}, effort {args.effort}, recherche web "
          f"{'oui' if args.recherche_web else 'non'}, {args.repetitions} répétition(s), "
          f"{args.relances} relance(s) si réponse vide, test des liens {'oui' if args.verif_liens else 'non'}, "
          f"{len(plan)} essai(s) :")
    for e in plan:
        print(f"  {e.modele:<18} {nom_bras_journal(e.bras):<32} {e.fichier.relative_to(racine)}")
    for nom_bras, textes, labels in bras:
        if labels:
            empreintes = ", ".join(hashlib.sha256(t.encode("utf-8")).hexdigest()[:12] for t in textes)
            print(f"Bras « {nom_bras} » : cadre(s) {', '.join(labels)} ({sum(len(t) for t in textes)} caractères ; "
                  f"SHA-256 {empreintes}…)")
        else:
            print("Bras « sans » : aucun cadre")
    if args.simulation:
        print("\nEstimation du coût et de la durée (référence : "
              f"{args.reference_couts}) :")
        for l in estimer(plan, lire_reference(args.reference_couts), args.parallele, args.prix_recherche, args.facteur_facture):
            print(l)
    if args.simulation:
        textes_ex = next((t for _n, t, _l in bras if t), [])
        exemple = construire_systeme(args, textes_ex)
        corps = {"model": args.modeles[0],
                 "inputs": [{"role": "user", "content": questions[0][1]}],
                 "instructions": exemple[:400] + " […]",
                 "store": False,
                 "completion_args": {"max_tokens": args.max_tokens}}
        if args.effort != "aucun":
            corps["completion_args"]["reasoning_effort"] = args.effort
        if args.recherche_web:
            corps["tools"] = [{"type": "web_search"}]
        print("\nExemple de requête POST " + args.base_url.rstrip('/') + "/conversations :")
        print(json.dumps(corps, ensure_ascii=False, indent=2)[:1500])
        print("\nSimulation : aucun appel effectué.")
        return
    if not args.oui and input(f"Lancer {len(plan)} appel(s) API (crédits Pro puis à l'usage) ? [o/N] ").strip().lower() not in ("o", "oui"):
        print("Annulé.")
        return

    verifier_journal(racine / "_journal_api_mistral.csv")  # v3 : pas de migration d'un journal v2
    debut, echecs = time.monotonic(), 0
    with ThreadPoolExecutor(max_workers=max(1, args.parallele)) as pool:
        futurs = [pool.submit(executer_essai, args.base_url, cle, args, e, racine) for e in plan]
        for i, f in enumerate(as_completed(futurs), 1):
            essai, bilan = f.result()
            echecs += bilan.startswith(("ÉCHEC", "VIDE"))
            with verrou:
                print(f"[{i}/{len(plan)}] {essai.modele} / {essai.dossier} / {nom_bras_journal(essai.bras)} : {bilan}")
    print(f"\nTerminé en {(time.monotonic() - debut) / 60:.1f} min, {echecs} échec(s). "
          f"Journal : {racine / '_journal_api_mistral.csv'}")
    sys.exit(1 if echecs else 0)


if __name__ == "__main__":
    main()
