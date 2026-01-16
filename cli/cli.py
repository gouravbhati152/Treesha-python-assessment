import argparse
from app.database import SessionLocal
from app import crud, schemas

def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers(dest="command")

    create = subparsers.add_parser("create")
    create.add_argument("--title", required=True)
    create.add_argument("--priority", default="medium")

    list_cmd = subparsers.add_parser("list")

    args = parser.parse_args()
    db = SessionLocal()

    if args.command == "create":
        task = schemas.TaskCreate(title=args.title, priority=args.priority)
        created = crud.create_task(db, task)
        print(f"Created task {created.id}")

    elif args.command == "list":
        tasks = crud.get_tasks(db)
        for t in tasks:
            print(f"{t.id}. {t.title} [{t.status}] ({t.priority})")

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
