"""Extrai o recorte da Série A (2025 e 2026) do projeto transfermarkt-datasets.

Uso: python scripts/extrair_recorte.py
Só filtra linhas e colunas; nenhum valor da fonte é alterado.
Necessita apenas da biblioteca padrão do Python.
"""
import csv
import gzip
import io
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

URL_BASE = "https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data/"
DESTINO = Path(__file__).resolve().parent.parent / "dados"
COMPETICAO = "BRA1"
ANOS = ("2025", "2026")

COLUNAS = {
    "games": ["game_id", "competition_id", "season", "round", "date", "home_club_id",
              "away_club_id", "home_club_goals", "away_club_goals",
              "home_club_name", "away_club_name", "url"],
    "game_lineups": ["game_lineups_id", "date", "game_id", "player_id", "club_id",
                     "player_name", "type", "position", "number", "team_captain"],
    "game_events": ["game_event_id", "date", "game_id", "minute", "type", "club_id",
                    "player_id", "description", "player_in_id"],
    "players": ["player_id", "name", "country_of_birth", "country_of_citizenship",
                "date_of_birth", "position", "sub_position"],
}
SAIDAS = {"games": "jogos_serie_a.csv", "game_lineups": "escalacoes_serie_a.csv",
          "game_events": "eventos_serie_a.csv", "players": "jogadores.csv"}


def ler(tabela):
    """Percorre uma tabela remota compactada, linha a linha."""
    req = urllib.request.Request(f"{URL_BASE}{tabela}.csv.gz",
                                 headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as resposta:
        texto = io.TextIOWrapper(gzip.GzipFile(fileobj=resposta), encoding="utf-8")
        yield from csv.DictReader(texto)


def gravar(tabela, linhas):
    with open(DESTINO / SAIDAS[tabela], "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, COLUNAS[tabela], extrasaction="ignore",
                                  lineterminator="\n")
        escritor.writeheader()
        escritor.writerows(linhas)
    print(f"{SAIDAS[tabela]}: {len(linhas)} linhas")


def main():
    DESTINO.mkdir(exist_ok=True)
    jogos = [j for j in ler("games")
             if j["competition_id"] == COMPETICAO and j["date"][:4] in ANOS]
    ids_jogos = {j["game_id"] for j in jogos}

    def filtrar(tabela):
        return [x for x in ler(tabela) if x["game_id"] in ids_jogos]

    with ThreadPoolExecutor(3) as executor:
        escalacoes = executor.submit(filtrar, "game_lineups")
        eventos = executor.submit(filtrar, "game_events")
        jogadores = executor.submit(lambda: list(ler("players")))
        escalacoes, eventos, jogadores = (
            escalacoes.result(), eventos.result(), jogadores.result())

    ids_jogadores = {e["player_id"] for e in escalacoes}
    gravar("games", jogos)
    gravar("game_lineups", escalacoes)
    gravar("game_events", eventos)
    gravar("players", [p for p in jogadores if p["player_id"] in ids_jogadores])
    (DESTINO / "ORIGEM.txt").write_text(
        f"Fonte: {URL_BASE}\nProjeto: https://github.com/dcaribou/transfermarkt-datasets "
        f"(CC0-1.0)\nExtraído em: {date.today().isoformat()}\n"
        f"Filtro: competition_id = {COMPETICAO}, ano da partida em {', '.join(ANOS)}\n",
        encoding="utf-8")


if __name__ == "__main__":
    main()
