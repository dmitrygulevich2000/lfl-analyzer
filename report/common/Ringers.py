from dataclasses import dataclass
from typing import Dict

AMPLUA_TEXTS = ["вр", "защ", "п/з", "нап"]


def amplua_text(amplua):
    return AMPLUA_TEXTS[amplua - 1]


@dataclass
class PlayerInfo:
    person_id: int
    player_id: int
    name: str
    amplua_text: str
    birthday: str


@dataclass
class RingerInfo:
    protocol_person_id: int
    real_person_id: int
    is_club_player: bool  # club players (not listed by accident) are still counted in turnout & age stats


ringers_by_match_id: Dict[int, Dict[int, RingerInfo]] = {
    # весна 2026
    # Панорама
    924125579: {
        # Борисов - Бычков
        170733: RingerInfo(
            170733,
            120515,
            False,
        ),
        # Васильев - Баринов
        109843: RingerInfo(
            109843,
            183397,
            False,
        ),
        # Строкань - Рачицкий
        178909: RingerInfo(
            178909,
            131549,
            False,
        ),
    },
    # Пираты
    924125583: {
        # Васильев - Баринов
        109843: RingerInfo(
            109843,
            183397,
            False,
        ),
        # Каршибаев -  Шаматава
        157171: RingerInfo(
            157171,
            65032,
            False,
        )
    },
    # Рапид
    924125596: {
        # Каршибаев -  Шаматава
        157171: RingerInfo(
            157171,
            65032,
            True,
        ),
    },
    # Тандер
    924125621: {
        # Васильев - Баринов
        109843: RingerInfo(
            109843,
            183397,
            False,
        ),
    },
    # Торпедо
    924125630: {
        # Беляков - Попов
        210035: RingerInfo(
            210035,
            195060,
            False,
        ),
        # Суханов - Федин
        57682: RingerInfo(
            57682,
            -1,
            False,
        ),
        # Колобов - Нистюк
        131492: RingerInfo(
            131492,
            226109,
            False,
        ),
    },
    # СА
    924125613: {
        # Антонов - Калацкий
        9955: RingerInfo(
            9955,
            228561,
            True,
        ),
    },
}


def is_ringer(mid: int, peid: int) -> bool:
    return mid in ringers_by_match_id and peid in ringers_by_match_id[mid]


def is_club_player(mid: int, peid: int) -> bool:
    return not is_ringer(mid, peid) or ringers_by_match_id[mid][peid].is_club_player


def get_person_id(mid: int, protocol_person_id: int) -> PlayerInfo:
    if mid in ringers_by_match_id:
        if protocol_person_id in ringers_by_match_id[mid]:
            return ringers_by_match_id[mid][protocol_person_id].real_person_id
    return protocol_person_id


def get_player_info(mid: int, player_json: Dict) -> PlayerInfo:
    if mid in ringers_by_match_id:
        protocol_person_id = player_json["person_id"]
        if protocol_person_id in ringers_by_match_id[mid]:
            ringer = ringers_by_match_id[mid][protocol_person_id]
            return manual_player_info_by_person_id[ringer.real_person_id]
    return PlayerInfo(
        player_json["person_id"],
        player_json["player_id"],
        player_json["player_name"],
        amplua_text(player_json["amplua"]),
        player_json["birthday"],
    )


manual_player_info_by_person_id = {
    120515: PlayerInfo(
        120515,
        273478,
        "Бычков Фёдор",
        "вр",
        "2007-02-20",
    ),
    183397: PlayerInfo(
        183397,
        220152,
        "Баринов Денис",
        "п/з",
        "2001-09-29",
    ),
    131549: PlayerInfo(
        131549,
        151123,
        "Рачицкий Павел",
        "нап",
        "1998-09-30",
    ),
    65032: PlayerInfo(
        65032,
        23056,
        "Шаматава Лаша",
        "защ",
        "1989-02-13",
    ),
    195060: PlayerInfo(
        195060,
        235890,
        "Попов Максим",
        "п/з",
        "2001-09-30",
    ),
    226109: PlayerInfo(
        226109,
        277275,
        "Нистюк Алексей",
        "вр",
        "2004-10-08",
    ),
    228561: PlayerInfo(
        228561,
        280368,
        "Калацкий Максим",
        "нап",
        "1996-08-21",
    ),
    -1: PlayerInfo(
        -1,
        -1,
        "Федин Никита",
        "защ",
        "2000-03-27",
    ),
}
