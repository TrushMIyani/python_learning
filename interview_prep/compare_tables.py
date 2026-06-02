import argparse
import getpass
import os
import subprocess
import sys
from urllib.parse import quote_plus
import yaml


def parse_args():
    parser = argparse.ArgumentParser(description="Compare two Snowflake tables using reladiff.")
    parser.add_argument("--config-path", default="parameter_config.yaml", help="Path to YAML config")
    parser.add_argument("--account", help="Snowflake account identifier")
    parser.add_argument("--database", help="Snowflake database name")
    parser.add_argument("--schema", help="Snowflake schema name")
    parser.add_argument("--warehouse", help="Snowflake warehouse name")
    parser.add_argument("--role", help="Snowflake role")
    parser.add_argument("--table-a", help="First table name")
    parser.add_argument("--table-b", help="Second table name")
    parser.add_argument("--key", help="Primary key column for reladiff")
    parser.add_argument(
        "--columns",
        nargs="*",
        default=None,
        help="Optional extra columns to compare (space separated)",
    )
    parser.add_argument("--stats-only", action="store_true", default=None, help="Show stats summary instead of full row diff")
    parser.add_argument("--json", action="store_true", default=None, help="Output JSONL from reladiff")
    parser.add_argument("--sample-limit", type=int, help="Max mismatched rows to output")
    parser.add_argument(
        "--sample-exclusive-rows",
        action="store_true",
        default=None,
        help="Sample rows that exist only in one table",
    )
    return parser.parse_args()


def load_yaml_config(config_path):
    if not os.path.exists(config_path):
        return {}
    with open(config_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file) or {}


def resolve_settings(args, config):
    reladiff_cfg = config.get("reladiff", {})
    tables_cfg = config.get("tables", [])

    table_a = args.table_a or reladiff_cfg.get("table_a")
    table_b = args.table_b or reladiff_cfg.get("table_b")
    if (not table_a or not table_b) and len(tables_cfg) >= 2:
        table_a = table_a or tables_cfg[0]
        table_b = table_b or tables_cfg[1]

    settings = {
        "account": args.account or reladiff_cfg.get("account") or "AUIJDDK-LS81830",
        "database": args.database or reladiff_cfg.get("database"),
        "schema": args.schema or reladiff_cfg.get("schema"),
        "warehouse": args.warehouse or reladiff_cfg.get("warehouse") or os.getenv("SNOWFLAKE_WAREHOUSE"),
        "role": args.role or reladiff_cfg.get("role") or "ACCOUNTADMIN",
        "table_a": table_a,
        "table_b": table_b,
        "key": args.key or reladiff_cfg.get("key"),
        "columns": args.columns if args.columns is not None else reladiff_cfg.get("columns", []),
        "stats_only": args.stats_only if args.stats_only is not None else bool(reladiff_cfg.get("stats_only", False)),
        "json": args.json if args.json is not None else bool(reladiff_cfg.get("json", False)),
        "sample_limit": args.sample_limit or int(reladiff_cfg.get("sample_limit", 10)),
        "sample_exclusive_rows": (
            args.sample_exclusive_rows
            if args.sample_exclusive_rows is not None
            else bool(reladiff_cfg.get("sample_exclusive_rows", True))
        ),
    }

    required_fields = ["database", "schema", "warehouse", "table_a", "table_b", "key"]
    missing = [field for field in required_fields if not settings.get(field)]
    if missing:
        raise ValueError(
            "Missing required settings: "
            + ", ".join(missing)
            + ". Set them in parameter_config.yaml under reladiff or pass CLI args."
        )

    return settings


def get_credentials():
    user = os.getenv("SNOWFLAKE_USER") or input("Enter Snowflake username: ")
    password = os.getenv("SNOWFLAKE_PASSWORD") or getpass.getpass("Enter Snowflake password: ")
    return user, password


def build_snowflake_dsn(account, user, password, database, schema, warehouse, role):
    enc_user = quote_plus(user)
    enc_password = quote_plus(password)
    query = f"warehouse={quote_plus(warehouse)}&role={quote_plus(role)}"
    return f"snowflake://{enc_user}:{enc_password}@{account}/{database}/{schema}?{query}"


def main():
    args = parse_args()
    config = load_yaml_config(args.config_path)
    settings = resolve_settings(args, config)
    user, password = get_credentials()

    dsn = build_snowflake_dsn(
        account=settings["account"],
        user=user,
        password=password,
        database=settings["database"],
        schema=settings["schema"],
        warehouse=settings["warehouse"],
        role=settings["role"],
    )

    command = [
        "reladiff",
        dsn,
        settings["table_a"],
        settings["table_b"],
        "-k",
        settings["key"],
    ]

    for column_name in settings["columns"]:
        command.extend(["-c", column_name])

    if settings["stats_only"]:
        command.append("-s")

    if settings["json"]:
        command.append("--json")

    if settings["sample_limit"] > 0:
        command.extend(["--limit", str(settings["sample_limit"])])

    if settings["sample_exclusive_rows"]:
        command.append("--sample-exclusive-rows")

    print("Running:", " ".join(command[:2] + ["<table_a>", "<table_b>", "..."]))
    result = subprocess.run(command, check=False)
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
