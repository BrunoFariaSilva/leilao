from Leilao.interfaces.cli.cli import Cli


def main():
    cli = Cli()

    if cli.args.command == "novo":
        cli.add_winning_bid()

    elif cli.args.command == "buscar":
        cli.custom_search()

    elif cli.args.command == "ver":
        cli.list_all_winning_bid()

if __name__ == "__main__":
    main()