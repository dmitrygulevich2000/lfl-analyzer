import os
from datetime import date, datetime
from dataclasses import dataclass
from transliterate import translit

from render import HtmlRenderer, MdRenderer
from report import *


@dataclass
class ReportEntry:
    path_rel_to_index: str
    created_at: date


@dataclass
class ReportDirectory:
    name: str
    reports: list[ReportEntry]


class GithubPages:
    FILENAME_DATE_FORMAT = "%d_%m_%Y"

    def __init__(self, directory):
        self.directory = directory

    def create_reserve_report(self, name_russian, *, reserve_club, reserve_tournaments, main_club, main_tournaments, seasons, days, page_lfl_build_id):
        report = SequenceReport(header=NameDateHeaderReport(name_russian, reserve_club),
                                reports=[
            SequenceReport(header=HeaderReport("Турнирное положение"),
                           reports=[
                               TournamentReport(reserve_tournaments[0], {reserve_club, NEON_D_CLUB_ID}),
                               TournamentReport(main_tournaments[0], {main_club, NEON_CLUB_ID}),
            ]
            ),
            SequenceReport(header=HeaderReport("Последние матчи"), reports=[
                ColumnsReport(SequenceReport(reports=[
                    LastMatchesReport(reserve_club, days),
                    LastMatchesClubStatsReport(reserve_club, days, page_lfl_build_id),
                ]),
                    LastMatchesPlayerStatsReport(reserve_club, days, page_lfl_build_id)
                ),
            ]),
            SequenceReport(header=SeasonsHeaderReport(seasons), reports=[
                SeasonsClubStatsReport(reserve_club, seasons, page_lfl_build_id),
                SeasonsPlayerStatsReport(reserve_club, seasons, page_lfl_build_id),
            ]),
            SeasonsStatsWithMainReport(reserve_club, main_club, seasons, page_lfl_build_id),
        ]
        )
        report.build()
        self.create_report(name_russian, report)

    def create_main_report(self, name_russian, *, main_club, main_tournaments, reserve_club=None, reserve_tournaments=None, seasons, days, page_lfl_build_id):
        all_reports = [
            SequenceReport(header=HeaderReport("Турнирное положение"),
                           reports=[TournamentReport(main_tournaments[0], {main_club, NEON_CLUB_ID})] +
                           ([] if reserve_club is None else
                           [TournamentReport(reserve_tournaments[0], {reserve_club, NEON_D_CLUB_ID})])
                           ),
            SequenceReport(header=HeaderReport("Последние матчи"), reports=[
                ColumnsReport(SequenceReport(reports=[
                    LastMatchesReport(main_club, days),
                    LastMatchesClubStatsReport(main_club, days, page_lfl_build_id),
                ]),
                    LastMatchesPlayerStatsReport(main_club, days, page_lfl_build_id)
                ),
            ]),
            SequenceReport(header=TournamentsHeaderReport(main_tournaments), reports=[
                SeasonsClubStatsReport(main_club, seasons, page_lfl_build_id, main_tournaments),
                SeasonsPlayerStatsReport(main_club, seasons, page_lfl_build_id, main_tournaments),
            ]),

        ]
        if reserve_club is not None:
            assert (reserve_tournaments is not None)
            all_reports.append(SequenceReport(header=HeaderReport("Основа + Дубль"), reports=[
                SeasonsClubsClubStatsReport([main_club, reserve_club], seasons, page_lfl_build_id),
                SeasonsClubsPlayerStatsReport([main_club, reserve_club], seasons, page_lfl_build_id),
            ]))

        report = SequenceReport(header=NameDateHeaderReport(name_russian, main_club),
                                reports=all_reports)

        report.build()
        self.create_report(name_russian, report)

    def create_report(self, name_russian: str, report: Report):
        report_dir = os.path.join(
            self._reports_dir(),
            translit(name_russian, 'ru', reversed=True).lower().translate(str.maketrans(" -", "__", "'"))
        )
        today = date.today().strftime(GithubPages.FILENAME_DATE_FORMAT)

        os.makedirs(report_dir, exist_ok=True)
        with open("{}/name.txt".format(report_dir), "w") as f:
            f.write(name_russian)
        with open("{}/{}.html".format(report_dir, today), "w") as f:
            f.write(f"---\ntitle: {name_russian}\nlayout: report\n---\n")
            renderer = HtmlRenderer(f)
            report.render(renderer, 2)

    def create_index(self):
        report_dirs = self._scan_for_reports()

        with open(self._index_file(), "w") as f:
            self._append_to_index(f, report_dirs)

    def _scan_for_reports(self):
        report_dirs = []
        for subdir in os.scandir(self._reports_dir()):
            if subdir.name in [".", ".."] or not subdir.is_dir():
                continue
            report_entries = []
            for report_file in os.scandir(subdir.path):
                if (not report_file.name.endswith((".html", ".md"))):
                    continue
                report_date = datetime.strptime(
                    report_file.name.rstrip(".html").rstrip(".md"),
                    GithubPages.FILENAME_DATE_FORMAT
                )
                report_entries.append(ReportEntry(
                    os.path.relpath(report_file.path, self._index_dir()),
                    report_date
                ))
                report_entries.sort(reverse=True, key=lambda e: e.created_at)

            with open(subdir.path + "/name.txt", "r") as f:
                name = f.readline()
            if (report_entries):
                report_dirs.append(ReportDirectory(
                    name,
                    report_entries
                ))

        report_dirs.sort(reverse=True, key=lambda d: d.reports[0].created_at)
        return report_dirs

    def _append_to_index(self, file, report_dirs: List[ReportDirectory]):
        file.write("## neon-reports\n\n")
        for i, dir in enumerate(report_dirs):
            if i > 0 and report_dirs[i-1].reports[0].created_at.year != dir.reports[0].created_at.year:
                file.write("---\n\n")
            file.write(f"* {dir.name}\n")
            for rep in dir.reports:
                file.write(f"  * [{rep.created_at.strftime(DISPLAY_DATE_FORMAT)}]({rep.path_rel_to_index})\n")
            file.write("\n")

    def _reports_dir(self):
        return self.directory

    def _index_dir(self):
        return self.directory

    def _index_file(self):
        return os.path.join(self._index_dir(), "README.md")
