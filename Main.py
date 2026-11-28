from pages import GithubPages

if (__name__ == "__main__"):
    pages = GithubPages("neon-reports/reports")

    reserve_club = 9089
    reserve_tournaments = [35014]
    main_club = 1577
    main_tournaments = [33704]

    seasons = [84]
    days = 60

    build_id = "xjVK755t4I9V5dGWA2Zze"

    pages.create_reserve_report(
        "Торпедо-Д",
        reserve_club=reserve_club,
        reserve_tournaments=reserve_tournaments,
        main_club=main_club,
        main_tournaments=main_tournaments,
        seasons=seasons,
        days=days,
        page_lfl_build_id=build_id,
    )
    # pages.create_main_report(
    #     "Катеначчо",
    #     reserve_club=reserve_club,
    #     reserve_tournaments=reserve_tournaments,
    #     main_club=main_club,
    #     main_tournaments=main_tournaments,
    #     seasons=seasons,
    #     days=days,
    #     page_lfl_build_id=build_id,
    # )

    pages.create_index()
