from typing import Type, TypeVar, Any

import pandas as pd
from marko import Markdown, render
from marko.ext.gfm.elements import Table, TableRow, TableCell


T = TypeVar("T")

MD_EXTENSIONS = ["gfm"]


def _ensure_type(obj: Any, expected_type: Type[T]) -> T:
    if not isinstance(obj, expected_type):
        raise ValueError(f"Got obj of type {type(obj)}, when expected {expected_type} ({obj}).")

    return obj


def md_table_to_pandas(
    table: Table,
    empty_to_nan: bool = True,
) -> pd.DataFrame:
    rows = [
        [
            render(_ensure_type(cell, TableCell))
            for cell in _ensure_type(row, TableRow).children
        ] for row in _ensure_type(table, Table).children
    ]
    header = rows[0]
    rows = rows[1:]

    df = pd.DataFrame(rows, columns=header)
    if empty_to_nan:
        df = df.replace("", float("NaN"))

    return df


def extract_tables(file: str, **kwargs) -> list[pd.DataFrame]:
    with open(file) as f:
        doc = Markdown(extensions=MD_EXTENSIONS).parse(f.read())

    tables = [md_table_to_pandas(child) for child in doc.children if isinstance(child, Table)]
    return tables
