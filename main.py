import argparse


def handle_project_create():
    print("Creating a project...")


def handle_project_list():
    print("Listing projects...")


def main():
    parser = argparse.ArgumentParser(
        prog="fs25-ledger",
        description="CLI bookkeeping tool for Farming Simulator 25.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Subcommand "project" with alias "proj"
    project_parser = subparsers.add_parser(
        "project",
        aliases=["proj"],
        help="Manage projects",
    )

    # -c and -l cannot be used together (required=True enforces at least one)
    action_group = project_parser.add_mutually_exclusive_group(required=True)
    action_group.add_argument(
        "-c", "--create",
        action="store_true",
        help="Create a new project",
    )
    action_group.add_argument(
        "-l", "--list",
        action="store_true",
        help="List existing projects",
    )

    args = parser.parse_args()

    if args.command in ("project", "proj"):
        if args.create:
            handle_project_create()
        elif args.list:
            handle_project_list()


if __name__ == "__main__":
    main()