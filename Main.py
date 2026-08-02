from pages import GithubPages

if (__name__ == "__main__"):
    pages = GithubPages("neon-reports/reports")

    reserve_club = 10779
    reserve_tournaments = [32576]
    main_club = 7906
    main_tournaments = [33704]

    seasons = [84]
    days = 60

    build_id = "CX6wCdoR5esQhR1xVFXwu"

    pages.create_reserve_report(
        "Неон-Д",
        reserve_club=reserve_club,
        reserve_tournaments=reserve_tournaments,
        main_club=main_club,
        main_tournaments=main_tournaments,
        seasons=seasons,
        days=days,
        page_lfl_build_id=build_id,
    )
    # pages.create_main_report(
    #     "Неон",
    #     reserve_club=reserve_club,
    #     reserve_tournaments=reserve_tournaments,
    #     main_club=main_club,
    #     main_tournaments=main_tournaments,
    #     seasons=seasons,
    #     days=days,
    #     page_lfl_build_id=build_id,
    # )

    pages.create_index()
