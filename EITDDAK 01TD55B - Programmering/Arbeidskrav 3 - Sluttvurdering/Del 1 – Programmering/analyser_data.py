"""Les lagrede bibelvers og sammenlign ordantall i WEB og KJV."""

import argparse
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

import pandas as pd
from matplotlib.figure import Figure

from database import DATABASE


MAPPE = Path(__file__).resolve().parent
FIGUR = MAPPE / "ordantall.png"


def les_ordantall(database: Path, alle: bool = False) -> pd.DataFrame:
    """Sammenlign de faste analyseversene eller alle komplette par i biblioteket."""
    if not database.is_file():
        raise ValueError("Databasen mangler. Kjør database.py først.")
    sporring = """
        SELECT v.referanse, o.kode, t.tekst
        FROM vers AS v
        CROSS JOIN oversettelser AS o
        LEFT JOIN verstekster AS t
          ON t.referanse = v.referanse AND t.oversettelseskode = o.kode
        WHERE o.kode IN ('web', 'kjv') AND (? = 1 OR v.i_analyse = 1)
        ORDER BY v.referanse, o.kode
    """
    with closing(sqlite3.connect(database.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        data = pd.read_sql_query(sporring, db, params=(int(alle),))
    if data.empty:
        raise ValueError("Ingen referanser funnet i utvalget.")

    data["ord"] = data["tekst"].fillna("").str.split().str.len()
    par = data.pivot(index="referanse", columns="kode", values="ord")
    par = par.reindex(columns=["web", "kjv"]).fillna(0)
    ufullstendige = par.index[par.eq(0).any(axis=1)]
    if len(ufullstendige):
        melding = "Mangler en eller begge tekster for " + ", ".join(ufullstendige)
        if not alle:
            raise ValueError(melding + ". Kjør hent_data.py for å oppdatere utvalget.")
        print(melding + ". Disse versene utelates fra sammenligningen.")
        par = par.drop(ufullstendige)
    if par.empty:
        raise ValueError("Utvalget inneholder ingen komplette verspar.")
    return par.astype(int).rename(columns={"web": "WEB", "kjv": "KJV"})


def lag_figur(ordantall: pd.DataFrame, fil: Path) -> None:
    """Lagre to liggende stolper per vers med samme skala."""
    figur = Figure(figsize=(9, max(5.5, 1.5 + 0.42 * len(ordantall))), layout="constrained")
    akse = figur.subplots()
    ordantall.plot.barh(ax=akse, color=["#246182", "#D08632"], width=0.78)
    akse.invert_yaxis()
    akse.set(title="Ord per bibelvers i to engelske oversettelser",
             xlabel="Antall ord", ylabel="Bibelvers")
    akse.legend(title="Oversettelse")
    akse.set_axisbelow(True)
    akse.grid(axis="x", alpha=0.25)
    figur.savefig(fil, dpi=160)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alle", action="store_true",
                        help="Sammenlign alle komplette verspar i databasen.")
    args = parser.parse_args()
    ordantall = les_ordantall(DATABASE, alle=args.alle)
    forskjell = ordantall["WEB"] - ordantall["KJV"]
    tabell = ordantall.copy()
    tabell["WEB minus KJV"] = forskjell
    print(tabell.rename_axis(index="Referanse", columns=None).to_string())

    storst = forskjell.abs().max()
    referanser = forskjell.index[forskjell.abs() == storst]
    print(f"\nStørste absolutte forskjell: {storst} ord ({', '.join(referanser)}).")
    print(f"Samlet for {len(tabell)} vers: WEB {ordantall['WEB'].sum()} ord, "
          f"KJV {ordantall['KJV'].sum()} ord.")
    print("Hvert ord er telt ved å dele teksten ved mellomrom eller linjeskift.")
    print("Resultatet gjelder bare de valgte versene.")
    fil = MAPPE / "ordantall_alle.png" if args.alle else FIGUR
    lag_figur(ordantall, fil)
    print(f"Figuren er lagret i {fil.name}.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, sqlite3.Error, pd.errors.DatabaseError) as feil:
        sys.exit(f"Analysen stoppet: {feil}")
