from loader import SquadsLoader
from report import PlayerInfo, amplua_text

if (__name__ == "__main__"):
    club = 14649
    then_tourn = 27993
    now_tourn = 32576

    then_squad_json = SquadsLoader(club, then_tourn).load_json()
    now_squad_json = SquadsLoader(club, now_tourn).load_json()

    then_squad = {
        p["player_id"]: PlayerInfo(
            p["person_id"],
            p["player_id"],
            p["family_name"] + " " + p["first_name"],
            amplua_text(p["amplua"]),
        )
        for p in then_squad_json["data"] if p["stats"][0] and p["stats"][0]["games"] > 1
    }
    now_squad = {
        p["player_id"]: PlayerInfo(
            p["person_id"],
            p["player_id"],
            p["family_name"] + " " + p["first_name"],
            amplua_text(p["amplua"]),
        )
        for p in now_squad_json["data"] if p["stats"][0] and p["stats"][0]["games"] > 1
    }

    plus = now_squad.keys() - then_squad.keys()
    print("---- Пришли:")
    for pid in plus:
        p = now_squad[pid]
        print(f"* {p.name:20} - {p.amplua_text}")
    print(f"Всего: {len(plus)}")
    print()

    minus = then_squad.keys() - now_squad.keys()
    print("---- Ушли (или ещё не сыграли):")
    for pid in minus:
        p = then_squad[pid]
        print(f"* {p.name:20} - {p.amplua_text}")
    print(f"Всего: {len(minus)}")
    print()

    both = then_squad.keys() & now_squad.keys()
    print("---- Остались:")
    for pid in both:
        p = then_squad[pid]
        print(f"* {p.name:20} - {p.amplua_text}")
    print(f"Всего: {len(both)}")
    print()
