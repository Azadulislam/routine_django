"""
setup.py — Run all default management commands in dependency order.

Usage:
    python setup.py              # Run all commands
    python setup.py --fresh      # Drop & recreate DB, then run all commands
"""

import subprocess
import sys
import os

MANAGE = [sys.executable, "manage.py"]

# (label, command_args)
# Order matters — dependencies first
COMMANDS = [
    ("Migrate database",          ["migrate"]),
    ("Seed organizations",        ["seed_organizations"]),
    ("Load statuses",             ["load_status_data"]),
    ("Load days",                 ["load_default_days"]),
    ("Load timeslots",            ["load_default_timeslots"]),
    ("Load departments",          ["load_departments"]),
    ("Load semesters",            ["load_semesters"]),
    ("Populate batch years",      ["populate_batch_year"]),
    ("Add default batches",       ["add_default_batch"]),
    ("Add default classrooms",    ["add_default_classroom"]),
    ("Add default courses",       ["add_default_courses"]),
    ("Load teachers",             ["load_teachers"]),
    ("Seed app settings",         ["seed_settings"]),
    ("Create default users",      ["create_default_users"]),
]


def run(label, args):
    print(f"\n{'='*55}")
    print(f"  {label}")
    print(f"{'='*55}")
    result = subprocess.run(MANAGE + args, cwd=os.path.dirname(os.path.abspath(__file__)))
    if result.returncode != 0:
        print(f"\n[ERROR] '{' '.join(args)}' failed with exit code {result.returncode}.")
        sys.exit(result.returncode)


def fresh_start():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "db.sqlite3")
    if os.path.exists(db_path):
        os.remove(db_path)
        print(f"Deleted existing database: {db_path}")
    else:
        print("No existing database found, starting fresh.")


if __name__ == "__main__":
    if "--fresh" in sys.argv:
        fresh_start()

    for label, args in COMMANDS:
        run(label, args)

    print(f"\n{'='*55}")
    print("  All setup commands completed successfully.")
    print(f"{'='*55}\n")
